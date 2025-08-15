from flask import Flask, render_template, request, jsonify
import requests
from geopy.geocoders import Nominatim
import itertools
import math

app = Flask(__name__)

# Initialize the geocoder to convert names to coordinates
geolocator = Nominatim(user_agent="route-optimizer-app")

def geocode_location(location_name):
    """Converts a location name (e.g., 'Paris') into latitude and longitude."""
    try:
        location = geolocator.geocode(location_name, timeout=5)
        if location:
            return (location_name, (location.latitude, location.longitude))
    except Exception as e:
        print(f"Geocoding error for '{location_name}': {e}")
    return None

def get_osrm_distance(coords1, coords2):
    """Get the actual driving distance between two points from OSRM."""
    url = f"http://router.project-osrm.org/route/v1/driving/{coords1[1]},{coords1[0]};{coords2[1]},{coords2[0]}?overview=false"
    try:
        response = requests.get(url)
        data = response.json()
        distance_meters = data['routes'][0]['distance']
        distance_km = distance_meters / 1000
        return distance_km
    except (requests.exceptions.RequestException, KeyError, IndexError) as e:
        print(f"OSRM API request failed: {e}")
        return None

def find_optimal_path(start_point, destinations):
    """
    Finds the optimal path by checking every possible permutation (brute-force).
    This is suitable for a small number of destinations.
    """
    if not start_point or not destinations:
        return None, None
    
    # Pre-calculate and cache distances to avoid repeated API calls
    # Key format: ((lat1, lon1), (lat2, lon2))
    distance_cache = {}

    def get_cached_distance(loc1, loc2):
        key = tuple(sorted((loc1[1], loc2[1])))
        if key not in distance_cache:
            distance_cache[key] = get_osrm_distance(loc1[1], loc2[1])
        return distance_cache[key]

    min_total_distance = float('inf')
    best_path_names = []

    # Generate all possible permutations of destinations
    for permutation in itertools.permutations(destinations):
        current_path_names = [start_point[0]]
        current_total_distance = 0.0
        
        # Calculate the distance from the start to the first destination
        distance = get_cached_distance(start_point, permutation[0])
        if distance is None:
            continue
        current_total_distance += distance
        current_path_names.append(permutation[0][0])
        
        # Calculate the distance for the rest of the path
        for i in range(len(permutation) - 1):
            distance = get_cached_distance(permutation[i], permutation[i+1])
            if distance is None:
                current_total_distance = float('inf') # Invalid path
                break
            current_total_distance += distance
            current_path_names.append(permutation[i+1][0])

        # Check if this path is the new shortest
        if current_total_distance < min_total_distance:
            min_total_distance = current_total_distance
            best_path_names = current_path_names

    if not best_path_names:
        return None, None

    # Format the path string for display
    path_string = " -> ".join(best_path_names)

    return path_string, min_total_distance


@app.route('/', methods=['GET', 'POST'])
def index():
    # If it's a GET request, just render the main page
    if request.method == 'GET':
        return render_template('index.html')
    
    # If it's a POST request (from the AJAX call)
    if request.method == 'POST':
        # Get the JSON data from the request body
        data = request.get_json()
        start_point_name = data.get('start_point')
        destinations_string = data.get('destinations')
        destination_names = [name.strip() for name in destinations_string.split(',') if name.strip()]
        
        # Geocode the start point and all destinations
        start_point = geocode_location(start_point_name)
        if start_point:
            destinations = [geocode_location(name) for name in destination_names]
            valid_destinations = [d for d in destinations if d is not None]

            if len(valid_destinations) == len(destination_names):
                path, distance = find_optimal_path(start_point, valid_destinations)
                
                # If a valid path was found, prepare the JSON response
                if path:
                    # Construct the URL with waypoints
                    waypoints = "|".join([f"{lat},{lon}" for name, (lat, lon) in valid_destinations])
                    maps_url = f"https://www.google.com/maps/dir/?api=1&origin={start_point[1][0]},{start_point[1][1]}&destination={start_point[1][0]},{start_point[1][1]}&waypoints={waypoints}"
                    
                    return jsonify(path=path, distance=distance, maps_url=maps_url)
                else:
                    return jsonify(error="Could not find a valid path.")
            else:
                return jsonify(error="Invalid location found.")
        else:
            return jsonify(error="Invalid start location.")
    
    # This return is for other request types, if any
    return jsonify(error="Invalid request method."), 405
    

if __name__ == '__main__':
    app.run(debug=True)

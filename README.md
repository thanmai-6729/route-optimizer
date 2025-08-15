Route Optimizer
A full-stack web application designed to help users efficiently plan their trips. This app calculates the most optimal travel route between multiple destinations, visualizes it, and allows users to save and manage their routes.

✨ Features
Optimized Route Calculation: Automatically finds the shortest route between a start point and multiple destinations.

Google Maps Integration: Utilizes Google Maps API to fetch real-time distance data and generate a navigable map link.

Route Management: Save your favorite routes to a database and access them later.

Persistent Storage: Routes are saved using Firestore, so you can access them from any device.

Clean and Simple UI: An intuitive user interface for easy route planning.

🚀 Technologies Used
Backend:

Python: The core language for the server logic.

Flask: A lightweight web framework for handling API routes.

Firebase Admin SDK: Manages authentication and interactions with Firestore.

Requests & Asyncio: Handles external API calls to Google Maps.

Frontend:

HTML, CSS & JavaScript: Standard web technologies for the user interface.

Services:

Google Maps Platform: Provides the Distance Matrix and Geocoding APIs.

Google Firestore: A NoSQL cloud database for storing user data.

🛠️ Installation & Setup
Clone the repository:

git clone https://github.com/thanmai-6729/route-optimizer.git
cd route-optimizer

Install Python dependencies:

pip install Flask firebase-admin requests

Set up Google Maps API Key:

Go to the Google Cloud Console.

Enable the Geocoding API and Distance Matrix API.

Create a new API key and add it to a file named .env in the root of your project:

GOOGLE_MAPS_API_KEY="YOUR_API_KEY_HERE"

Configure Firebase:

Create a new project in the Firebase Console.

Go to Project Settings > Service Accounts.

Click "Generate new private key" to download a JSON file.

Rename the downloaded file to firebase_credentials.json and place it in the project directory.

🏃 Usage
Run the Flask application:

python app.py

Open your web browser and navigate to http://127.0.0.1:5000 (or http://localhost:5000).

Enter your starting location and a comma-separated list of destinations.

Click "Optimize Route" to see the results and a link to Google Maps.

🤝 Contributing
Contributions are welcome! If you have suggestions for improvements or new features, please open an issue or submit a pull request.

📄 License
This project is licensed under the MIT License - see the LICENSE file for details.

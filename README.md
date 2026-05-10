Weather Data Logger 🌦️

A Python-based weather data logger that records daily weather information for different cities using the OpenWeatherMap API and stores data locally using JSON.

Features 🚀
Fetch live weather data using OpenWeatherMap API
Store weather records city-wise
Manual weather entry support
Display complete weather history
Generate weather statistics
JSON-based local storage
API key configuration support
Simple terminal-based interface

Technologies Used 🛠️
Python
OpenWeatherMap API
JSON File Handling
Statistics Module
urllib

Project Structure 📁
weather-data-logger/
│
├── weather_logger.py
├── weather_data.json
├── weather_config.json
├── README.md
├── requirements.txt
└── .gitignore

Installation ⚙️
1. Clone the Repository
git clone https://github.com/yourusername/weather-data-logger.git
cd weather-data-logger
2. Install Python

Download Python from:

https://www.python.org/downloads/

3. Install Dependencies
pip install -r requirements.txt
OpenWeatherMap API Setup 🔑
Create a free account at:
https://openweathermap.org/
Generate an API key
Open the Python file and add your key:
API_KEY = "YOUR_API_KEY"

Or use the built-in API key configuration option inside the app.

Running the Project ▶️

Run the program using:

python weather_logger.py
Menu Options 📋
1) Fetch today's weather via API
2) Add record manually
3) Show records for a city
4) Show statistics for a city
5) List all cities
6) Set / update API key
7) Quit

Example Statistics 📊
Average temperature
Highest recorded temperature
Lowest recorded temperature
Total rainfall
Average humidity
Weather condition frequency

Sample Output 💻
=== Pune — 5 day(s) ===

Date         High    Low   Condition           Hum%   Rain
------------------------------------------------------------
2026-05-10   35.0    26.0  clear sky             45    0.0

Future Improvements 🔥
Weather forecast support
Graphical dashboard
Streamlit web app
SQLite/MySQL database support
Data visualization charts
Export reports as CSV/PDF
GUI using Tkinter or PyQt
Learning Outcomes 📚

This project demonstrates:
Python file handling
API integration
JSON data management
Error handling
Data analysis using statistics
CLI application development
Author 👨‍💻

Mayur Bhosale

GitHub: https://github.com/Mayuur-web

License 📄

This project is open-source and available under the MIT License.

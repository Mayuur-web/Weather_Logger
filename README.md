# 🌦️ Weather Logger - Beautiful Dashboard

A modern, interactive weather tracking application with a stunning Streamlit UI. Track daily weather for multiple cities, fetch live data from OpenWeatherMap API, and visualize beautiful analytics.

![License](https://img.shields.io/badge/License-MIT-blue.svg)
![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-red.svg)

## ✨ Features

🎨 **Beautiful UI**
- Modern gradient design with ocean blue & sunset orange theme
- Responsive layout that works on all devices
- Smooth animations and interactive charts
- Clean, intuitive navigation

📊 **Core Functionality**
- ✅ Fetch live weather from OpenWeatherMap API
- ✅ Manually log weather records
- ✅ Track multiple cities simultaneously
- ✅ Beautiful interactive visualizations
- ✅ Advanced statistics & analytics
- ✅ Export data as CSV
- ✅ City-wise weather overview

📈 **Analytics & Visualizations**
- Temperature trends with interactive charts
- Rainfall distribution
- Weather condition analysis (pie charts)
- Humidity distribution (box plots)
- Historical data export

## 🛠️ Technologies

- **Python 3.8+** - Core language
- **Streamlit** - Beautiful web UI framework
- **Plotly** - Interactive visualizations
- **Pandas** - Data manipulation
- **OpenWeatherMap API** - Live weather data
- **JSON** - Data storage

## 📦 Installation

### 1. Clone the Repository
```bash
git clone https://github.com/Mayuur-web/Weather_Logger.git
cd Weather_Logger
```

### 2. Install Python
Download from [python.org](https://www.python.org/downloads/)

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

Or use the provided script:
```bash
install.bat  # Windows
```

## 🚀 Quick Start

### Option 1: Automatic (Recommended)
Double-click `run.bat` (Windows) or run:
```bash
streamlit run app.py
```

### Option 2: Manual CLI
```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`

## 🔑 OpenWeatherMap API Setup

1. Create a free account at [openweathermap.org](https://openweathermap.org/)
2. Generate an API key from your account
3. Open the app and go to **⚙️ Settings → 🔑 API Settings**
4. Paste your API key and click **💾 Save API Key**

## 📋 Features Overview

### 📊 Dashboard
- Quick overview of all cities
- Latest weather conditions
- Temperature summary cards
- Total days logged

### ➕ Add Record
- **Fetch from API**: Auto-fetch current weather for any city
- **Manual Entry**: Log custom weather data for any date
- Rich form with all weather parameters

### 🔍 View Records
- Complete history table with all data
- Sortable columns
- Download records as CSV
- Summary statistics

### 📈 Statistics
- Interactive temperature trend charts
- Rainfall distribution analysis
- Weather condition breakdown (pie chart)
- Humidity statistics (box plot)
- Key metrics and averages

### ⚙️ Settings
- API key management
- Data size information
- Clear all data option

## 📊 Data Structure

Data is stored in `weather_data.json`:
```json
{
  "mumbai": [
    {
      "date": "2026-05-19",
      "temp_high_c": 32.5,
      "temp_low_c": 26.1,
      "condition": "partly cloudy",
      "humidity_pct": 65,
      "rainfall_mm": 0.0,
      "wind_speed_ms": 5.2,
      "notes": "Auto-fetched via OWM",
      "source": "api"
    }
  ]
}
```

## 🎨 Color Theme

- **Primary Blue**: `#0066CC` - Main accent
- **Sunset Orange**: `#FF6B35` - High temperatures
- **Cyan**: `#00B4D8` - Low temperatures
- **Forest Green**: `#00A86B` - Success states
- **Dark Slate**: `#1A202C` - Headers

## 📸 Screenshots

The UI includes:
- Beautiful gradient backgrounds
- Interactive charts with Plotly
- Smooth card layouts with shadows
- Color-coded temperature indicators
- Weather emojis for conditions

## 💡 Tips & Tricks

1. **Organize by City**: Select different cities from the sidebar to view separate analytics
2. **Export Data**: Download CSV from the View Records tab for spreadsheet analysis
3. **API Efficiency**: Use the API fetch feature for current weather
4. **Manual Logging**: Log historical data or personal observations manually
5. **Bulk Operations**: Multiple cities' data is organized separately but viewable in the dashboard

## 🔄 Data Management

- All data persists locally in JSON files
- API configuration stored in `weather_config.json`
- Delete all data from Settings → Data Management
- Export records anytime as CSV

## 🚧 Future Enhancements

- Weather forecast integration
- Database backend (SQLite/PostgreSQL)
- Multi-user support
- Real-time weather alerts
- Mobile app version
- Weather comparison between cities
- Advanced filtering options

## 📚 Learning Outcomes

This project demonstrates:
- Building web UIs with Streamlit
- API integration and data fetching
- Interactive data visualization
- Local data persistence
- Responsive design principles
- Session state management

## 👨‍💻 Author

**Mayur Bhosale**
- GitHub: [@Mayuur-web](https://github.com/Mayuur-web)
- Weather Logger Repository: [Weather_Logger](https://github.com/Mayuur-web/Weather_Logger)

## 📄 License

This project is open-source and available under the **MIT License**.

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest features
- Submit pull requests
- Improve documentation

## 📞 Support

For issues or questions:
1. Check existing GitHub issues
2. Create a new issue with details
3. Include error messages and steps to reproduce

---

**Built with ❤️ using Python & Streamlit**

🌦️ Track weather. Analyze trends. Make data-driven decisions.

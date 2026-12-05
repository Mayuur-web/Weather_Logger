# Weather Logger

A local Streamlit app for recording weather and air-quality data across multiple cities. It can fetch current conditions from OpenWeatherMap or accept manual entries, then display history, charts, and CSV exports.

## Features

- Dashboard with city summaries and recent conditions
- Weather and air-quality fetch using OpenWeatherMap
- Manual entry for historical or observed records
- Temperature, rainfall, humidity, and AQI charts
- CSV export and local JSON storage

## Requirements

- Python 3.10 or later
- An OpenWeatherMap API key for live weather and air-quality fetches (manual entry works without one)

## Setup

```bash
git clone https://github.com/Mayuur-web/Weather_Logger.git
cd Weather_Logger
python -m venv .venv
```

Activate the virtual environment, then install dependencies and start the app:

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

On Windows, `install.bat` installs dependencies and `run.bat` starts the app. Both scripts run from the repository folder and do not require editing a local path.

Open `http://localhost:8501` in your browser.

## API key

Set `OWM_API_KEY` in the environment, or enter a key in **Settings → API Settings**. A key saved in the app configuration takes precedence over the environment variable. The app stores that setting locally in `weather_config.json`; do not commit real API keys.

## Data and project files

- `app.py` contains the Streamlit interface.
- `main.py` contains data storage, weather API, and AQI helpers.
- `weather_data.json` stores records by city.
- `weather_config.json` stores the local API-key setting.

Data files are local to the checkout. Back them up before deleting or replacing them.

## License

See [LICENSE](LICENSE).

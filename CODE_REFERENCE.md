# 🔍 AQI Code Reference Guide

## Quick Navigation

### Where to Find AQI Code

#### main.py

**Constants**
```python
Line 25: OWM_POLLUTION_URL = "https://api.openweathermap.org/data/2.5/air_pollution"
```

**Core Functions**
```python
Lines 154-191: def fetch_aqi_data(latitude, longitude, api_key)
    - Fetches pollution data from OpenWeatherMap
    - Returns dict with aqi_index, pm25, pm10, etc.

Lines 194-207: def get_aqi_level(aqi_index)
    - Converts AQI 1-5 to human-readable format
    - Returns (level_name, description) tuple

Lines 96-151: def fetch_current_weather(city_name, api_key)
    - Enhanced to fetch AQI data automatically
    - Calls fetch_aqi_data() with coordinates
    - Includes AQI in returned record
```

**Data Storage**
```python
Lines 218-250: def add_daily_record(...)
    - New parameters: aqi_index, pm25, pm10
    - Stores AQI in weather records
```

---

#### app.py

**Imports**
```python
Line 20: from main import (..., get_aqi_level)
```

**Utility Functions**
```python
Lines 158-170: def get_aqi_emoji(aqi_index)
    - Returns emoji based on AQI level
    - Maps 1=✅, 2=⚠️, 3=⚠️, 4=🚨, 5=⛔

Lines 173-185: def get_aqi_color(aqi_index)
    - Returns hex color code by severity
    - Green → Dark Red gradient

Lines 188-193: def format_aqi(aqi_index)
    - Formats AQI for display
    - Returns "Level (AQI: N)"
```

**Dashboard Page**
```python
Lines 277: col1, col2, col3, col4, col5, col6 = st.columns(6)  ← Changed from 5 to 6
Lines 305-311: AQI column in city cards
    - get_aqi_emoji() → emoji display
    - get_aqi_color() → color styling
    - format_aqi() → text display
```

**Add Record - Fetch from API**
```python
Lines 345-372: Enhanced fetch_current_weather() call
    - Now passes aqi_index, pm25, pm10 to add_daily_record()

Lines 373-378: AQI display after successful fetch
    - Shows air quality level
    - Shows PM2.5 and PM10 values
```

**Add Record - Manual Entry**
```python
Lines 414-420: New AQI input fields
    - Line 415: st.number_input("AQI Index (1-5)")
    - Line 418: st.number_input("PM2.5 (µg/m³)")

Lines 429-439: Updated add_daily_record() call
    - Passes aqi and pm25 parameters
```

**View Records Page**
```python
Lines 481-492: DataFrame creation for records table
    - Line 490: AQI column with emoji and formatted level
    - Only shows when aqi_index exists
```

**Statistics Page - AQI Visualization**
```python
Lines 599-631: AQI Trend Chart
    - Line 599-607: Data extraction for AQI values
    - Line 609-629: Plotly figure creation
    - Line 615-628: Chart configuration with reference lines
    - Line 631: Info message for missing data
```

---

## Data Flow Diagram

```
User Input
    ↓
API Request (fetch_current_weather)
    ├─→ Weather API
    │     ↓
    │   Coordinates + Weather Data
    │     ↓
    └─→ AQI API (fetch_aqi_data)
          ↓
        Pollution Data
    ↓
Combined Record with AQI
    ├─→ add_daily_record(aqi_index, pm25, pm10, ...)
    ↓
Save to weather_data.json
    ↓
Display
    ├─→ Dashboard (City cards with AQI)
    ├─→ View Records (Table with AQI column)
    └─→ Statistics (AQI Trend Chart)
```

---

## Function Calls Chain

### API Fetch Workflow
```
fetch_current_weather(city, api_key)
    ├─ Fetches weather from OWM_CURRENT_URL
    ├─ Extracts coordinates from response
    ├─ Calls fetch_aqi_data(lat, lon, api_key)
    │   └─ Fetches pollution from OWM_POLLUTION_URL
    │   └─ Returns {aqi_index, pm25, pm10, ...}
    └─ Returns combined weather + AQI record

add_daily_record(records, aqi_index=None, pm25=None, pm10=None, ...)
    └─ Stores record in weather_data.json
```

### Display Workflow
```
st.metric() or st.markdown()
    ├─ get_aqi_emoji(aqi_index) → emoji display
    ├─ get_aqi_color(aqi_index) → color styling
    ├─ format_aqi(aqi_index) → text display
    └─ get_aqi_level(aqi_index) → level name + description
```

---

## Key Variables

### In main.py
```python
aqi_data = {
    "aqi_index": 1-5,      # Scale 1=Good to 5=Very Unhealthy
    "pm25": float,         # µg/m³
    "pm10": float,         # µg/m³
    "no2": float,          # ppb
    "o3": float,           # µg/m³
    "so2": float,          # µg/m³
    "co": float,           # µg/m³
}

record = {
    ...,  # existing fields
    "aqi_index": None or int,    # optional
    "pm25": None or float,        # optional
    "pm10": None or float,        # optional
}
```

### In app.py
```python
aqi_emoji = get_aqi_emoji(aqi_index)     # "✅" to "⛔"
aqi_color = get_aqi_color(aqi_index)     # "#00A86B" to "#8B0000"
aqi_text = format_aqi(aqi_index)         # "Good (AQI: 1)"
level, desc = get_aqi_level(aqi_index)   # ("Good", "description")
```

---

## Color Reference

```python
get_aqi_color() returns:
1: "#00A86B"  # Green
2: "#FFB703"  # Amber
3: "#FF9500"  # Orange
4: "#FB5607"  # Red-Orange
5: "#8B0000"  # Dark Red
```

---

## Testing the Integration

### Quick Test
```python
# Test get_aqi_level
from main import get_aqi_level

for i in range(1, 6):
    level, desc = get_aqi_level(i)
    print(f"AQI {i}: {level} - {desc}")
```

### API Test
```python
# Fetch with AQI
from main import fetch_current_weather

record = fetch_current_weather("Mumbai", api_key)
if record.get("aqi_index"):
    print(f"AQI: {record['aqi_index']}")
    print(f"PM2.5: {record.get('pm25')} µg/m³")
```

---

## Common Modifications

### To Change AQI Colors
Edit `get_aqi_color()` in app.py (lines 173-185)

### To Change AQI Emoji
Edit `get_aqi_emoji()` in app.py (lines 158-170)

### To Add AQI Levels
Edit `get_aqi_level()` in main.py (lines 194-207)

### To Change Chart Style
Edit AQI visualization in app.py (lines 599-631)

---

## Notes

- AQI data is optional - all fields can be None
- Records without AQI data still work (backward compatible)
- API requires valid coordinates for AQI fetch
- Same API key works for both weather and pollution APIs
- Graceful error handling if AQI fetch fails
- UI shows "N/A" for missing AQI data

---

**Ready to modify or extend AQI features?** Use this guide to quickly navigate the code! 🚀

# AQI Integration - Quick Start Guide 🌬️

## What is AQI?
**Air Quality Index (AQI)** is a standardized measure of how polluted the air is:

| Level | AQI | Status | What to Do |
|-------|-----|--------|-----------|
| **1** | Good | ✅ | Air quality is satisfactory |
| **2** | Moderate | ⚠️ | Acceptable quality, minimal concern for most |
| **3** | Unhealthy for Sensitive Groups | ⚠️ | Sensitive individuals should limit outdoor activities |
| **4** | Unhealthy | 🚨 | General public begins to experience effects |
| **5** | Very Unhealthy | ⛔ | Health emergency - stay indoors |

## Getting Started

### Option 1: Automatic AQI (Easiest!)
1. Navigate to **➕ Add Record**
2. Click **📡 Fetch from API** tab
3. Enter a city name (e.g., "Mumbai", "New York", "London")
4. Click **🔄 Fetch Weather**
5. ✅ Done! AQI data is automatically fetched with weather

The app will display:
- Air Quality level (Good, Moderate, etc.)
- PM2.5 value (fine particulate matter)
- PM10 value (coarse particulate matter)

### Option 2: Manual AQI Entry
1. Navigate to **➕ Add Record**
2. Click **✍️ Manual Entry** tab
3. Fill in weather details as usual
4. Enter **AQI Index** (1-5)
5. Optionally enter **PM2.5** value
6. Click **💾 Save Record**

## Viewing AQI Data

### Dashboard Overview
- See latest AQI for each city at a glance
- Color-coded indicators (green = good, red = unhealthy)
- Emoji shows air quality status instantly

### Detailed Records
- View AQI in **🔍 View Records** → Records table
- See all measurements including PM2.5/PM10
- Download as CSV for analysis

### Trends & Analysis
- Open **📈 Statistics** 
- See **🌬️ Air Quality Index Trend** chart
- Analyze air quality patterns over time
- Identify seasonal variations

## Understanding the Colors

```
✅ Green   (#00A86B)  → Good      - Air quality is satisfactory
⚠️  Amber   (#FFB703)  → Moderate  - Acceptable, some concern
🟠 Orange  (#FF9500)  → Unhealthy for Sensitive - Caution needed
🔴 Red     (#FB5607)  → Unhealthy - General health risk
⛔ Dark Red (#8B0000) → Very Unhealthy - Health emergency
```

## PM2.5 and PM10 Explained

### PM2.5 (Fine Particulate Matter)
- Diameter ≤ 2.5 micrometers
- More dangerous - penetrates deep into lungs
- Typical good level: < 12 µg/m³
- Health concern: > 35 µg/m³

### PM10 (Coarse Particulate Matter)
- Diameter ≤ 10 micrometers
- Less penetrating than PM2.5
- Typical good level: < 54 µg/m³
- Health concern: > 155 µg/m³

## Tips for Using AQI Data

1. **Health Planning**: Check AQI before outdoor activities
2. **Trend Analysis**: Use statistics to see air quality patterns
3. **Comparison**: Compare AQI across different cities
4. **Record Keeping**: Maintain AQI history for your location
5. **Forecasting**: Combine with weather patterns for predictions

## Troubleshooting

### No AQI showing when fetching from API?
- Ensure API key is valid (check in ⚙️ Settings)
- Some locations may not have pollution data available
- Try a major city (Mumbai, Delhi, London, etc.)

### Want to skip AQI?
- AQI is optional - all other features work without it
- Manual entry form has both AQI fields optional

### Missing historical AQI?
- Add AQI for past records manually in ✍️ Manual Entry
- Use the date picker to update previous dates

## Data Storage

All AQI data is stored locally in `weather_data.json`:
- Backup-safe: Can be copied/restored
- Privacy-friendly: No cloud upload
- Exportable: Download records as CSV

---

**Ready to track air quality?** Start with "📡 Fetch from API" for the easiest experience! 🌍

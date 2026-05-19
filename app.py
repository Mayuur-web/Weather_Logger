"""
🌦️ Weather Logger - Beautiful Streamlit Dashboard
A modern, interactive weather tracking application with stunning visualizations
"""

import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from main import (
    load_records,
    save_records,
    load_config,
    save_config,
    get_api_key,
    fetch_current_weather,
    add_daily_record,
    get_city_records,
    city_key,
    get_aqi_level,
)
from datetime import date, datetime
from pathlib import Path
import json

# ═══════════════════════════════════════════════════════════════════════
# PAGE CONFIG & STYLING
# ═══════════════════════════════════════════════════════════════════════

st.set_page_config(
    page_title="🌦️ Weather Logger",
    page_icon="🌦️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Beautiful color theme: Deep Ocean Blue + Sunset Orange + Forest Green
THEME = {
    "primary": "#0066CC",      # Deep ocean blue
    "secondary": "#FF6B35",    # Sunset orange
    "success": "#00A86B",      # Forest green
    "info": "#00B4D8",         # Cyan
    "warning": "#FFB703",      # Amber
    "danger": "#FB5607",       # Red-orange
    "dark": "#1A202C",         # Dark slate
    "light": "#F7FAFC",        # Light gray
}

# Custom CSS for beautiful styling
st.markdown(f"""
    <style>
        /* Main background */
        .main {{
            background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
        }}
        
        /* Sidebar styling */
        [data-testid="stSidebar"] {{
            background: linear-gradient(180deg, {THEME['dark']} 0%, #2D3748 100%);
            color: white;
        }}
        
        /* Custom card styling */
        .metric-card {{
            background: white;
            border-radius: 12px;
            padding: 20px;
            box-shadow: 0 4px 15px rgba(0, 0, 0, 0.1);
            margin: 10px 0;
            border-left: 4px solid {THEME['primary']};
        }}
        
        .weather-card {{
            background: linear-gradient(135deg, {THEME['primary']} 0%, {THEME['info']} 100%);
            color: white;
            border-radius: 15px;
            padding: 25px;
            box-shadow: 0 8px 25px rgba(0, 102, 204, 0.3);
            text-align: center;
            margin: 10px 0;
        }}
        
        /* Header styling */
        h1, h2, h3 {{
            color: {THEME['dark']};
            font-weight: 700;
        }}
        
        /* Button styling */
        .stButton > button {{
            background: linear-gradient(135deg, {THEME['primary']} 0%, {THEME['info']} 100%);
            color: white;
            border: none;
            border-radius: 8px;
            padding: 10px 24px;
            font-weight: 600;
            transition: transform 0.2s;
        }}
        
        .stButton > button:hover {{
            transform: translateY(-2px);
            box-shadow: 0 6px 20px rgba(0, 102, 204, 0.4);
        }}
    </style>
""", unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════════════
# SESSION STATE & DATA MANAGEMENT
# ═══════════════════════════════════════════════════════════════════════

if "all_records" not in st.session_state:
    st.session_state.all_records = load_records()

if "cfg" not in st.session_state:
    st.session_state.cfg = load_config()

if "api_key" not in st.session_state:
    st.session_state.api_key = get_api_key(st.session_state.cfg)


def save_all_data():
    """Save all data to files"""
    save_records(st.session_state.all_records)
    save_config(st.session_state.cfg)


# ═══════════════════════════════════════════════════════════════════════
# UTILITY FUNCTIONS
# ═══════════════════════════════════════════════════════════════════════

def get_weather_emoji(condition: str) -> str:
    """Get emoji for weather condition"""
    condition_lower = condition.lower()
    emoji_map = {
        "sunny": "☀️",
        "clear": "🌞",
        "cloudy": "☁️",
        "rain": "🌧️",
        "snow": "❄️",
        "storm": "⛈️",
        "thunder": "⛈️",
        "wind": "💨",
        "fog": "🌫️",
        "haze": "🌫️",
        "partly": "⛅",
    }
    for key, emoji in emoji_map.items():
        if key in condition_lower:
            return emoji
    return "🌤️"


def format_temperature(temp: float) -> str:
    """Format temperature with degree symbol"""
    return f"{temp:.1f}°C" if temp is not None else "N/A"


def get_aqi_emoji(aqi_index: int | None) -> str:
    """Get emoji and color for AQI index"""
    if aqi_index is None:
        return "❓"
    # AQI: 1=Good, 2=Moderate, 3=Unhealthy for Sensitive, 4=Unhealthy, 5=Very Unhealthy
    emoji_map = {
        1: "✅",  # Good
        2: "⚠️",  # Moderate
        3: "⚠️",  # Unhealthy for Sensitive
        4: "🚨",  # Unhealthy
        5: "⛔",  # Very Unhealthy
    }
    return emoji_map.get(aqi_index, "❓")


def get_aqi_color(aqi_index: int | None) -> str:
    """Get color for AQI index for visualization"""
    if aqi_index is None:
        return "#CCCCCC"
    # AQI: 1=Good, 2=Moderate, 3=Unhealthy for Sensitive, 4=Unhealthy, 5=Very Unhealthy
    color_map = {
        1: "#00A86B",  # Green - Good
        2: "#FFB703",  # Amber - Moderate
        3: "#FF9500",  # Orange - Unhealthy for Sensitive
        4: "#FB5607",  # Red-Orange - Unhealthy
        5: "#8B0000",  # Dark Red - Very Unhealthy
    }
    return color_map.get(aqi_index, "#CCCCCC")


def format_aqi(aqi_index: int | None) -> str:
    """Format AQI display"""
    if aqi_index is None:
        return "N/A"
    level, desc = get_aqi_level(aqi_index)
    return f"{level} (AQI: {aqi_index})"

col1, col2, col3 = st.columns([2, 1, 1])

with col1:
    st.markdown("<h1 style='color: #0066CC; margin-bottom: 5px;'>🌦️ Weather Logger</h1>", unsafe_allow_html=True)
    st.markdown("<p style='color: #666; margin-top: -10px;'>Beautiful weather tracking dashboard</p>", unsafe_allow_html=True)

with col3:
    if st.session_state.api_key:
        st.success(f"✅ API Connected")
    else:
        st.warning("⚠️ No API Key")

st.divider()

# ═══════════════════════════════════════════════════════════════════════
# SIDEBAR - NAVIGATION & SETTINGS
# ═══════════════════════════════════════════════════════════════════════

with st.sidebar:
    st.markdown("### 🎯 Navigation")
    page = st.radio(
        "Choose an option:",
        ["📊 Dashboard", "➕ Add Record", "🔍 View Records", "📈 Statistics", "⚙️ Settings"],
        label_visibility="collapsed"
    )
    
    st.divider()
    
    # City selector
    if st.session_state.all_records:
        cities = sorted(st.session_state.all_records.keys())
        selected_city = st.selectbox(
            "📍 Select City",
            cities,
            format_func=lambda x: x.title()
        )
    else:
        selected_city = None
        st.info("No cities logged yet. Add one to get started!")

# ═══════════════════════════════════════════════════════════════════════
# PAGE: DASHBOARD
# ═══════════════════════════════════════════════════════════════════════

if page == "📊 Dashboard":
    st.markdown("### 📊 Weather Overview")
    
    if not st.session_state.all_records:
        st.info("👋 Welcome! Start by adding weather records or fetching from the API.")
    else:
        # Summary metrics
        col1, col2, col3, col4 = st.columns(4)
        
        total_days = sum(len(records) for records in st.session_state.all_records.values())
        total_cities = len(st.session_state.all_records)
        
        with col1:
            st.metric("📍 Total Cities", total_cities)
        with col2:
            st.metric("📅 Days Logged", total_days)
        with col3:
            latest_date = max(
                [r["date"] for records in st.session_state.all_records.values() for r in records],
                default="N/A"
            )
            st.metric("📍 Latest Update", latest_date)
        with col4:
            st.metric("🔄 Total Records", total_days)
        
        st.divider()
        
        # City cards
        st.markdown("### 🏙️ City Overview")
        
        for city_name in sorted(st.session_state.all_records.keys()):
            records = st.session_state.all_records[city_name]
            if not records:
                continue
            
            latest_record = sorted(records, key=lambda x: x["date"])[-1]
            
            with st.container(border=True):
                col1, col2, col3, col4, col5, col6 = st.columns(6)
                
                with col1:
                    st.markdown(f"### {city_name.title()}")
                
                with col2:
                    emoji = get_weather_emoji(latest_record["condition"])
                    st.markdown(f"<div style='text-align: center;'>"
                               f"<p style='font-size: 40px;'>{emoji}</p>"
                               f"<p style='color: #666;'>{latest_record['condition'].title()}</p>"
                               f"</div>", unsafe_allow_html=True)
                
                with col3:
                    st.markdown(f"<div style='text-align: center;'>"
                               f"<p style='font-size: 24px; color: #FF6B35;'>"
                               f"{format_temperature(latest_record['temp_high_c'])}</p>"
                               f"<p style='color: #666; font-size: 12px;'>High</p>"
                               f"</div>", unsafe_allow_html=True)
                
                with col4:
                    st.markdown(f"<div style='text-align: center;'>"
                               f"<p style='font-size: 24px; color: #0066CC;'>"
                               f"{format_temperature(latest_record['temp_low_c'])}</p>"
                               f"<p style='color: #666; font-size: 12px;'>Low</p>"
                               f"</div>", unsafe_allow_html=True)
                
                with col5:
                    aqi_idx = latest_record.get("aqi_index")
                    aqi_emoji = get_aqi_emoji(aqi_idx)
                    aqi_color = get_aqi_color(aqi_idx)
                    aqi_text = format_aqi(aqi_idx)
                    st.markdown(f"<div style='text-align: center;'>"
                               f"<p style='font-size: 24px;'>{aqi_emoji}</p>"
                               f"<p style='color: {aqi_color}; font-size: 11px; font-weight: bold;'>{aqi_text}</p>"
                               f"</div>", unsafe_allow_html=True)
                
                with col6:
                    st.markdown(f"<div style='text-align: center;'>"
                               f"<p style='font-size: 18px; color: #00A86B;'>"
                               f"{len(records)}</p>"
                               f"<p style='color: #666; font-size: 12px;'>Days</p>"
                               f"</div>", unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════════════════
# PAGE: ADD RECORD
# ═══════════════════════════════════════════════════════════════════════

elif page == "➕ Add Record":
    st.markdown("### ➕ Add Weather Record")
    
    tab1, tab2 = st.tabs(["📡 Fetch from API", "✍️ Manual Entry"])
    
    with tab1:
        st.markdown("##### Fetch current weather using OpenWeatherMap API")
        
        if not st.session_state.api_key:
            st.error("❌ No API key configured. Please add one in Settings first.")
        else:
            col1, col2 = st.columns([3, 1])
            
            with col1:
                api_city = st.text_input("City name:", placeholder="e.g., Mumbai, London, New York")
            
            with col2:
                if st.button("🔄 Fetch Weather", use_container_width=True):
                    if api_city:
                        with st.spinner("📡 Fetching weather data..."):
                            rec = fetch_current_weather(api_city, st.session_state.api_key)
                            if rec:
                                city_records = get_city_records(st.session_state.all_records, api_city)
                                add_daily_record(
                                    city_records,
                                    day=rec["date"],
                                    temp_high_c=rec["temp_high_c"],
                                    temp_low_c=rec["temp_low_c"],
                                    condition=rec["condition"],
                                    humidity_pct=rec.get("humidity_pct"),
                                    rainfall_mm=rec.get("rainfall_mm", 0.0),
                                    wind_speed_ms=rec.get("wind_speed_ms"),
                                    aqi_index=rec.get("aqi_index"),
                                    pm25=rec.get("pm25"),
                                    pm10=rec.get("pm10"),
                                    notes=rec.get("notes", ""),
                                    source="api",
                                )
                                save_all_data()
                                
                                # Show AQI if available
                                if rec.get("aqi_index"):
                                    aqi_level, aqi_desc = get_aqi_level(rec["aqi_index"])
                                    st.info(f"🌡️ Air Quality: {aqi_level} - {aqi_desc}")
                                    if rec.get("pm25"):
                                        st.caption(f"PM2.5: {rec['pm25']:.1f} µg/m³")
                                    if rec.get("pm10"):
                                        st.caption(f"PM10: {rec['pm10']:.1f} µg/m³")
                                
                                st.success("✅ Weather data saved!")
                                st.balloons()
                            else:
                                st.error("❌ Could not fetch weather. Check city name and API key.")
                    else:
                        st.warning("⚠️ Please enter a city name.")
    
    with tab2:
        st.markdown("##### Manually record weather data")
        
        col1, col2 = st.columns(2)
        
        with col1:
            city_name = st.text_input("City name:", placeholder="e.g., Mumbai")
            record_date = st.date_input("Date:", value=date.today())
        
        with col2:
            temp_high = st.number_input("High temperature (°C):", step=0.1, format="%.1f")
            temp_low = st.number_input("Low temperature (°C):", step=0.1, format="%.1f")
        
        col1, col2 = st.columns(2)
        
        with col1:
            condition = st.selectbox(
                "Weather condition:",
                ["Sunny", "Cloudy", "Rainy", "Snowy", "Stormy", "Foggy", "Clear", "Partly Cloudy", "Other"]
            )
        
        with col2:
            humidity = st.number_input("Humidity (%):", min_value=0, max_value=100, step=1, value=None)
        
        col1, col2 = st.columns(2)
        
        with col1:
            rainfall = st.number_input("Rainfall (mm):", min_value=0.0, step=0.1, value=0.0, format="%.1f")
        
        with col2:
            wind_speed = st.number_input("Wind speed (m/s):", min_value=0.0, step=0.1, value=None)
        
        col1, col2 = st.columns(2)
        
        with col1:
            aqi = st.number_input("AQI Index (1-5):", min_value=1, max_value=5, step=1, value=None)
        
        with col2:
            pm25 = st.number_input("PM2.5 (µg/m³):", min_value=0.0, step=0.1, value=None)
        
        notes = st.text_area("Notes (optional):", placeholder="Any additional observations...")
        
        if st.button("💾 Save Record", use_container_width=True, type="primary"):
            if not city_name:
                st.error("❌ Please enter a city name.")
            elif temp_low > temp_high:
                st.error("❌ Low temperature cannot be higher than high temperature.")
            else:
                city_records = get_city_records(st.session_state.all_records, city_name)
                add_daily_record(
                    city_records,
                    day=record_date.isoformat(),
                    temp_high_c=temp_high,
                    temp_low_c=temp_low,
                    condition=condition,
                    humidity_pct=humidity,
                    rainfall_mm=rainfall,
                    wind_speed_ms=wind_speed,
                    aqi_index=aqi,
                    pm25=pm25,
                    notes=notes,
                    source="manual",
                )
                save_all_data()
                st.success("✅ Record saved successfully!")
                st.balloons()


# ═══════════════════════════════════════════════════════════════════════
# PAGE: VIEW RECORDS
# ═══════════════════════════════════════════════════════════════════════

elif page == "🔍 View Records":
    st.markdown("### 🔍 View Weather Records")
    
    if not selected_city:
        st.info("👈 Please select a city from the sidebar.")
    else:
        records = sorted(st.session_state.all_records[selected_city], key=lambda x: x["date"], reverse=True)
        
        # Stats header
        col1, col2, col3, col4 = st.columns(4)
        
        highs = [r["temp_high_c"] for r in records]
        lows = [r["temp_low_c"] for r in records]
        
        with col1:
            st.metric("📊 Records", len(records))
        with col2:
            st.metric("🌡️ Avg High", f"{sum(highs)/len(highs):.1f}°C")
        with col3:
            st.metric("❄️ Avg Low", f"{sum(lows)/len(lows):.1f}°C")
        with col4:
            st.metric("📍 Range", f"{max(highs):.1f}°C - {min(lows):.1f}°C")
        
        st.divider()
        
        # Records table
        st.markdown("##### 📋 Full Record History")
        
        df_data = []
        for r in records:
            aqi_emoji = get_aqi_emoji(r.get("aqi_index"))
            df_data.append({
                "Date": r["date"],
                "Condition": f"{get_weather_emoji(r['condition'])} {r['condition'].title()}",
                "High (°C)": f"{r['temp_high_c']:.1f}",
                "Low (°C)": f"{r['temp_low_c']:.1f}",
                "Humidity (%)": f"{r['humidity_pct']:.0f}" if r['humidity_pct'] else "—",
                "AQI": f"{aqi_emoji} {format_aqi(r.get('aqi_index'))}" if r.get('aqi_index') else "—",
                "Rainfall (mm)": f"{r['rainfall_mm']:.1f}",
                "Wind (m/s)": f"{r['wind_speed_ms']:.1f}" if r['wind_speed_ms'] else "—",
                "Source": "🔗 API" if r.get("source") == "api" else "✍️ Manual",
            })
        
        df = pd.DataFrame(df_data)
        st.dataframe(df, use_container_width=True, hide_index=True)
        
        # Download CSV
        csv = df.to_csv(index=False)
        st.download_button(
            label="📥 Download as CSV",
            data=csv,
            file_name=f"{selected_city}_weather_records.csv",
            mime="text/csv"
        )


# ═══════════════════════════════════════════════════════════════════════
# PAGE: STATISTICS & VISUALIZATIONS
# ═══════════════════════════════════════════════════════════════════════

elif page == "📈 Statistics":
    st.markdown("### 📈 Weather Statistics & Insights")
    
    if not selected_city:
        st.info("👈 Please select a city from the sidebar.")
    else:
        records = st.session_state.all_records[selected_city]
        
        if not records:
            st.warning("No data available for this city.")
        else:
            # Extract data
            dates = [r["date"] for r in sorted(records, key=lambda x: x["date"])]
            highs = [r["temp_high_c"] for r in sorted(records, key=lambda x: x["date"])]
            lows = [r["temp_low_c"] for r in sorted(records, key=lambda x: x["date"])]
            conditions = [r["condition"] for r in records]
            rainfall = [r["rainfall_mm"] for r in sorted(records, key=lambda x: x["date"])]
            humidities = [r["humidity_pct"] for r in records if r["humidity_pct"] is not None]
            
            # Summary stats
            col1, col2, col3, col4, col5 = st.columns(5)
            
            with col1:
                st.metric("📅 Total Days", len(records))
            with col2:
                st.metric("🌡️ Avg Temp", f"{(sum(highs) + sum(lows)) / (2 * len(records)):.1f}°C")
            with col3:
                st.metric("🔥 Max High", f"{max(highs):.1f}°C")
            with col4:
                st.metric("❄️ Min Low", f"{min(lows):.1f}°C")
            with col5:
                st.metric("💧 Total Rain", f"{sum(rainfall):.1f}mm")
            
            st.divider()
            
            # Charts
            col1, col2 = st.columns(2)
            
            with col1:
                # Temperature trend
                fig_temp = go.Figure()
                fig_temp.add_trace(go.Scatter(x=dates, y=highs, name="High", mode='lines+markers',
                                             line=dict(color=THEME['secondary'], width=3),
                                             marker=dict(size=6)))
                fig_temp.add_trace(go.Scatter(x=dates, y=lows, name="Low", mode='lines+markers',
                                             line=dict(color=THEME['info'], width=3),
                                             marker=dict(size=6)))
                fig_temp.update_layout(
                    title="🌡️ Temperature Trend",
                    xaxis_title="Date",
                    yaxis_title="Temperature (°C)",
                    hovermode="x unified",
                    template="plotly_white",
                    height=400
                )
                st.plotly_chart(fig_temp, use_container_width=True)
            
            with col2:
                # Rainfall chart
                fig_rain = go.Figure()
                fig_rain.add_trace(go.Bar(x=dates, y=rainfall, name="Rainfall",
                                         marker=dict(color=THEME['info'])))
                fig_rain.update_layout(
                    title="🌧️ Rainfall Distribution",
                    xaxis_title="Date",
                    yaxis_title="Rainfall (mm)",
                    template="plotly_white",
                    height=400,
                    showlegend=False
                )
                st.plotly_chart(fig_rain, use_container_width=True)
            
            col1, col2 = st.columns(2)
            
            with col1:
                # Weather condition distribution
                from collections import Counter
                condition_counts = Counter(conditions)
                fig_cond = go.Figure(data=[go.Pie(labels=list(condition_counts.keys()),
                                                   values=list(condition_counts.values()),
                                                   marker=dict(colors=[THEME['primary'], THEME['secondary'], 
                                                                      THEME['success'], THEME['warning'], 
                                                                      THEME['info'], THEME['danger']]))])
                fig_cond.update_layout(title="☁️ Weather Conditions", height=400)
                st.plotly_chart(fig_cond, use_container_width=True)
            
            with col2:
                # AQI chart if data available
                aqi_data = [r.get("aqi_index") for r in sorted(records, key=lambda x: x["date"])]
                if any(aqi is not None for aqi in aqi_data):
                    aqi_dates = [r["date"] for r in sorted(records, key=lambda x: x["date"]) if r.get("aqi_index")]
                    aqi_values = [r.get("aqi_index") for r in sorted(records, key=lambda x: x["date"]) if r.get("aqi_index")]
                    
                    fig_aqi = go.Figure()
                    fig_aqi.add_trace(go.Scatter(
                        x=aqi_dates, y=aqi_values, 
                        name="AQI Index",
                        mode='lines+markers',
                        line=dict(color=THEME['secondary'], width=3),
                        marker=dict(size=8, color=[get_aqi_color(val) for val in aqi_values])
                    ))
                    
                    fig_aqi.add_hline(y=1.5, line_dash="dash", line_color=THEME['success'], 
                                     annotation_text="Good/Moderate", annotation_position="right")
                    fig_aqi.add_hline(y=3.5, line_dash="dash", line_color=THEME['danger'],
                                     annotation_text="Unhealthy", annotation_position="right")
                    
                    fig_aqi.update_layout(
                        title="🌬️ Air Quality Index Trend",
                        xaxis_title="Date",
                        yaxis_title="AQI Level",
                        yaxis=dict(range=[0.5, 5.5], dtick=1),
                        template="plotly_white",
                        height=400,
                        hovermode="x unified"
                    )
                    st.plotly_chart(fig_aqi, use_container_width=True)
                else:
                    st.info("📊 No AQI data available yet. Start fetching from API or add manually!")
            
            col1, col2 = st.columns(2)
            
            with col1:
                # Humidity chart
                if humidities:
                    fig_hum = go.Figure()
                    fig_hum.add_trace(go.Box(y=humidities, name="Humidity %",
                                            marker=dict(color=THEME['success'])))
                    fig_hum.update_layout(
                        title="💧 Humidity Distribution",
                        yaxis_title="Humidity (%)",
                        template="plotly_white",
                        height=400,
                        showlegend=False
                    )
                    st.plotly_chart(fig_hum, use_container_width=True)


# ═══════════════════════════════════════════════════════════════════════
# PAGE: SETTINGS
# ═══════════════════════════════════════════════════════════════════════

elif page == "⚙️ Settings":
    st.markdown("### ⚙️ Settings & Configuration")
    
    tab1, tab2, tab3 = st.tabs(["🔑 API Settings", "📊 Data", "ℹ️ About"])
    
    with tab1:
        st.markdown("##### OpenWeatherMap API Configuration")
        
        if st.session_state.api_key:
            st.success(f"✅ API Key configured (…{st.session_state.api_key[-4:]})")
        else:
            st.info("ℹ️ No API key configured. Get one for free at https://openweathermap.org/")
        
        new_key = st.text_input("Enter API Key:", type="password", placeholder="Paste your OpenWeatherMap API key")
        
        col1, col2 = st.columns(2)
        
        with col1:
            if st.button("💾 Save API Key", use_container_width=True, type="primary"):
                if new_key:
                    st.session_state.cfg["api_key"] = new_key
                    st.session_state.api_key = new_key
                    save_all_data()
                    st.success("✅ API key saved successfully!")
                else:
                    st.error("❌ Please enter an API key.")
        
        with col2:
            if st.button("🗑️ Clear API Key", use_container_width=True):
                st.session_state.cfg["api_key"] = ""
                st.session_state.api_key = None
                save_all_data()
                st.info("API key cleared.")
    
    with tab2:
        st.markdown("##### Data Management")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            total_records = sum(len(records) for records in st.session_state.all_records.values())
            st.metric("📊 Total Records", total_records)
        
        with col2:
            total_cities = len(st.session_state.all_records)
            st.metric("📍 Cities", total_cities)
        
        with col3:
            data_file = Path(__file__).resolve().parent / "weather_data.json"
            if data_file.exists():
                size_kb = data_file.stat().st_size / 1024
                st.metric("💾 Data File", f"{size_kb:.1f} KB")
        
        st.divider()
        
        st.markdown("##### ⚠️ Danger Zone")
        
        if st.button("🗑️ Delete All Data", key="delete_all"):
            if st.session_state.all_records:
                st.session_state.all_records = {}
                save_all_data()
                st.rerun()
    
    with tab3:
        st.markdown("##### 🌦️ Weather Logger v2.0")
        st.info(
            "A beautiful, modern weather tracking application built with Streamlit.\n\n"
            "**Features:**\n"
            "• ✅ Fetch live weather from OpenWeatherMap API\n"
            "• ✅ Manually log weather records\n"
            "• ✅ Track multiple cities\n"
            "• ✅ Beautiful visualizations & analytics\n"
            "• ✅ Export data as CSV\n"
            "• ✅ Responsive design\n\n"
            "**Technologies:** Python • Streamlit • Plotly • Pandas"
        )
        
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("[🌐 OpenWeatherMap API](https://openweathermap.org/)")
        with col2:
            st.markdown("[📚 Streamlit Docs](https://docs.streamlit.io/)")


# ═══════════════════════════════════════════════════════════════════════
# FOOTER
# ═══════════════════════════════════════════════════════════════════════

st.divider()
st.markdown(
    "<p style='text-align: center; color: #999; font-size: 12px;'>"
    "🌦️ Weather Logger • Built with ❤️ using Streamlit | "
    "Data stored locally in JSON format"
    "</p>",
    unsafe_allow_html=True
)

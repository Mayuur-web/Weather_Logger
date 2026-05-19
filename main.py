"""
Daily weather data logger with OpenWeatherMap API integration.
Data is stored per-city in a JSON file.
"""

from __future__ import annotations

import json
import os
import statistics
import urllib.request
import urllib.error
from collections import Counter
from datetime import date
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parent / "weather_data.json"
CONFIG_FILE = Path(__file__).resolve().parent / "weather_config.json"

API_KEY = "30f120c0f78db885fde0d038c6a56bed"

# OpenWeatherMap free-tier endpoint
OWM_CURRENT_URL = "https://api.openweathermap.org/data/2.5/weather"
OWM_ONECALL_URL = "https://api.openweathermap.org/data/2.5/onecall"
OWM_POLLUTION_URL = "https://api.openweathermap.org/data/2.5/air_pollution"


# ---------------------------------------------------------------------------
# Config helpers (API key persistence)
# ---------------------------------------------------------------------------

def load_config() -> dict:
    if CONFIG_FILE.exists():
        with CONFIG_FILE.open(encoding="utf-8") as f:
            return json.load(f)
    return {}


def save_config(cfg: dict) -> None:
    with CONFIG_FILE.open("w", encoding="utf-8") as f:
        json.dump(cfg, f, indent=2)


def get_api_key(cfg: dict) -> str | None:
    """Return API key — hardcoded constant takes priority, then config file, then env var."""
    key = API_KEY or cfg.get("api_key") or os.environ.get("OWM_API_KEY", "")
    return key.strip() if key else None


# ---------------------------------------------------------------------------
# Data storage helpers (city-keyed dict)
# ---------------------------------------------------------------------------

def load_records() -> dict[str, list[dict]]:
    """Load all city records from disk.
    
    Returns a dict where each key is a normalised city name and
    each value is a list of daily weather records.
    """
    if not DATA_FILE.exists():
        return {}
    with DATA_FILE.open(encoding="utf-8") as f:
        raw = json.load(f)
    if not isinstance(raw, dict):
        # Migrate old flat list to a generic "unknown" city bucket
        if isinstance(raw, list):
            print("Migrating legacy flat data to city-keyed format …")
            return {"unknown": raw}
        raise ValueError("Corrupt data file: expected a JSON object.")
    return raw


def save_records(all_records: dict[str, list[dict]]) -> None:
    with DATA_FILE.open("w", encoding="utf-8") as f:
        json.dump(all_records, f, indent=2, ensure_ascii=False)


def city_key(name: str) -> str:
    """Normalise a city name to a consistent dict key."""
    return name.strip().lower()


def get_city_records(all_records: dict, city: str) -> list[dict]:
    return all_records.setdefault(city_key(city), [])


# ---------------------------------------------------------------------------
# OpenWeatherMap API
# ---------------------------------------------------------------------------

def _fetch_json(url: str) -> dict:
    with urllib.request.urlopen(url, timeout=10) as resp:
        return json.loads(resp.read().decode())


def fetch_current_weather(city_name: str, api_key: str) -> dict | None:
    """Fetch current weather for a city from OpenWeatherMap.
    
    Returns a normalised record dict ready to append, or None on error.
    """
    url = (
        f"{OWM_CURRENT_URL}"
        f"?q={urllib.parse.quote(city_name)}"
        f"&appid={api_key}"
        f"&units=metric"
    )
    try:
        data = _fetch_json(url)
    except urllib.error.HTTPError as exc:
        if exc.code == 401:
            print("  ✗ API error 401: invalid API key.")
        elif exc.code == 404:
            print(f"  ✗ City '{city_name}' not found.")
        else:
            print(f"  ✗ HTTP error {exc.code}: {exc.reason}")
        return None
    except Exception as exc:
        print(f"  ✗ Network error: {exc}")
        return None

    main = data.get("main", {})
    weather = data.get("weather", [{}])[0]
    wind = data.get("wind", {})
    rain = data.get("rain", {})
    
    # Fetch AQI data if coordinates available
    aqi_data = None
    if "coord" in data:
        lat, lon = data["coord"].get("lat"), data["coord"].get("lon")
        if lat is not None and lon is not None:
            aqi_data = fetch_aqi_data(lat, lon, api_key)
    
    record = {
        "date": date.today().isoformat(),
        "temp_high_c": main.get("temp_max", main.get("temp")),
        "temp_low_c": main.get("temp_min", main.get("temp")),
        "condition": weather.get("description", "unknown").lower(),
        "humidity_pct": main.get("humidity"),
        "rainfall_mm": rain.get("1h", 0.0),
        "wind_speed_ms": wind.get("speed"),
        "notes": f"Auto-fetched via OWM (feels like {main.get('feels_like', '?')} °C)",
        "source": "api",
    }
    
    # Add AQI data if available
    if aqi_data:
        record["aqi_index"] = aqi_data.get("aqi_index")
        record["pm25"] = aqi_data.get("pm25")
        record["pm10"] = aqi_data.get("pm10")
    
    return record


def fetch_aqi_data(latitude: float, longitude: float, api_key: str) -> dict | None:
    """Fetch air quality data from OpenWeatherMap Pollution API.
    
    Returns a dict with aqi_index, pm25, pm10, and other pollution metrics.
    """
    url = (
        f"{OWM_POLLUTION_URL}"
        f"?lat={latitude}"
        f"&lon={longitude}"
        f"&appid={api_key}"
    )
    try:
        data = _fetch_json(url)
    except urllib.error.HTTPError as exc:
        print(f"  ✗ AQI fetch error {exc.code}: {exc.reason}")
        return None
    except Exception as exc:
        print(f"  ✗ AQI network error: {exc}")
        return None
    
    if not data or "list" not in data or not data["list"]:
        return None
    
    current = data["list"][0]
    components = current.get("components", {})
    main = current.get("main", {})
    
    aqi_index = main.get("aqi", 0)
    
    return {
        "aqi_index": aqi_index,
        "pm25": components.get("pm2_5"),
        "pm10": components.get("pm10"),
        "no2": components.get("no2"),
        "o3": components.get("o3"),
        "so2": components.get("so2"),
        "co": components.get("co"),
    }


def get_aqi_level(aqi_index: int) -> tuple[str, str]:
    """Convert AQI index to level and description.
    
    Returns tuple of (level, description).
    AQI Scale: 1=Good, 2=Moderate, 3=Unhealthy for Sensitive, 4=Unhealthy, 5=Very Unhealthy
    """
    aqi_levels = {
        1: ("Good", "Air quality is satisfactory"),
        2: ("Moderate", "Acceptable, may be concerns for sensitive groups"),
        3: ("Unhealthy for Sensitive Groups", "Sensitive individuals may experience effects"),
        4: ("Unhealthy", "General public begins to experience effects"),
        5: ("Very Unhealthy", "Health warnings for the general public"),
    }
    return aqi_levels.get(aqi_index, ("Unknown", "Unable to determine air quality"))


# Lazy import urllib.parse (standard lib, always available)
import urllib.parse  # noqa: E402  (moved to top conceptually)


# ---------------------------------------------------------------------------
# Record management
# ---------------------------------------------------------------------------

def add_daily_record(
    records: list[dict],
    *,
    day: str,
    temp_high_c: float,
    temp_low_c: float,
    condition: str,
    humidity_pct: float | None = None,
    rainfall_mm: float = 0.0,
    wind_speed_ms: float | None = None,
    aqi_index: int | None = None,
    pm25: float | None = None,
    pm10: float | None = None,
    notes: str = "",
    source: str = "manual",
) -> None:
    entry = {
        "date": day.strip(),
        "temp_high_c": float(temp_high_c),
        "temp_low_c": float(temp_low_c),
        "condition": condition.strip().lower(),
        "humidity_pct": None if humidity_pct is None else float(humidity_pct),
        "rainfall_mm": float(rainfall_mm),
        "wind_speed_ms": None if wind_speed_ms is None else float(wind_speed_ms),
        "aqi_index": None if aqi_index is None else int(aqi_index),
        "pm25": None if pm25 is None else float(pm25),
        "pm10": None if pm10 is None else float(pm10),
        "notes": notes.strip(),
        "source": source,
    }
    # Avoid duplicate entries for the same date
    existing_dates = {r["date"] for r in records}
    if entry["date"] in existing_dates:
        print(f"  Note: a record for {entry['date']} already exists. Overwriting.")
        records[:] = [r for r in records if r["date"] != entry["date"]]
    records.append(entry)


# ---------------------------------------------------------------------------
# Display helpers
# ---------------------------------------------------------------------------

def display_all(records: list[dict], city: str) -> None:
    if not records:
        print("No records yet.")
        return
    print(f"\n=== {city.title()} — {len(records)} day(s) ===")
    print(f"{'Date':<12} {'High':>7} {'Low':>7} {'Condition':<20} {'Hum%':>5} {'Rain':>7} {'Src':>6}")
    print("─" * 68)
    for r in sorted(records, key=lambda x: x["date"]):
        hum = "" if r["humidity_pct"] is None else f"{r['humidity_pct']:.0f}"
        src = r.get("source", "")[:6]
        print(
            f"{r['date']:<12} {r['temp_high_c']:>7.1f} {r['temp_low_c']:>7.1f} "
            f"{r['condition']:<20} {hum:>5} {r['rainfall_mm']:>7.1f} {src:>6}"
        )


def display_statistics(records: list[dict], city: str) -> None:
    if not records:
        print("No data to summarise.")
        return

    highs = [r["temp_high_c"] for r in records]
    lows = [r["temp_low_c"] for r in records]
    rains = [r["rainfall_mm"] for r in records]
    hums = [r["humidity_pct"] for r in records if r["humidity_pct"] is not None]

    print(f"\n--- Statistics for {city.title()} ---")
    print(f"Days logged:           {len(records)}")
    print(f"Average high (°C):     {statistics.mean(highs):.1f}")
    print(f"Average low (°C):      {statistics.mean(lows):.1f}")
    print(f"Highest recorded (°C): {max(highs):.1f}")
    print(f"Lowest recorded (°C):  {min(lows):.1f}")
    print(f"Total rainfall (mm):   {sum(rains):.1f}")
    if hums:
        print(f"Average humidity (%):  {statistics.mean(hums):.1f}")

    by_condition = Counter(r["condition"] for r in records)
    print("\nDays by condition:")
    for cond, count in by_condition.most_common():
        print(f"  {cond:<22} {count}")

    dates_sorted = sorted(r["date"] for r in records)
    print(f"\nDate range: {dates_sorted[0]} → {dates_sorted[-1]}")


def list_cities(all_records: dict) -> None:
    if not all_records:
        print("No cities on record.")
        return
    print("\nCities on record:")
    for city, recs in sorted(all_records.items()):
        dates = sorted(r["date"] for r in recs)
        span = f"{dates[0]} → {dates[-1]}" if dates else "—"
        print(f"  {city:<22} {len(recs):>4} day(s)   {span}")


# ---------------------------------------------------------------------------
# Input helpers
# ---------------------------------------------------------------------------

def prompt_float(label: str, default: float | None = None) -> float:
    while True:
        raw = input(f"{label}" + (f" [{default}]" if default is not None else "") + ": ").strip()
        if raw == "" and default is not None:
            return float(default)
        try:
            return float(raw)
        except ValueError:
            print("  Please enter a number.")


def prompt_optional_float(label: str) -> float | None:
    raw = input(f"{label} (Enter to skip): ").strip()
    if not raw:
        return None
    try:
        return float(raw)
    except ValueError:
        print("  Invalid number; field skipped.")
        return None


def prompt_city() -> str:
    while True:
        city = input("City name: ").strip()
        if city:
            return city
        print("  City name cannot be empty.")


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main() -> None:
    all_records = load_records()
    cfg = load_config()

    api_key = get_api_key(cfg)
    if api_key:
        print(f"Weather logger  |  API key: …{api_key[-4:]}  |  Data: {DATA_FILE.name}")
    else:
        print(f"Weather logger  |  No API key set  |  Data: {DATA_FILE.name}")

    while True:
        print("\n 1) Fetch today's weather via API (by city)")
        print(" 2) Add record manually (by city)")
        print(" 3) Show records for a city")
        print(" 4) Show statistics for a city")
        print(" 5) List all cities")
        print(" 6) Set / update API key")
        print(" 7) Quit")
        choice = input("Choose [1-7]: ").strip()

        # ── 1: API fetch ────────────────────────────────────────────────────
        if choice == "1":
            if not api_key:
                print("  No API key configured. Use option 6 to set one.")
                continue
            city = prompt_city()
            print(f"  Fetching weather for '{city}' …")
            rec = fetch_current_weather(city, api_key)
            if rec:
                city_records = get_city_records(all_records, city)
                add_daily_record(
                    city_records,
                    day=rec["date"],
                    temp_high_c=rec["temp_high_c"],
                    temp_low_c=rec["temp_low_c"],
                    condition=rec["condition"],
                    humidity_pct=rec.get("humidity_pct"),
                    rainfall_mm=rec.get("rainfall_mm", 0.0),
                    wind_speed_ms=rec.get("wind_speed_ms"),
                    notes=rec.get("notes", ""),
                    source="api",
                )
                save_records(all_records)
                print(
                    f"  Saved: {rec['date']}  "
                    f"H={rec['temp_high_c']:.1f}°C  L={rec['temp_low_c']:.1f}°C  "
                    f"{rec['condition']}"
                )

        # ── 2: Manual entry ─────────────────────────────────────────────────
        elif choice == "2":
            city = prompt_city()
            today = date.today().isoformat()
            day = input(f"Date (YYYY-MM-DD) [{today}]: ").strip() or today
            hi = prompt_float("High temp (°C)")
            lo = prompt_float("Low temp (°C)")
            if lo > hi:
                hi, lo = lo, hi
            cond = input("Condition (e.g. sunny, cloudy, rain): ").strip() or "unknown"
            hum = prompt_optional_float("Humidity (%)")
            rain = prompt_float("Rainfall (mm)", 0.0)
            wind = prompt_optional_float("Wind speed (m/s)")
            notes = input("Notes (optional): ").strip()
            city_records = get_city_records(all_records, city)
            add_daily_record(
                city_records,
                day=day,
                temp_high_c=hi,
                temp_low_c=lo,
                condition=cond,
                humidity_pct=hum,
                rainfall_mm=rain,
                wind_speed_ms=wind,
                notes=notes,
                source="manual",
            )
            save_records(all_records)
            print("  Saved.")

        # ── 3: Show records ──────────────────────────────────────────────────
        elif choice == "3":
            city = prompt_city()
            key = city_key(city)
            if key not in all_records:
                print(f"  No records found for '{city}'.")
            else:
                display_all(all_records[key], city)

        # ── 4: Statistics ────────────────────────────────────────────────────
        elif choice == "4":
            city = prompt_city()
            key = city_key(city)
            if key not in all_records:
                print(f"  No records found for '{city}'.")
            else:
                display_statistics(all_records[key], city)

        # ── 5: List cities ───────────────────────────────────────────────────
        elif choice == "5":
            list_cities(all_records)

        # ── 6: Set API key ───────────────────────────────────────────────────
        elif choice == "6":
            new_key = input("Paste your OpenWeatherMap API key: ").strip()
            if new_key:
                cfg["api_key"] = new_key
                save_config(cfg)
                api_key = new_key
                print(f"  API key saved (…{new_key[-4:]}).")
            else:
                print("  No key entered; nothing changed.")

        # ── 7: Quit ──────────────────────────────────────────────────────────
        elif choice == "7":
            save_records(all_records)
            print("Goodbye.")
            break

        else:
            print("  Invalid choice.")


if __name__ == "__main__":
    main()
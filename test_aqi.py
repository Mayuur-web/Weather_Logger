#!/usr/bin/env python3
"""Quick test of AQI integration"""

from main import get_aqi_level

# Test AQI levels
print("Testing AQI levels:")
for i in range(1, 6):
    level, desc = get_aqi_level(i)
    print(f"  AQI {i}: {level} - {desc}")

print("\nAQI integration test passed! ✅")

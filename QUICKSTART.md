# 🚀 Quick Start Guide - Weather Logger

## ⚡ 30-Second Setup

### Windows Users
1. **Install Python** (if not already installed)
   - Download from https://www.python.org/downloads/
   - Run installer, check "Add Python to PATH"

2. **Open Command Prompt in this folder**
   - Right-click folder → Open in Terminal
   - Or: `cd path\to\Weather_Logger`

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the app**
   ```bash
   streamlit run app.py
   ```

**OR simply double-click `run.bat`** ✨

### Mac/Linux Users
```bash
python3 -m pip install -r requirements.txt
streamlit run app.py
```

## 📋 First Steps After Launch

### 1️⃣ **Set Up API Key** (Optional but Recommended)
- Go to **⚙️ Settings** tab
- Click **🔑 API Settings**
- Get free API key from https://openweathermap.org/
- Paste it and click **💾 Save API Key**

### 2️⃣ **Add Your First Record**
Two options:

**Option A: Fetch from API** (Easiest)
- Go to **➕ Add Record**
- Click **📡 Fetch from API** tab
- Type your city name
- Click **🔄 Fetch Weather**
- Done! ✅

**Option B: Manual Entry**
- Go to **➕ Add Record**
- Click **✍️ Manual Entry** tab
- Fill in the form
- Click **💾 Save Record**

### 3️⃣ **View Your Data**
- Go to **🔍 View Records**
- Select a city from sidebar
- See all logged records in table
- Download as CSV if needed

### 4️⃣ **Check Analytics**
- Go to **📈 Statistics**
- Select a city from sidebar
- View beautiful charts and statistics
- Analyze trends!

## 🎯 Common Tasks

### Add Weather for Multiple Cities
1. Add Record → Manual Entry
2. Change city name each time
3. Different cities auto-organize!

### Download My Data
1. View Records tab
2. Select a city
3. Click **📥 Download as CSV** button

### Compare Cities
1. Dashboard shows all cities at once
2. Check latest conditions for each
3. Compare temperatures and conditions

### Reset All Data
1. ⚙️ Settings
2. 📊 Data Management
3. Click **🗑️ Delete All Data**

### Change API Key
1. ⚙️ Settings
2. 🔑 API Settings
3. Paste new key and save

## 📊 Understanding the Dashboard

| Icon | Meaning |
|------|---------|
| 🌦️ | Weather Logger |
| 📊 | Dashboard / Overview |
| ➕ | Add new record |
| 🔍 | Search / View |
| 📈 | Statistics / Charts |
| ⚙️ | Settings |
| ✅ | Success / Connected |
| ⚠️ | Warning / Not set |
| 📡 | API / Network |
| ✍️ | Manual entry |

## 🆘 Troubleshooting

### "City not found" error
- Check spelling (case doesn't matter)
- Try full city name (e.g., "Mumbai" not "Mumbai City")
- Some small towns may not have API data

### "Invalid API key" error
- Copy-paste again carefully
- Check for extra spaces
- Verify key is from openweathermap.org
- Keys may take 10 minutes to activate

### App won't start
- Make sure Python is installed: `python --version`
- Install dependencies: `pip install -r requirements.txt`
- Try: `python -m streamlit run app.py`

### Data won't save
- Check folder permissions
- Try saving with shorter city names
- Ensure JSON file isn't open in editor

## 💡 Pro Tips

1. **Add historical data**: Use Manual Entry with past dates
2. **Track multiple cities**: Each city keeps separate history
3. **Export regularly**: Download CSV before major changes
4. **API fetch daily**: Set a reminder to auto-log current weather
5. **Use notes**: Record special events ("Heavy storm", "Record heat")

## 🎨 Customizing Colors

To change theme colors, edit `app.py`:
```python
THEME = {
    "primary": "#0066CC",      # Change this color
    "secondary": "#FF6B35",    # And this
    # ... etc
}
```

## 📱 Mobile & Tablet

App works on mobile but better on desktop for:
- Wider charts
- More data at once
- Better form layout

## 🔄 Data Backup

**Your data is safe!** Stored in:
- `weather_data.json` - Weather records
- `weather_config.json` - Settings (API key)

**Backup tip**: Keep copies of JSON files!

## 🚀 Next Steps

- Add data for your city
- Wait for multiple days of data
- View trends in Statistics
- Export and analyze in Excel/Sheets
- Share CSV with friends

---

**Having fun tracking weather? 🌦️**

Enjoy your new dashboard! 🎉

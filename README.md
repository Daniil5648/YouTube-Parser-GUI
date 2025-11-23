# 🎬 YouTube Channel Scraper

GUI application for searching YouTube channels and extracting contact information. A powerful tool for marketers and researchers.

## 🚀 Features

- 🔍 **Channel Search** by keywords via YouTube API

- 📧 **Auto-extract** emails from channel descriptions

- 📊 **Collect statistics** (subscribers, video count)

- 💾 **Export to CSV** with UTF-8 encoding

- 🎨 **Modern GUI** with CustomTkinter

- ⚡ **Multi-threading** - non-blocking interface

- 📈 **Progress tracking** with real-time updates

## 🛠️ Tech Stack

- **GUI:** Python + CustomTkinter

- **API:** YouTube Data API v3

- **Data Processing:** pandas, regex

- **Export:** CSV with proper encoding

## ⚡ Quick Start

```bash
# 1. Clone repository
git clone https://github.com/Daniil5648/YouTube-Parser-GUI.git
cd YouTube-Parser-GUI

# 2. Create virtual environment
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run application
python main.py
```

# 🔑 API Setup
- Get YouTube Data API key from [Google Cloud Console](https://console.cloud.google.com/)

- Enable YouTube Data API v3

- Enter your API key in the application

# 🎯 Usage
- Enter keywords for channel search

- Provide YouTube API key

- Click "Start Search" - app will find channels and extract emails

- Export results to CSV with one click

# 📊 Output Data
- The application exports CSV files with following columns:

- Channel Name - Title of the YouTube channel

- Channel URL - Direct link to the channel

- Email - Extracted contact email (if found)

- Subscribers - Number of subscribers

- Video Count - Total videos on channel

# 💰 For Clients
This project demonstrates:

- ✅ API Integration - YouTube Data API v3
- ✅ GUI Development - Modern desktop application
- ✅ Data Processing - Email extraction and analysis
- ✅ File Export - CSV generation with pandas
- ✅ Multi-threading - Responsive UI during operations
- ✅ Error Handling - Robust API error management

# 📞 Contact
- Developer: [@wexxside](https://t.me/wexxside)
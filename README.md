# 📊 Real-Time Stock Dashboard

A simple but powerful real-time stock monitoring dashboard built in **Python** using [Streamlit](https://streamlit.io/), [yfinance](https://pypi.org/project/yfinance/), [Plotly](https://plotly.com/python/), and [pandas](https://pandas.pydata.org/).

This project fetches **live market data** (from Yahoo Finance) and presents it in a clean, interactive interface. You can enter any stock ticker symbol (e.g. `AAPL`, `TSLA`, `MSFT`) and view:

✅ Latest live stock price  
✅ Interactive candlestick chart  
✅ Automatic updates every minute (cached for efficiency)  

Future updates may include multiple ticker comparisons, moving averages, and technical indicators. 🚀  

---

## 🖼 Demo Screenshot

Example with Apple ($AAPL):

![Stock Dashboard Example](https://via.placeholder.com/900x400.png?text=Your+Dashboard+Screenshot+Here)

*(Replace the placeholder with an actual screenshot from Streamlit once you run it!)*

---

## ⚙️ Installation & Setup

### 1. Clone the repo
```bash
git clone https://github.com/your-username/stock-dashboard.git
cd stock-dashboard
```

### 2. Create virtual environment (recommended)
```bash
python -m venv venv
source venv/bin/activate   # On Linux/Mac
venv\Scripts\activate      # On Windows
```

##  Install requirements
 Either install directly:
```bash
pip install streamlit yfinance plotly pandas
```
###  🚀 Running the Dashboard

```bash
streamlit run stock_dashboard.py
```

###  🛠 Project Structure
```text
📂 stock-dashboard
 ├── stock_dashboard.py   # Main dashboard script
 ├── requirements.txt     # Project dependencies
 └── README.md            # You are here 🎉
 ```

 

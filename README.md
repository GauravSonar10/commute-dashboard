# 🚗 AI Smart Commute Intelligence Dashboard

A real-time traffic and commute forecasting dashboard built with Streamlit, TomTom Routing API, and OpenWeather API.

---

## 🖥 Demo

> Enter any two locations → Click **Generate Forecast** → Get live traffic, weather, route comparison, and AI alerts.

---

## ✅ Features

- 🚦 **Real-Time Traffic** — Live routing data via TomTom API
- 🏆 **Route Comparison** — Up to 3 alternative routes ranked 🥇🥈🥉
- 🗺 **Interactive Map** — PyDeck route visualization
- 📊 **Traffic Gauge** — Plotly congestion severity meter
- 🌦 **Weather Integration** — Live temperature, humidity & conditions
- 🧠 **Commute Score** — 0–100 score based on delay
- ⏱ **ETA Prediction** — Estimated arrival time
- 📈 **Historical Analytics** — Delay & travel time trend charts
- 🚨 **AI Traffic Alerts** — Smart alert engine based on conditions
- ⬇ **CSV Export** — Download commute report
- 🔁 **Auto Refresh** — Dashboard refreshes every 60 seconds
- 💾 **Session Persistence** — History saved across sessions via CSV

---

## 🚀 Tech Stack

| Tool | Purpose |
|---|---|
| Streamlit | Web UI framework |
| TomTom Routing API | Real-time traffic & routing |
| wttr.in | Weather data |
| Plotly | Traffic gauge chart |
| PyDeck | Interactive route map |
| Pandas | Data handling & history |
| streamlit-autorefresh | Auto page refresh |
| python-dotenv | API key management |

---

## ⚙ Setup & Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/commute-dashboard.git
cd commute-dashboard
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Add your API keys

Create a `.env` file in the root folder:

```
TOMTOM_API_KEY=your_tomtom_api_key_here
```

> Get your free TomTom API key at: https://developer.tomtom.com

### 4. Run the app

```bash
streamlit run app.py
```

---

## 📁 Project Structure

```
commute-dashboard/
│
├── app.py                  # Main Streamlit dashboard
├── traffic.py              # TomTom API — routing & geocoding
├── weather.py              # Weather data fetching
├── llm.py                  # Alert generation logic
├── traffic_history.csv     # Auto-generated history log
├── .env                    # API keys (never commit this)
├── .gitignore              # Excludes .env and sensitive files
├── requirements.txt        # Python dependencies
└── README.md               # Project documentation
```

---

## 🔑 API Keys Required

| API | Free Tier | Link |
|---|---|---|
| TomTom | ✅ 2,500 requests/day free | https://developer.tomtom.com |
| wttr.in | ✅ Completely free, no key needed | https://wttr.in |

---

## 📸 Screenshots

> *(Add screenshots of your dashboard here)*

---

## 🙋 Author

Built by **Gaurav** as an AI Portfolio Project.

---

## 📄 License

MIT License — feel free to use and modify.
# 🚗 AI Smart Commute Intelligence Dashboard

A real-time traffic intelligence dashboard built with **Streamlit**, **TomTom Routing API**, and **wttr.in Weather API**.

The application helps users analyze traffic conditions, compare routes, visualize journeys on an interactive map, monitor congestion levels, and receive smart commute alerts.

---

## ✨ Features

* 🚦 Real-Time Traffic Analysis
* 🗺 Interactive Route Visualization
* 🏆 Alternative Route Comparison
* 🌦 Live Weather Information
* 📊 Traffic Congestion Gauge
* ⏱ ETA Prediction
* 🧠 Smart Traffic Alerts
* 📈 Historical Traffic Analytics
* 🔄 Auto Refresh Every 60 Seconds
* 📥 Downloadable Commute Reports (CSV)
* 💾 Session-Based Traffic History Storage

---

## 🛠 Tech Stack

| Technology             | Purpose                     |
| ---------------------- | --------------------------- |
| Streamlit              | Web Application Framework   |
| TomTom Routing API     | Traffic & Route Data        |
| wttr.in                | Weather Information         |
| Plotly                 | Traffic Gauge Charts        |
| PyDeck                 | Interactive Maps            |
| Pandas                 | Data Processing             |
| Python Dotenv          | Secure API Key Management   |
| Streamlit Auto Refresh | Automatic Dashboard Updates |

---

## 📁 Project Structure

```text
commute-dashboard/
│
├── app.py
├── traffic.py
├── weather.py
├── llm.py
├── requirements.txt
├── .gitignore
├── README.md
├── .env                 # Local only (not uploaded)
└── traffic_history.csv
```

---

## 🚀 Installation

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/commute-dashboard.git
cd commute-dashboard
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it:

**Windows**

```bash
venv\Scripts\activate
```

**Mac/Linux**

```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root:

```env
TOMTOM_API_KEY=your_tomtom_api_key
```

---

## 🔑 API Requirements

### TomTom Routing API

Create a free developer account and generate an API key:

https://developer.tomtom.com

Free tier includes generous daily requests suitable for personal and portfolio projects.

### Weather Service

This project uses:

https://wttr.in

No API key required.

---

## ▶ Running the Application

```bash
streamlit run app.py
```

Open your browser and navigate to:

```text
http://localhost:8501
```

---

## 📊 Dashboard Capabilities

The dashboard provides:

* Distance Calculation
* Travel Time Estimation
* Traffic Delay Monitoring
* Route Ranking
* Congestion Visualization
* Weather Conditions
* ETA Forecasting
* Traffic Trend Analysis
* Historical Data Tracking
* CSV Report Export

---

## 🔒 Security

API keys are stored using environment variables.

The `.env` file is excluded from version control through `.gitignore`.

Never commit API keys or credentials to GitHub.

---

## 📸 Screenshots

Add screenshots here after deployment.

Example:

* Dashboard Overview
* Route Comparison
* Interactive Map
* Traffic Analytics

---

## 🎯 Future Improvements

* Machine Learning Delay Prediction
* Google Maps Integration
* User Authentication
* Multi-City Analytics
* Traffic Incident Detection
* Real-Time Notifications
* Cloud Deployment

---

## 👨‍💻 Author

Gaurav

Portfolio Project – AI Smart Commute Intelligence Dashboard

---

## 📜 License

MIT License

Feel free to use, modify, and distribute this project.

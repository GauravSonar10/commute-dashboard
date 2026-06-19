import streamlit as st
import pydeck as pdk
import pandas as pd
import plotly.graph_objects as go
import os

from datetime import datetime, timedelta

try:
    from streamlit_autorefresh import st_autorefresh
    AUTOREFRESH_AVAILABLE = True
except ImportError:
    AUTOREFRESH_AVAILABLE = False

from traffic import get_traffic_data
from weather import get_weather_data
from llm import generate_alert


st.set_page_config(
    page_title="AI Smart Commute Intelligence",
    page_icon="🚗",
    layout="wide"
)


if AUTOREFRESH_AVAILABLE:
    st_autorefresh(interval=60000, key="traffic_refresh")
else:
    st.sidebar.warning(
        "⚠ Auto-refresh disabled. "
        "Run: pip install streamlit-autorefresh"
    )


st.markdown("""
<style>

.main {
    padding-top: 1rem;
}

.metric-card {
    background-color: #161b22;
    padding: 20px;
    border-radius: 15px;
}

.hero-card {
    padding: 25px;
    border-radius: 20px;
    background: linear-gradient(
        90deg,
        #11998e,
        #38ef7d
    );
    color: white;
}

</style>
""", unsafe_allow_html=True)



if "history" not in st.session_state:
    st.session_state.history = []


history_file = "traffic_history.csv"

if os.path.exists(history_file):
    try:
        old_history = pd.read_csv(history_file)
        if len(st.session_state.history) == 0:
            st.session_state.history = old_history.to_dict("records")
    except:
        pass


st.title("🚗 AI Smart Commute Intelligence Dashboard")

st.caption(
    f"Last Updated: "
    f"{datetime.now().strftime('%d %b %Y | %I:%M:%S %p')}"
)


col1, col2 = st.columns(2)

with col1:
    start_location = st.text_input("📍 Start Location", "MG Road Bangalore")

with col2:
    end_location = st.text_input("🏁 Destination", "Whitefield Bangalore")



if st.button("🚀 Generate Forecast"):

    try:

        data, coords = get_traffic_data(start_location, end_location)

        routes = data.get("routes", [])

        if len(routes) == 0:
            st.error("No route returned.")
            st.json(data)
            st.stop()

        route = routes[0]
        summary = route["summary"]

        travel_time = summary["travelTimeInSeconds"] // 60
        delay = summary["trafficDelayInSeconds"] // 60
        distance = round(summary["lengthInMeters"] / 1000, 1)


        weather = get_weather_data(start_location)

        temperature = weather["temp"]
        humidity = weather["humidity"]
        weather_desc = weather["description"]


        eta = datetime.now() + timedelta(minutes=travel_time)



        commute_score = max(100 - (delay * 3), 10)

        if commute_score >= 85:
            score_label = "Excellent"
        elif commute_score >= 60:
            score_label = "Good"
        else:
            score_label = "Poor"

        current_hour = datetime.now().hour

        if 7 <= current_hour <= 10:
            traffic_window = "🌅 Morning Rush Hour"
        elif 17 <= current_hour <= 20:
            traffic_window = "🌇 Evening Rush Hour"
        else:
            traffic_window = "🌙 Off Peak Hours"

        vibe, advice = generate_alert(delay)


        history_record = {
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "travel_time": travel_time,
            "delay": delay
        }

        st.session_state.history.append(history_record)

        history_df = pd.DataFrame(st.session_state.history)
        history_df.to_csv(history_file, index=False)



        predicted_delay = delay

        if len(history_df) >= 3:
            predicted_delay = round(history_df["delay"].tail(5).mean())


        st.markdown(
            f"""
            <div class="hero-card">
            <h2>{vibe}</h2>
            <h4>{advice}</h4>
            </div>
            """,
            unsafe_allow_html=True
        )

        st.write("")


        c1, c2, c3, c4, c5, c6 = st.columns(6)

        c1.metric("Distance", f"{distance} km")
        c2.metric("Travel Time", f"{travel_time} min")
        c3.metric("Delay", f"{delay} min")
        c4.metric("ETA", eta.strftime("%I:%M %p"))
        c5.metric("Routes", len(routes))
        c6.metric("Score", f"{commute_score}/100")

        st.write("")


        st.subheader("🌦 Weather Conditions")

        wc1, wc2, wc3 = st.columns(3)

        wc1.metric("Temperature", f"{temperature} °C")
        wc2.metric("Humidity", f"{humidity}%")
        wc3.metric("Condition", weather_desc)


        st.subheader("🧠 AI Commute Summary")

        st.info(
            f"""
Traffic between {start_location} and {end_location}
is currently showing {vibe}.

Estimated travel time is {travel_time} minutes.
Expected delay is {delay} minutes.

Current traffic window: {traffic_window}
Predicted delay in the next 30 minutes: {predicted_delay} minutes.
Commute score: {commute_score}/100 ({score_label})
"""
        )



        st.subheader("🚨 Traffic Alerts")

        alerts = []

        if delay > 20:
            alerts.append("🚧 Heavy congestion detected.")

        if delay > 10:
            alerts.append("⚠ Expect travel delays.")

        if weather_desc.lower() in ["rain", "thunderstorm", "drizzle"]:
            alerts.append("🌧 Weather may affect traffic.")

        if len(alerts) == 0:
            alerts.append("✅ No major traffic alerts.")

        for alert in alerts:
            st.warning(alert)


        st.subheader("🚦 Traffic Severity Gauge")

        congestion_score = min(delay * 5, 100)

        gauge = go.Figure(
            go.Indicator(
                mode="gauge+number",
                value=congestion_score,
                title={"text": "Congestion %"},
                gauge={
                    "axis": {"range": [0, 100]},
                    "bar": {"color": "red"},
                    "steps": [
                        {"range": [0, 30], "color": "green"},
                        {"range": [30, 60], "color": "orange"},
                        {"range": [60, 100], "color": "red"},
                    ],
                },
            )
        )

        st.plotly_chart(gauge, width='stretch')


        st.subheader("🏆 Route Comparison")

        comparison = []

        for idx, r in enumerate(routes):
            s = r["summary"]
            comparison.append(
                {
                    "Route": f"Route {idx+1}",
                    "Distance (km)": round(s["lengthInMeters"] / 1000, 1),
                    "Travel Time (min)": s["travelTimeInSeconds"] // 60,
                    "Delay (min)": s["trafficDelayInSeconds"] // 60
                }
            )

        comparison_df = pd.DataFrame(comparison)
        comparison_df = comparison_df.sort_values("Travel Time (min)")

        medals = ["🥇", "🥈", "🥉"]

        for i in range(min(len(comparison_df), 3)):
            comparison_df.iloc[
                i,
                comparison_df.columns.get_loc("Route")
            ] = medals[i] + " " + comparison_df.iloc[i]["Route"]

        st.dataframe(comparison_df, width='stretch')

        fastest = comparison_df.iloc[0]

        st.success(
            f"Fastest Route: {fastest['Route']} — "
            f"{fastest['Travel Time (min)']} min"
        )


        st.subheader("📍 Route Details")

        for idx, r in enumerate(routes):
            s = r["summary"]
            with st.expander(f"Route {idx+1}"):
                st.write(f"Distance: {round(s['lengthInMeters']/1000,1)} km")
                st.write(f"Travel Time: {s['travelTimeInSeconds']//60} min")
                st.write(f"Delay: {s['trafficDelayInSeconds']//60} min")


        st.subheader("🗺 Interactive Route Map")

        path_data = []
        route_colors = [[255, 0, 0], [0, 150, 255], [0, 255, 100]]

        for idx, r in enumerate(routes):
            if "legs" not in r:
                continue
            path = []
            for point in r["legs"][0]["points"]:
                path.append([point["longitude"], point["latitude"]])
            path_data.append(
                {
                    "path": path,
                    "color": route_colors[idx % len(route_colors)]
                }
            )

        line_layer = pdk.Layer(
            "PathLayer",
            path_data,
            get_path="path",
            get_color="color",
            width_scale=20,
            width_min_pixels=4,
        )

        marker_layer = pdk.Layer(
            "ScatterplotLayer",
            [
                {"lat": coords[0], "lon": coords[1]},
                {"lat": coords[2], "lon": coords[3]}
            ],
            get_position="[lon, lat]",
            get_radius=700,
        )

        st.pydeck_chart(
            pdk.Deck(
                layers=[line_layer, marker_layer],
                initial_view_state=pdk.ViewState(
                    latitude=coords[0],
                    longitude=coords[1],
                    zoom=10
                )
            )
        )



        st.subheader("📈 Delay Trend")

        history_df = pd.DataFrame(st.session_state.history)

        if len(history_df) > 0:
            history_df["timestamp"] = pd.to_datetime(history_df["timestamp"])
            st.line_chart(history_df.set_index("timestamp")["delay"])

        st.subheader("📈 Travel Time Trend")

        if len(history_df) > 0:
            st.line_chart(history_df.set_index("timestamp")["travel_time"])



        st.subheader("🔥 Historical Traffic Log")
        st.dataframe(history_df.tail(20), width='stretch')



        report = pd.DataFrame(
            [
                {
                    "Start": start_location,
                    "Destination": end_location,
                    "Distance": distance,
                    "Travel Time": travel_time,
                    "Delay": delay,
                    "Weather": weather_desc,
                    "Timestamp": datetime.now()
                }
            ]
        )

        csv = report.to_csv(index=False)

        st.download_button(
            "⬇ Download Report",
            csv,
            "commute_report.csv",
            "text/csv"
        )



        with st.expander("🔍 Raw API Response"):
            st.json(data)

    except Exception as e:
        st.error(f"Error: {str(e)}")


st.markdown("---")

st.markdown(
    """
### 🚀 Tech Stack

- Streamlit
- TomTom Routing API
- OpenWeather API
- Plotly
- PyDeck
- Pandas

### 📊 Features

✅ Real-Time Traffic  
✅ Route Comparison  
✅ Historical Analytics  
✅ Commute Score  
✅ Traffic Prediction  
✅ Weather Integration  
✅ Downloadable Reports  
✅ Interactive Maps  

"""
)
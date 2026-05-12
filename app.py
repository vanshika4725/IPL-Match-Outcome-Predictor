import streamlit as st
import pandas as pd

# Page Config
st.set_page_config(
    page_title="IPL Predictor",
    page_icon="🏏",
    layout="centered"
)

# Custom Styling
st.markdown("""
<style>

.stApp {
    background: linear-gradient(to right, #141E30, #243B55);
    color: white;
}

h1, h2, h3, h4 {
    color: #FFD700;
    text-align: center;
}

.stButton>button {
    background-color: #FFD700;
    color: black;
    font-size: 18px;
    border-radius: 10px;
    height: 3em;
    width: 100%;
    font-weight: bold;
    border: none;
}

.stButton>button:hover {
    background-color: #ffcc00;
    color: black;
}

[data-testid="stSidebar"] {
    background-color: #111827;
}

.stSelectbox label {
    color: white !important;
    font-weight: bold;
}

.stMarkdown, .stText, p {
    color: white;
}

</style>
""", unsafe_allow_html=True)

# Load CSV Data
data = pd.read_csv("ipl_stats.csv")

# Main Title
st.title("🏏 IPL Match Outcome Predictor")
st.markdown("### Predict match results using toss, venue & team insights")

# Sidebar
st.sidebar.markdown("## 🏏 IPL Dashboard")
st.sidebar.info(
    "Select teams, toss winner and venue to predict the IPL match winner."
)

# Teams
teams = ["MI", "CSK", "RCB", "KKR"]

# User Inputs
team1 = st.selectbox("Select Team 1", teams)
team2 = st.selectbox("Select Team 2", teams)
toss = st.selectbox("Toss Winner", [team1, team2])
venue = st.selectbox(
    "Venue",
    ["Mumbai", "Chennai", "Bangalore", "Kolkata"]
)

# Same Team Validation
if team1 == team2:
    st.error("❌ Please select different teams")

# Team Logos
logos = {
    "MI": "mi.png",
    "CSK": "csk.logo.jpg",
    "RCB": "rcb.jpg",
    "KKR": "kkr.jpg"
}

# Show Logos
col1, col2 = st.columns(2)

with col1:
    st.image(logos[team1], width=180)

with col2:
    st.image(logos[team2], width=180)

# Prediction Button
if st.button("Predict Winner 🔮"):

    if team1 == team2:
        st.stop()

    # Filter Team Data
    t1 = data[
        (data["team"] == team1) &
        (data["venue"] == venue)
    ]

    t2 = data[
        (data["team"] == team2) &
        (data["venue"] == venue)
    ]

    # Default Win %
    w1 = 50
    w2 = 50

    # Safe Checks
    if not t1.empty:
        w1 = t1.iloc[0]["win_percent"]

    if not t2.empty:
        w2 = t2.iloc[0]["win_percent"]

    # Winner Logic
    if w1 > w2:
        winner = team1
    elif w2 > w1:
        winner = team2
    else:
        winner = toss

    # Player of Match
    players = {
        "MI": "Rohit Sharma",
        "CSK": "MS Dhoni",
        "RCB": "Virat Kohli",
        "KKR": "Andre Russell"
    }

    player = players[winner]

    # Success Effects
    st.success("Prediction generated successfully! 🎉")
    st.balloons()

    # Result Card
    st.markdown("---")

    st.markdown(f"# 🏆 Winner: {winner}")

    st.markdown(
        f"## 🌟 Player of the Match: {player}"
    )

    st.subheader("📊 Winning Probability")

    st.write(f"✅ {team1}: {w1}%")
    st.write(f"✅ {team2}: {w2}%")

    st.info(
        f"{winner} has better historical performance at {venue}"
    )

# Footer
st.markdown("---")
st.write("📊 Based on historical IPL venue-wise win percentage data")
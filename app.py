import streamlit as st
import pandas as pd

# -------------------------------
# DATA
# -------------------------------
try:
    user_log = pd.read_csv("data/user_log.csv")
except:
    user_log = pd.DataFrame(columns=["action", "points", "co2"])

df = pd.read_csv("data/actions.csv")

total_score = user_log["points"].sum()
total_co2 = user_log["co2"].sum()

# -------------------------------
# PAGE CONFIG
# -------------------------------
st.set_page_config(layout="wide")

# -------------------------------
# 🎨 UI DESIGN (FIXED)
# -------------------------------
st.markdown("""
<style>

/* BACKGROUND */
.stApp {
    background-image: url("https://images.unsplash.com/photo-1502082553048-f009c37129b9");
    background-size: cover;
    background-position: center;
    background-attachment: fixed;
}

/* SIDEBAR (NEW COLOR) */
section[data-testid="stSidebar"] {
    background: #2f3e34;  /* muted green-grey */
    padding-top: 30px;
}

/* HERO */
.hero {
    font-size: 42px;
    font-weight: bold;
    color: white;
    text-align: center;
    margin-bottom: 30px;
    text-shadow: 0 4px 20px rgba(0,0,0,0.6);
}

/* CARD (LESS WHITE) */
.card {
    background: #ffffff;   /* solid */
    border-radius: 20px;
    padding: 30px;
    box-shadow: 0 8px 20px rgba(0,0,0,0.15);
}

.label {
    font-size: 18px;
    color: #1f3d2b;
}

.big {
    font-size: 48px;
    font-weight: bold;
    color: #1b4332;
}

.info-box {
    background: #d1fae5;   /* solid light green */
    padding: 15px;
    border-radius: 15px;
    text-align: center;
    margin-top: 20px;
    color: #064e3b;
    font-weight: 500;
    box-shadow: 0 4px 12px rgba(0,0,0,0.1);
}

/* CHART BOX */
.chart-box {
    background: rgba(255,255,255,0.35);
    padding: 20px;
    border-radius: 15px;
    margin-top: 20px;
}

</style>
""", unsafe_allow_html=True)

# -------------------------------
# SIDEBAR (NO EMOJIS)
# -------------------------------
st.sidebar.markdown("""
<h2 style='color:#d1fae5;'>GreenScore</h2>
<p style='color:#a7f3d0;'>Sustainable Living Tracker</p>
""", unsafe_allow_html=True)

if "menu" not in st.session_state:
    st.session_state.menu = "Dashboard"

def nav_item(label):
    if st.session_state.menu == label:
        st.sidebar.markdown(
            f"<div style='background:#4b5563; padding:10px; border-radius:8px; margin:5px 10px; color:white;'>{label}</div>",
            unsafe_allow_html=True
        )
    else:
        if st.sidebar.button(label):
            st.session_state.menu = label

nav_item("Dashboard")
nav_item("Log Action")
nav_item("My Impact")
nav_item("Leaderboard")

menu = st.session_state.menu

# -------------------------------
# SIDEBAR CONTENT (NO EMOJIS)
# -------------------------------
st.sidebar.markdown("---")

st.sidebar.markdown("""
<div style="
    margin-top: 15px;
    padding: 18px;
    border-radius: 16px;
    background: linear-gradient(135deg, #4ade80, #bbf7d0);
    color: #064e3b;
    box-shadow: 0 6px 20px rgba(0,0,0,0.25);
    font-size: 13px;
    line-height: 1.5;
">

<h4>Pollution Control</h4>

<p>Use public transport to cut emissions</p>
<p>Carpooling reduces traffic pollution</p>
<p>Avoid burning waste</p>
<p>Plant trees to absorb CO₂</p>

<hr style="border:0.5px solid rgba(0,0,0,0.2); margin:10px 0;">

<b>Daily Tip</b>
<p>Switch to metro or bus twice a week to reduce your carbon footprint.</p>

</div>
""", unsafe_allow_html=True)

# -------------------------------
# HERO (NO EMOJI)
# -------------------------------
st.markdown('<div class="hero">Make every action count</div>', unsafe_allow_html=True)

# -------------------------------
# DASHBOARD
# -------------------------------
if menu == "Dashboard":

    col1, col2 = st.columns(2)

    with col1:
        st.markdown(f"""
        <div class="card">
            <div class="label">Green Score</div>
            <div class="big">{total_score}</div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
        <div class="card">
            <div class="label">CO₂ Saved</div>
            <div class="big">{total_co2:.2f} kg</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("""
    <div class="info-box">
        Keep logging eco-actions to improve your impact!
    </div>
    """, unsafe_allow_html=True)

# -------------------------------
# LOG ACTION
# -------------------------------
elif menu == "Log Action":

    action = st.selectbox("Choose Action", df["action"].tolist())

    if st.button("Submit Action"):
        selected = df[df["action"] == action]

        points = int(selected["points"].values[0])
        co2 = float(selected["co2"].values[0])

        new_entry = pd.DataFrame({
            "action": [action],
            "points": [points],
            "co2": [co2]
        })

        user_log = pd.concat([user_log, new_entry], ignore_index=True)
        user_log.to_csv("data/user_log.csv", index=False)

        st.success(f"{action} recorded!")
        st.info(f"You earned {points} points and saved {co2} kg CO₂")

# -------------------------------
# MY IMPACT (FIXED CHARTS)
# -------------------------------
elif menu == "My Impact":

    if user_log.empty:
        st.warning("No data yet.")
    else:
        user_log["cumulative_score"] = user_log["points"].cumsum()
        user_log["cumulative_co2"] = user_log["co2"].cumsum()

        col1, col2 = st.columns(2)

        with col1:
            st.markdown('<div class="chart-box">', unsafe_allow_html=True)
            st.line_chart(user_log["cumulative_score"])
            st.markdown('</div>', unsafe_allow_html=True)

        with col2:
            st.markdown('<div class="chart-box">', unsafe_allow_html=True)
            st.line_chart(user_log["cumulative_co2"])
            st.markdown('</div>', unsafe_allow_html=True)

        st.markdown('<div class="chart-box">', unsafe_allow_html=True)
        st.bar_chart(user_log["action"].value_counts())
        st.markdown('</div>', unsafe_allow_html=True)

# -------------------------------
# LEADERBOARD
# -------------------------------
# ================================
# LEADERBOARD PAGE
# ================================
elif menu == "Leaderboard":

    import pandas as pd

    st.markdown("## Leaderboard")

    leaderboard = pd.DataFrame({
        "Name": ["Anushka", "Rahul", "Priya", "Amit"],
        "Score": [120, 110, 95, 80],
        "CO2": [9.5, 8.7, 7.2, 6.5]
    })

    leaderboard = leaderboard.sort_values(by="Score", ascending=False).reset_index(drop=True)
    max_score = leaderboard["Score"].max()

    for i, row in leaderboard.iterrows():

        if i == 0:
            rank = "🥇"
            bg = "#bbf7d0"
        elif i == 1:
            rank = "🥈"
            bg = "#d1fae5"
        elif i == 2:
            rank = "🥉"
            bg = "#ecfdf5"
        else:
            rank = f"{i+1}."
            bg = "#f0fdf4"

        progress = (row["Score"] / max_score) * 100

        st.markdown(f"""
<div style="
background:{bg};
padding:22px 26px;
border-radius:20px;
margin-bottom:16px;
box-shadow: 0 6px 18px rgba(0,0,0,0.10);
">

<div style="display:flex; justify-content:space-between; align-items:center;">

<div style="font-weight:600; font-size:18px; color:#064e3b;">
{rank} {row["Name"]}
</div>

<div style="text-align:right; color:#064e3b;">
<div style="font-weight:bold; font-size:16px;">
{row["Score"]} pts
</div>
<div style="font-size:12px;">
{row["CO2"]} kg CO₂
</div>
</div>

</div>

<div style="
height:8px;
background:#d1fae5;
border-radius:6px;
margin-top:12px;
">
<div style="
width:{progress}%;
height:100%;
background:#065f46;
border-radius:6px;
"></div>
</div>

</div>
""", unsafe_allow_html=True)
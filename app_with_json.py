# app_with_json.py
import json, streamlit as st

with open("gto_ranges.json") as f:
    GTO_RANGES = json.load(f)

st.title("Poker GTO Helper - JSON Mode")
pos = st.selectbox("Position", list(GTO_RANGES.keys()))
hand = st.selectbox("Hand", list(GTO_RANGES[pos].keys()))
action_mix = GTO_RANGES[pos][hand]

st.write("GTO Action Mix:")
st.json(action_mix)
best = max(action_mix, key=action_mix.get)
st.success(f"Recommended Action: {best} ({action_mix[best]*100:.1f}%)")

# app_with_embedded_gto.py
import streamlit as st

# Simplified embedded GTO ranges
GTO_RANGES = {
    "BTN": {"ATs": {"open": 1.0}, "88": {"open": 0.8, "fold": 0.2}},
    "UTG": {"ATs": {"open": 0.4, "fold": 0.6}, "88": {"open": 0.5, "fold": 0.5}}
}

st.title("Poker GTO Helper - Embedded Mode")
pos = st.selectbox("Position", list(GTO_RANGES.keys()))
hand = st.selectbox("Hand", list(GTO_RANGES[pos].keys()))
action_mix = GTO_RANGES[pos][hand]

st.write("GTO Action Mix:")
st.json(action_mix)
best = max(action_mix, key=action_mix.get)
st.success(f"Recommended Action: {best} ({action_mix[best]*100:.1f}%)")

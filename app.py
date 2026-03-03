import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from collections import Counter

# Page Setup
st.set_page_config(page_title="SYSTEM-X WEB", layout="wide")

# কালার লজিক
def get_color(n):
    if n == 0: return "Green"
    reds = {1,3,5,7,9,12,14,16,18,19,21,23,25,27,30,32,34,36}
    return "Red" if n in reds else "Black"

# সেশন স্টেট
if 'history' not in st.session_state: st.session_state.history = []
if 'rb_wl' not in st.session_state: st.session_state.rb_wl = []
if 'oe_wl' not in st.session_state: st.session_state.oe_wl = []

st.title("🎰 SYSTEM-X ULTIMATE")

# ইনপুট এবং বাটন
col1, col2 = st.columns([2, 1])
with col1:
    num = st.number_input("Enter Number:", 0, 36, step=1, key="in")
with col2:
    if st.button("SUBMIT", use_container_width=True):
        st.session_state.history.append(num)
        st.rerun()
    if st.button("RESET ALL", type="primary", use_container_width=True):
        st.session_state.history = []; st.session_state.rb_wl = []; st.session_state.oe_wl = []
        st.rerun()

# রিসেন্ট নম্বর
st.write("### Recent Numbers")
st.write(st.session_state.history[-10:][::-1])

# গ্রাফ
if st.session_state.history:
    counts = Counter([get_color(x) for x in st.session_state.history])
    fig, ax = plt.subplots(figsize=(10, 3))
    ax.bar(counts.keys(), counts.values(), color=['red', 'gray', 'green'])
    st.pyplot(fig)

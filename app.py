import streamlit as st
import datetime

st.title("☕ Chai Junction")

st.header("Menu")

st.markdown("""
- Masala Chai - ₹25
- **Ginger Chai - ₹25**
- Elaichi Chai - ₹25
- **Special Cutting Chai - ₹15**
- Green Tea - ₹30
- Hot Coffee - ₹40
- Lemon Tea - ₹35
""")

st.write("Opening Hours: 7:00 AM - 10:00 PM")

st.write("Last updated:", datetime.datetime.now().strftime('%H:%M:%S'))

st.caption("Fresh Chai, Fresh Mood! Visit Chai Junction.")
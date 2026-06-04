import streamlit as st
from datetime import datetime

# 🎨 App Styling
st.set_page_config(page_title="Age Viewer", page_icon="🎂", layout="centered")

# 🏷️ Title
st.title("🎂 Age Viewer")
st.write("Enter your birth year to see your age and category.")

# 📅 Input
year = st.number_input("Enter Birthday Year:", min_value=1900, max_value=datetime.now().year, step=1)

# 🧮 Age Calculation
age = datetime.now().year - year

# 📊 Output
if year > 0:
    st.markdown(f"### 👉 You Are **{age} Years Old**")

    if age <= 12:
        st.success("🧸 You Are Child")
    elif age <= 22:
        st.info("🧑 You Are Boy")
    elif age <= 50:
        st.warning("🧑‍💼 You Are Adult")
    elif age <= 65:
        st.error("👴 You Are Old")
    else:
        st.markdown("⚰️ **Your are Unable to live......**")

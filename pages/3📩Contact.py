import streamlit as st
from utils import inject_netflix_css,set_bg_image
set_bg_image("bg.jpg")

st.set_page_config(page_title="Contact - NetflixLens", page_icon="📩", layout="wide")
inject_netflix_css()

st.markdown("## 📩 Contact Us")
st.write("Have feedback or questions about this project? Send a message below.")

if "show_form" not in st.session_state:
    st.session_state.show_form = False
if "name_error" not in st.session_state:
    st.session_state.name_error = False
if "email_error" not in st.session_state:
    st.session_state.email_error = False

if st.button("Contact us"):
    st.session_state.show_form = True

if st.session_state.show_form:
    with st.form("contact_form"):
        st.subheader("Contact Us")

        name = st.text_input("Your Name", placeholder="e.g.MAansikander Singh ")
        if st.session_state.name_error:
            st.markdown(":red[⚠️ Name is required]")

        email = st.text_input("Email", placeholder="e.g.sik4nder@gmail.com")
        if st.session_state.email_error:
            st.markdown(":red[⚠️ Email is required]")

        message = st.text_area("Message", placeholder="Type your message here...")

        submitted = st.form_submit_button("Send")

        if submitted:
            st.session_state.name_error = not name
            st.session_state.email_error = not email

            if not name or not email:
                st.rerun()
            else:
                st.success("Message sent successfully! ✅")
                st.session_state.show_form = False

st.divider()
st.subheader("ℹ️ About this Project")
st.write(
    "**NetflixLens** is a data analysis project built with Streamlit, Pandas, and Plotly, "
    "using the public Netflix Movies & TV Shows dataset."
)
import streamlit as st
import pandas as pd
import os
from datetime import datetime
from utils import inject_netflix_css, set_bg_image

st.set_page_config(page_title="Contact - NetflixLens", page_icon="📩", layout="wide")
inject_netflix_css()
set_bg_image("bg.jpg")
# ── Function to save message ──
def save_message(name, email, message):
    # Create a dict of the new message
    new_msg = {
        "Name": name,
        "Email": email,
        "Message": message,
        "Date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    # Check if messages.csv already exists
    if os.path.exists("messages.csv"):
        # File exists — load it and append new row
        df = pd.read_csv("messages.csv")
        new_row = pd.DataFrame([new_msg])
        df = pd.concat([df, new_row], ignore_index=True)
    else:
        # File doesn't exist — create it fresh
        df = pd.DataFrame([new_msg])

    # Save back to CSV
    df.to_csv("messages.csv", index=False)


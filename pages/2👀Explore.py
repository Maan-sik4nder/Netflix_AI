import random
import streamlit as st
from utils import load_data, inject_netflix_css,set_bg_image
set_bg_image("bg.jpg")

st.set_page_config(page_title="Explore - NetflixLens", page_icon="🔍", layout="wide")
inject_netflix_css()

df = load_data()

st.markdown("## 🔍 Explore Titles")
st.write("Search for a title, or hit **Surprise Me** for a random pick.")

col_search, col_button = st.columns([4, 1])
with col_search:
    query = st.text_input("Search by title", placeholder="e.g. Stranger Things")
with col_button:
    st.write("")
    st.write("")
    surprise = st.button("🎲 Surprise Me")

if surprise:
    row = df.sample(1).iloc[0]
    results = df[df["title"] == row["title"]]
else:
    results = df[df["title"].str.contains(query, case=False, na=False)] if query else df.head(12)

st.caption(f"Showing {len(results):,} result(s)")

# ---------- Card-style layout ----------
cols_per_row = 3
rows = [results.iloc[i:i + cols_per_row] for i in range(0, len(results), cols_per_row)]

for row_chunk in rows:
    cols = st.columns(cols_per_row)
    for col, (_, item) in zip(cols, row_chunk.iterrows()):
        with col:
            st.markdown(
                f"""
                <div style="background-color:#1f1f1f; border-radius:10px; padding:16px; margin-bottom:12px; border:1px solid #333;">
                    <h4 style="color:#E50914; margin-bottom:4px;">{item['title']}</h4>
                    <p style="color:#aaa; margin:0;">🎬 {item['type']} | 📅 {item['release_year']} | 🔒 {item['rating']}</p>
                    <p style="color:#ccc; margin:6px 0 0 0;">{item['description'][:120]}...</p>
                </div>
                """,
                unsafe_allow_html=True,
            )

import streamlit as st
import sqlite3
# Database Connection
conn = sqlite3.connect("users.db", check_same_thread=False)
cursor = conn.cursor()
# Create User Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS users(
    username TEXT PRIMARY KEY,
    password TEXT
)
""")
conn.commit()
# Page Title
st.title("User Registration System")
# Sidebar Menu
menu = ["REGISTER", "LOGIN"]
choice = st.sidebar.selectbox("Menu", menu)
# ---------------- REGISTER ----------------
if choice == "REGISTER":
    st.subheader("Register New User")
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")
    if st.button("Register"):
        cursor.execute(
            "SELECT * FROM users WHERE username = ?",
            (username,)
            )
        user = cursor.fetchone()
        if user:
            st.error("❌ Username already exists. Please choose another.")
        else:
            cursor.execute(
                "INSERT INTO users(username, password) VALUES (?, ?)",
                (username, password)
                )
            conn.commit()
            st.success("✅ Registration successful!")
# ---------------- LOGIN ----------------
if choice == "LOGIN":
    st.subheader("Login")
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")
    if st.button("LOGIN"):
        cursor.execute(
            "SELECT * FROM users WHERE username = ? AND password = ?",
            (username, password)
        )
        result = cursor.fetchone()
        if result:
            st.success("Valid user ")
            st.snow()
        else:
            st.error("Invalid user ")

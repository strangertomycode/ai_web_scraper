import streamlit as st


st.title("AI Web Scraper")
url = st.text_input("Enter your website url: ")

if st.button("Scrape Website"):
    st.write("Scraping the website")

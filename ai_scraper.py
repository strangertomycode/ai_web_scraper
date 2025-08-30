import streamlit as st
from scrape import scrape_website

st.title("AI Web Scraper")
url = st.text_input("Enter your website url: ")

if st.button("Scrape Website"):
    st.write("Scraping the website")
    result = scrape_website(url)
    print(result)

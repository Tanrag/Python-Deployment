import random
import streamlit as st

st.set_page_config(page_title="The Awesome Number Generator")

st.title("The Awesome Number Generator")

if st.button("Generate Number"):
    st.header(random.randint(1, 10))

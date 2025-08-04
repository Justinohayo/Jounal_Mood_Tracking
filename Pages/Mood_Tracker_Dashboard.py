import streamlit as st
import pandas as pd
import numpy as np
import matplotlib as plt
import os

print(st.session_state.page)

if 'user_df' not in st.session_state:

    st.error("You must be logged in first!")

elif 'User' in st.session_state.page:
    df = st.session_state.user_df
    st.title(f"This is your Mood Tracker Dashboard {df['username'].values[0]}!")
    st.subheader("Testing")

if st.session_state.page == 'User' and 'user_df' in st.session_state:
     if st.sidebar.button('Logout'):
         st.session_state.clear()
         st.session_state.page = 'General_Home'
         st.rerun()

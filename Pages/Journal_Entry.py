import streamlit as st
import pandas as pd
import numpy as np
import matplotlib as plt
import os

print(st.session_state.page)

#Back-end logic
def journal_entry_form():
    with st.form("my_form"):
        dateinput = st.date_input("Today or the journaling date is ", value ="today", format="MM/DD/YYYY")
        txt = st.text_area("Your Journal Entry")
        submitted = st.form_submit_button("Submit Entry")

    if submitted:
        st.write("Date:", dateinput)
        st.write("Journal", txt)

#def journal_list():


#front end logic
if 'user_df' not in st.session_state and st.session_state.page != 'User':
    st.error("You must be logged in first!")

elif 'User' in st.session_state.page:
    df = st.session_state.user_df
    st.title(f"Welcome to {df['username'].values[0]}'s journal! ")
    st.subheader(f"So what is on your mind?")
    journal_entry_form()

if st.session_state.page == 'User' and 'user_df' in st.session_state:
     if st.sidebar.button('Logout'):
         st.session_state.clear()
         st.session_state.page = 'General_Home'
         st.rerun()



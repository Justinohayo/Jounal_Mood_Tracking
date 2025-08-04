import streamlit as st
import pandas as pd
import numpy as np
import matplotlib as plt
import os

#Innitialize connection to the database
conn = st.connection('mysql', type='sql')

df = conn.query("SELECT * FROM users", ttl=600)

#Back-End Section
# set default page for session state
if 'page' not in st.session_state: 
    st.session_state.page = 'General_Home'
print(st.session_state.page)

def loginpage():
    st.title("Login")
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")
    if st.button("Login"):
        df = check_login(username, password)
        st.session_state.user_df = df
        st.session_state.login = True
        if not df.empty:
            st.session_state.page ='User'
            st.rerun()
        else:
            st.error("Wrong password or username")

def check_login(username,password):
        query = f"SELECT * FROM users WHERE username = '{username}' AND passwords = '{password}'"
        params = {'username': username, 'passwords': password}
        df = conn.query(query, params=params, ttl=600)
        return df

def signuppage():
    st.title("Sign Up")
    username = st.text_input("Username")
    password = st.text_input("Password")
    password_check = st.text_input("Re-type your password!")

    if password == password_check:
        query = f"INSERT"

#Front-End Section
if st.session_state.page == 'General_Home':

    col1, col2 = st.columns(2)
    with col1:
        if st.button("Login"):
            st.session_state.page = 'Login'
            st.rerun()

    with col2:
        if st.button("Sign Up"):
            st.session_state.page = 'Sign Up'
            st.rerun()

    st.title("WELCOME!")
    st.subheader("Did your day feel like this? :sunglasses:", divider=True)
    st.image(os.path.join(os.getcwd(),"Images","Satisfied_dog.jpg"))
    st.subheader("Let's hear about it!")

elif st.session_state.page =='Login':
    loginpage()

#elif st.session_state.page =='Sign Up':

elif st.session_state.page == 'User':
    print(st.session_state.user_df)
    df = st.session_state.user_df
    st.title(f"Welcome {df['username'].values[0]}!")
    st.subheader("What's on your mind today? :smileface:")
    st.subheader("Why don't we start with a Jounal Entry?")

if st.session_state.page == 'User' and 'user_df' in st.session_state:
     if st.sidebar.button('Logout'):
         st.session_state.clear()
         st.session_state.page = 'General_Home'
         st.rerun()
     


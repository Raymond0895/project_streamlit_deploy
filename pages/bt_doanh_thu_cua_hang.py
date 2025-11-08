import streamlit as st
#markdown
st.markdown("""
    <style>
        [data-testid="stSidebarNav"] {
            display: none;
        }
    </style>
""", unsafe_allow_html=True)
#Sidebar
st.sidebar.page_link("pages/bt_menu.py",label="Bài tập menu")
#Wrap content
#
import streamlit as st

st.set_page_config(layout="wide",
                   page_title="Ứng dụng thống kê dữ liệu",
                   menu_items= {
                       "About": "https://cybersoft.edu.vn"
                   }
                   
                   )
st.sidebar.header("Dashboard")

with st.container():
    st.header("Home page")
    st.write("Content home page")
    

st.page_link("pages/sttab.py",label="Demo tab")

    



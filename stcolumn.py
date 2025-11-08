import streamlit as st

st.set_page_config(layout="wide") # chỉnh cho layout full page 

col1,col2,col3,col4,col5,col6 = st.columns(6) # => (col1,col2,col3,col4,col5,col6) 

with col1:
    st.header("Đây là nội dung cột 1")
    st.subheader("Chi tiết số liệu đơn hàng")
    st.metric(" Số liệu đơn hàng", "1200 đơn", "+5%")
with col2:
    st.header("Đây là nội dung cột 2")
    st.subheader("Số lượng người truy cập")
    st.metric("Lượt truy cập","1 200 000 lượt", "-5%")
with col3:
    st.header("Đây là nội dung cột 3")
    st.subheader("Khách hàng mới")
    st.metric("Lượt truy cập","300 ", "-50%")

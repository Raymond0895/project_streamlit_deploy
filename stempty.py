import streamlit as st
import time

placeholder = st.empty()

for num in range (1000):
    placeholder.write(num)
    time.sleep(1) #nghỉ 1s, sau 1s dữ liệu load lại 1 lần
    

import streamlit as st

st.title("Ví dụ expander")

with st.expander("Đây là nội dung chi tiết sản phẩm 1", True):
    st.header("Sản phẩm A")
    st.write("Sản phẩm phân khúc cao cấp")
    st.image("https://picsum.photos/200/200","Ảnh minh hoạ",200)
    
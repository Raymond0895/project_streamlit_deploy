import streamlit as st
#component = control streamlit( component là thành phần giao diện)

st.title("Demo container")

with st.container():
    st.write("Nội dung container")
    btn = st.button("Nội dung chi tiết")
    st.markdown("<hr />",True)       # đường kẻ ngang

    with st.container():
        st.header("Container 2")
        





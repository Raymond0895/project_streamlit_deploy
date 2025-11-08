import streamlit as st


tab_gioi_thieu,tab_bieu_do,tab_du_lieu = st.tabs(["Giới thiệu","Biểu đồ","Dữ liệu"])

with tab_gioi_thieu:
    st.write("Giới thiệu về sản phẩm xyz")
    st.image("https://picsum.photos/id/1/200/200","Ảnh minh hoạ")

with tab_bieu_do:
    lst_doanh_thu = [100_000_000,200_000_000,300_000,000,400_000_000]
    st.write("Doanh thu theo quý")
    st.area_chart(lst_doanh_thu)

with tab_du_lieu:
    st.write("Dữ liệu doanh thu")
    st.table(lst_doanh_thu)
    edit_data=st.data_editor(lst_doanh_thu,num_rows=True) #chỉnh sửa trực tiếp trên bảng 
    print(edit_data) #lưu dữ liệu sau thay đổi
    

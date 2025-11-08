import streamlit as st
st.set_page_config(layout="wide")

#Sidebar
st.sidebar.page_link("pages/bt_menu.py",label="Bài tập Doanh thu cửa hàng")
#Header
st.title(" BẢNG ĐIỀU KHIỂN DOANH THU CỬA HÀNG")
st.caption(" Theo dõi doanh thu cửa hàng, Đơn hàng, Khách hàng và sản phẩm bán chạy")
#Columns
col1,col2,col3,col4 = st.columns(4)
with col1:
   st.metric(label="Tổng doanh thu tháng này ",value="400000000 VNĐ",delta="+ 5%") 
btn = st.button(label="Xem chi tiết") 
with col2:
   st.metric(label="Số đơn hàng ",value=" 250 Đơn hàng",delta="+ 13%") 
btn = st.button(label="Xem chi tiết") 
with col3:
   st.metric(label="Số khách hàng mới ",value=" 45 Khách hàng",delta="+ 30%") 
btn = st.button(label="Xem chi tiết") 
with col4:
   st.metric(label="Tổng số sản phẩm bán ra ",value=" 305 sản phẩm",delta="- 18%")
btn = st.button(label="Xem chi tiết") 
# TAB
tab_doanh_thu_theo_ngay, tab_doanh_thu_6_thang = st.tabs(" Doanh thu theo ngày nửa đầu một tháng", "Doanh thu 6 tháng gần nhất")
with tab_doanh_thu_theo_ngay:
    lst_doanh_thu_theo_ngay = [200_000_000,300_000_000,200_000_000,420_000_000,512_000_000,646_000_000,125_000_000,842_000_000,490_000_000,514_000_000,900_000_000,93_000_000,324_000_000,312_000_000,786_000_000]
    st.write("Doanh thu theo ngày nửa đầu một tháng")
    st.area_chart =lst_doanh_thu_theo_ngay
with tab_doanh_thu_6_thang:
   lst_doanh_thu_6_thang =[3_400_000_000, 5_900_000_000,12_650_000_000,1_780_000_000,6_570_000_000,8_900_000_000]
   st.write("Doanh thu 6 tháng gần nhất")
   st.bar_chart= lst_doanh_thu_6_thang
tab



 
   
   


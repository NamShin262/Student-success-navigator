import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Cấu hình trang
st.set_page_config(page_title="Student Success Navigator", layout="wide")

# TIÊU ĐỀ APP
st.title("🎓 Student Success Navigator - AI Powered")
st.markdown("---")

# SIDEBAR - CHỌN CHẾ ĐỘ
mode = st.sidebar.selectbox("Chọn phân hệ:", ["Dành cho Sinh viên", "Dành cho Giảng viên"])

if mode == "Dành cho Sinh viên":
    st.header("🌟 Thanh năng lượng học tập của bạn")
    
    col1, col2 = st.columns(2)
    with col1:
        # THAY ĐỔI TẠI ĐÂY: Dùng number_input thay cho slider
        st.subheader("Nhập điểm của bạn")
        bt = st.number_input("Điểm bài tập (tuần 1-5):", min_value=0.0, max_value=100.0, value=45.0, step=1.0)
        gk = st.number_input("Điểm giữa kỳ (hệ 10):", min_value=0.0, max_value=10.0, value=5.0, step=0.1)
        
        # Mô phỏng dự báo từ mô hình (Giữ nguyên logic trọng số)
        prob = (bt * 0.2654 + gk * 4.3) / 10 
        st.metric(label="Xác suất qua môn dự báo", value=f"{min(prob*10, 100):.2f}%")
        
    with col2:
        st.subheader("📚 Tài liệu AI gợi ý cho bạn")
        if bt < 40:
            st.warning("Điểm bài tập của bạn đang ở mức 'Cờ đỏ'!")
            st.write("- [Video] Ôn tập căn bản Chương 1")
            st.write("- [PDF] Bài tập rèn luyện thêm")
        else:
            st.success("Phong độ rất tốt! Hãy duy trì nhé.")

elif mode == "Dành cho Giảng viên":
    st.header("📊 Quản lý rủi ro lớp học")
    
    # 1. Tính năng tải file thực tế
    uploaded_file = st.file_uploader("📂 Tải lên danh sách sinh viên (CSV)", type="csv")
    
    if uploaded_file is not None:
        df = pd.read_csv(uploaded_file)
        st.success("Đã tải dữ liệu thành công!")
        
        # Thống kê nhanh từ dữ liệu thật
        col_a, col_b, col_c = st.columns(3)
        col_a.metric("Tổng số SV", len(df))
        try:
            avg_score = round(df.iloc[:, -1].mean(), 2)
            col_b.metric("Điểm TB lớp", avg_score)
            risk_count = len(df[df.iloc[:, -1] < 5])
            col_c.metric("Số SV rủi ro", f"{risk_count} em")
        except:
            col_b.metric("Điểm TB lớp", "N/A")
            col_c.metric("Số SV rủi ro", "N/A")
        
        st.subheader("📋 Danh sách phân tích chi tiết")
        st.dataframe(df)
        
    else:
        # 2. Dữ liệu mô phỏng để demo
        st.info("💡 Mẹo: Bạn có thể tải file CSV lên để xem phân tích thực tế.")
        
        data = pd.DataFrame({
            'ID': range(1001, 1011),
            'Diem_BT': [35, 80, 45, 30, 90, 55, 38, 75, 42, 85],
            'Diem_GK': [3.5, 8.0, 5.0, 2.5, 9.5, 6.0, 4.0, 7.5, 4.5, 8.5],
            'Cluster': [3, 1, 2, 3, 1, 2, 3, 1, 2, 1]
        })
        
        data['Dự báo'] = data['Diem_BT'].apply(lambda x: "🚩 Nguy cơ" if x < 40 else "✅ An toàn")
        
        st.subheader("Hệ thống cảnh báo sớm (EWS) - Dữ liệu mẫu")
        st.table(data)

        # 3. Biểu đồ phân cụm
        try:
            st.subheader("Phân cụm sinh viên (K-Means Visualization)")
            fig, ax = plt.subplots()
            colors = {1: 'green', 2: 'orange', 3: 'red'}
            ax.scatter(data['Diem_BT'], data['Diem_GK'], c=data['Cluster'].map(colors))
            ax.set_xlabel("Điểm Bài tập (%)")
            ax.set_ylabel("Điểm Giữa kỳ (hệ 10)")
            st.pyplot(fig)
        except:
            st.error("Lỗi hiển thị biểu đồ.")
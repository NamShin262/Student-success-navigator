import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Cấu hình trang
st.set_page_config(page_title="Student Success Navigator", layout="wide")

st.title("Student Success Navigator")
st.markdown("---")

# Thanh điều hướng
mode = st.sidebar.selectbox("Phan he:", ["Sinh vien", "Giang vien"])

# ==========================================
# PHÂN HỆ SINH VIÊN (Giữ nguyên)
# ==========================================
if mode == "Sinh vien":
    st.header("Du bao ket qua hoc tap")
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Nhap du lieu")
        bt_input = st.text_input("Diem bai tap (0-100):", value="45.0")
        gk_input = st.text_input("Diem giua ky (0-10):", value="5.0")
        try:
            bt, gk = float(bt_input), float(gk_input)
            prob = (bt * 0.2654 + gk * 4.3) / 10 
            st.metric(label="Xac suat qua mon", value=f"{min(prob*10, 100):.2f}%")
        except: st.error("Nhap so thap phan!")
    with col2:
        st.subheader("Tai lieu tham khao")
        if float(bt_input) < 40: st.info("On tap can ban Chuong 1-5.")
        else: st.info("Ket qua on dinh.")

# ==========================================
# PHÂN HỆ GIẢNG VIÊN (CẬP NHẬT)
# ==========================================
elif mode == "Giang vien":
    st.header("Quan ly & Can thiep hoc tap")
    
    uploaded_file = st.file_uploader("Tai len tep du lieu student_performance_data.csv", type="csv")
    
    if uploaded_file is not None:
        df_full = pd.read_csv(uploaded_file)
        df = df_full.head(1000).copy() # Lay 1000 mau
        
        # 1. KHU VỰC TRA CỨU ĐÍCH DANH
        st.subheader("🔍 Tra cuu sinh vien nhanh")
        search_id = st.text_input("Nhap Ma so Sinh vien (student_id) de kiem tra:")
        
        if search_id:
            try:
                sid = int(search_id)
                student_match = df[df['student_id'] == sid]
                if not student_match.empty:
                    st.write(student_match[['student_id', 'gender', 'assignment_score', 'midterm_score', 'overall_score', 'grade']])
                    # Nut bam can thiep ca nhan
                    if st.button(f"Gui email ho tro rieng cho SV {sid}"):
                        st.success(f"Da gui lo trinh on tap ca nhan hoa den SV {sid}!")
                else:
                    st.warning("Khong tim thay sinh vien nay trong danh sach 1000 mau.")
            except: st.error("Vui long nhap so!")

        st.markdown("---")

        # 2. THỐNG KÊ VÀ BIỂU ĐỒ
        col_a, col_b, col_c = st.columns(3)
        col_a.metric("Tong so mau", len(df))
        
        if 'overall_score' in df.columns:
            avg_score = round(df['overall_score'].mean(), 2)
            col_b.metric("Diem TB Lop", avg_score)
            
            risk_df = df[df['overall_score'] < 50]
            col_c.metric("SV rui ro (<50)", len(risk_df))
            
            # Biểu đồ
            st.subheader("Bieu do phan bo hoc luc")
            fig, ax = plt.subplots(figsize=(10, 4))
            colors = {'A': '#2ecc71', 'B': '#3498db', 'C': '#f1c40f', 'D': '#e67e22', 'F': '#e74c3c'}
            for grade, color in colors.items():
                subset = df[df['grade'] == grade]
                ax.scatter(subset['assignment_score'], subset['midterm_score'], label=f'Grade {grade}', c=color, alpha=0.5)
            ax.legend()
            st.pyplot(fig)

            # 3. TRUNG TÂM CAN THIỆP HÀNG LOẠT
            st.markdown("---")
            st.subheader("⚡ He thong can thiep su pham")
            
            col_act1, col_act2 = st.columns(2)
            with col_act1:
                st.write("**Nhom rui ro (Grade D & F):**")
                if st.button("Gui canh bao & Hen gap phu dao"):
                    st.warning(f"He thong dang gui thong bao den {len(df[df['grade'].isin(['D','F'])])} sinh vien...")
                    st.success("Hoan tat!")

            with col_act2:
                st.write("**Nhom xuat sac (Grade A):**")
                if st.button("Gui thu khen thuong & Moi lam Tro giang"):
                    st.balloons()
                    st.success(f"Da gui loi moi den {len(df[df['grade'] == 'A'])} sinh vien!")

            # Bảng dữ liệu
            st.subheader("Danh sach chi tiet (1000 SV)")
            st.dataframe(df[['student_id', 'assignment_score', 'midterm_score', 'overall_score', 'grade']])
            
    else:
        st.info("Vui long upload file CSV.")
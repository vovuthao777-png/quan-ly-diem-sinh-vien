import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Cấu hình trang
st.set_page_config(page_title="Quản lý điểm sinh viên", layout="centered")

# 1. Tiêu đề chính
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

# 2. Tạo DataFrame và tính toán
data = {
    'STT': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    'Ho_ten': [
        'Nguyễn Văn An',
        'Trần Thị Bình',
        'Lê Hoàng Chi',
        'Phạm Minh Dũng',
        'Hoàng Thu Hà',
        'Võ Ngọc Lan',
        'Đặng Quốc Minh',
        'Bùi Hải Nam',
        'Đỗ Hữu Phúc',
        'Ngô Thị Trang'
    ],
    'Chuyen_can': [8.0, 9.0, 7.0, 9.5, 8.0, 6.0, 9.0, 7.5, 8.5, 10.0],
    'Giua_ky':    [7.5, 8.0, 6.5, 9.0, 7.0, 5.5, 8.5, 6.5, 7.5, 9.0],
    'Cuoi_ky':    [8.0, 8.5, 6.5, 9.0, 7.5, 6.0, 8.5, 7.0, 7.0, 9.5]
}

df = pd.DataFrame(data)
df['Tong_ket'] = (
    0.2 * df['Chuyen_can'] +
    0.3 * df['Giua_ky'] +
    0.5 * df['Cuoi_ky']
).round(2)

def xep_loai(diem):
    if diem >= 8.5:
        return 'Giỏi'
    elif diem >= 7.0:
        return 'Khá'
    elif diem >= 5.0:
        return 'Trung bình'
    else:
        return 'Yếu'

df['Xep_loai'] = df['Tong_ket'].apply(xep_loai)

# Hiển thị bảng điểm
st.subheader("1. Bảng điểm 10 sinh viên")
st.dataframe(df, hide_index=True, use_container_width=True)

# 3. Thống kê
st.subheader("2. Thống kê lớp học")
diem_tb_lop = df['Tong_ket'].mean()
sv_cao_nhat = df.loc[df['Tong_ket'].idxmax()]
sv_thap_nhat = df.loc[df['Tong_ket'].idxmin()]
so_sv_dat = (df['Tong_ket'] >= 5.0).sum()

col1, col2 = st.columns(2)
with col1:
    st.metric("Điểm trung bình của lớp", f"{diem_tb_lop:.2f}")
    st.info(f"**Cao nhất:** {sv_cao_nhat['Ho_ten']} ({sv_cao_nhat['Tong_ket']})")
with col2:
    st.metric("Số sinh viên đạt (≥ 5.0)", f"{so_sv_dat} / {len(df)}")
    st.warning(f"**Thấp nhất:** {sv_thap_nhat['Ho_ten']} ({sv_thap_nhat['Tong_ket']})")

# 4. Tra cứu từng sinh viên bằng Selectbox
st.subheader("3. Tra cứu điểm theo sinh viên")
chon_sv = st.selectbox("Chọn một sinh viên:", df['Ho_ten'].tolist())
thong_tin_sv = df[df['Ho_ten'] == chon_sv].iloc[0]

c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Chuyên cần", f"{thong_tin_sv['Chuyen_can']:.1f}")
c2.metric("Giữa kỳ", f"{thong_tin_sv['Giua_ky']:.1f}")
c3.metric("Cuối kỳ", f"{thong_tin_sv['Cuoi_ky']:.1f}")
c4.metric("Tổng kết", f"{thong_tin_sv['Tong_ket']:.2f}")
c5.metric("Xếp loại", thong_tin_sv['Xep_loai'])

# 5. Biểu đồ cột
st.subheader("4. Biểu đồ điểm tổng kết")
fig, ax = plt.subplots(figsize=(9, 5))
bars = ax.barh(df['Ho_ten'], df['Tong_ket'], color='#4a90e2', height=0.6)
ax.invert_yaxis()
ax.set_title('BIỂU ĐỒ ĐIỂM TỔNG KẾT CỦA 10 SINH VIÊN', fontsize=13, fontweight='bold')
ax.set_xlabel('Điểm tổng kết')
ax.set_ylabel('Họ và tên')
ax.set_xlim(0, 10.5)
ax.grid(axis='x', linestyle='--', alpha=0.5)

for bar in bars:
    width = bar.get_width()
    ax.text(width + 0.15, bar.get_y() + bar.get_height()/2, f'{width:.2f}',
            va='center', ha='left', fontsize=9)

st.pyplot(fig)

# 6. Chân trang (tên và MSSV chữ nhỏ)
st.markdown("---")
st.markdown(
    "<p style='font-size: 12px; color: gray; text-align: center;'>"
    "Người tạo ứng dụng: Võ Thị Xuân Thảo - MSSV: [Điền MSSV của bạn]"
    "</p>",
    unsafe_allow_html=True
)

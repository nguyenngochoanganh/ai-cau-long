import streamlit as st

# 1. Tiêu đề giao diện ứng dụng
st.title("🏸 Ứng dụng Tư Vấn Vợt Cầu Lông")
st.write("Chào mừng bạn! Hãy chọn các tùy chọn bên dưới để tìm cây vợt phù hợp.")

# 2. Kho dữ liệu danh sách các cây vợt cầu lông
kho_vot = [
    # Phân khúc học sinh, giá rẻ
    {"ten": "Kumpoo Power Control K520 Pro", "hang": "Kumpoo", "gia": 450000, "loi_choi": "Tấn công công thủ toàn diện", "dac_diem": "Vợt nhẹ, rất bền, dễ tập đánh"},
    {"ten": "VS Challenger chính hãng", "hang": "Venson VS", "gia": 500000, "loi_choi": "Phản tạt phòng thủ", "dac_diem": "Vợt nhẹ đầu, trợ lực tốt cho cổ tay"},
    {"ten": "Kamito Veloz", "hang": "Kamito", "gia": 650000, "loi_choi": "Tấn công công thủ toàn diện", "dac_diem": "Cân bằng, linh hoạt cả công lẫn thủ"},

    # Phân khúc tầm trung
    {"ten": "Lining Tectonic 1", "hang": "Lining", "gia": 950000, "loi_choi": "Tấn công mãnh liệt", "dac_diem": "Nặng đầu, đập cầu rất đầm và cắm"},
    {"ten": "Yonex Nanoflare 1000 Play", "hang": "Yonex", "gia": 1100000, "loi_choi": "Phản tạt phòng thủ", "dac_diem": "Vợt siêu nhẹ đầu, thủ cầu thoát tay"},
    {"ten": "Yonex Arcsaber 11 Play", "hang": "Yonex", "gia": 1150000, "loi_choi": "Tấn công công thủ toàn diện", "dac_diem": "Dòng vợt kiểm soát cầu cực kỳ toàn diện"},

    # Phân khúc cao cấp
    {"ten": "Yonex Astrox 100 Game", "hang": "Yonex", "gia": 2100000, "loi_choi": "Tấn công mãnh liệt", "dac_diem": "Thân cứng, nặng đầu, dành cho người tay khỏe"}
]

# 3. Phần hiển thị các ô lựa chọn trên màn hình
loi_choi_chon = st.selectbox(
    "Bạn muốn tìm vợt theo lối chơi nào?",
    ["Tấn công mãnh liệt", "Phản tạt phòng thủ", "Tấn công công thủ toàn diện"]
)

ngan_sach_max = st.slider(
    "Số tiền bạn muốn chi trả (VND):", 
    min_value=300000, 
    max_value=3000000, 
    value=1200000, 
    step=50000
)

# 4. Đoạn code kiểm tra dữ liệu và in ra kết quả
if st.button("🔍 Bắt đầu tìm kiếm"):
    st.subheader("🎯 Gợi ý dành cho bạn:")
    tim_thay = False
    
    for vot in kho_vot:
        # Kiểm tra nếu lối chơi khớp VÀ giá tiền nhỏ hơn hoặc bằng ngân sách của bạn
        if vot["loi_choi"] == loi_choi_chon and vot["gia"] <= ngan_sach_max:
            st.success(f"🏸 Cây vợt gợi ý: **{vot['ten']}**")
            st.write(f"- Hãng sản xuất: {vot['hang']}")
            st.write(f"- Giá bán: {vot['gia']:,} VND")
            st.write(f"- Chi tiết: {vot['dac_diem']}")
            st.markdown("---")
            tim_thay = True
            
    if not tim_thay:
        st.warning("Không tìm thấy cây vợt nào khớp hoàn toàn với số tiền hiện tại. Bạn thử kéo thanh chọn tiền cao lên một chút nhé!")

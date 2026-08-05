import streamlit as st

# 1. Tiêu đề giao diện ứng dụng
st.title("🏸 Ứng dụng Tư Vấn Vợt Cầu Lông")
st.write("Chào mừng bạn! Hãy chọn các tùy chọn bên dưới để tìm cây vợt phù hợp.")

# 2. Kho dữ liệu danh sách các cây vợt cầu lông (Đã được bổ sung thêm nhiều vợt hot)
kho_vot = [
    # --- PHÂN KHÚC HỌC SINH, GIÁ RẺ (Dưới 1 triệu) ---
    {
        "ten": "Kumpoo Power Control K520 Pro", 
        "hang": "Kumpoo", 
        "gia": 450000, 
        "loi_choi": "Tấn công công thủ toàn diện", 
        "dac_diem": "Vợt nhẹ, rất bền, dễ tập đánh, cực kỳ hợp cho người mới."
    },
    {
        "ten": "Kumpoo Power Control K520 Đậm", 
        "hang": "Kumpoo", 
        "gia": 480000, 
        "loi_choi": "Tấn công công thủ toàn diện", 
        "dac_diem": "Phiên bản màu mới nâng cấp, khung bền bỉ, hỗ trợ trợ lực nhẹ."
    },
    {
        "ten": "VS Challenger chính hãng", 
        "hang": "Venson VS", 
        "gia": 500000, 
        "loi_choi": "Phản tạt phòng thủ", 
        "dac_diem": "Vợt nhẹ đầu, thân dẻo, trợ lực tốt cho cổ tay chưa khỏe."
    },
    {
        "ten": "Kamito Veloz", 
        "hang": "Kamito", 
        "gia": 650000, 
        "loi_choi": "Tấn công công thủ toàn diện", 
        "dac_diem": "Thiết kế linh hoạt, cân bằng giữa tốc độ điều cầu và lực đập."
    },
    {
        "ten": "Felet Aero Carbon", 
        "hang": "Felet", 
        "gia": 620000, 
        "loi_choi": "Tấn công công thủ toàn diện", 
        "dac_diem": "Thiết kế vành vợt khí động học giúp vung vợt nhanh, thoát cầu."
    },
    {
        "ten": "Lining High Carbon 1200", 
        "hang": "Lining", 
        "gia": 750000, 
        "loi_choi": "Phản tạt phòng thủ", 
        "dac_diem": "Sử dụng sợi carbon mật độ cao siêu bền, tối ưu cho những pha thủ cầu."
    },

    # --- PHÂN KHÚC TẦM TRUNG (Từ 1 - 2 triệu) ---
    {
        "ten": "Lining Tectonic 1", 
        "hang": "Lining", 
        "gia": 950000, 
        "loi_choi": "Tấn công mãnh liệt", 
        "dac_diem": "Thiết kế nặng đầu, đập cầu rất đầm tay, quỹ đạo cầu cắm thẳng sân."
    },
    {
        "ten": "Yonex Nanoflare 1000 Play", 
        "hang": "Yonex", 
        "gia": 1100000, 
        "loi_choi": "Phản tạt phòng thủ", 
        "dac_diem": "Vợt siêu nhẹ đầu, tối ưu hóa tốc độ vung vợt nhanh, phòng thủ linh hoạt."
    },
    {
        "ten": "Yonex Arcsaber 11 Play", 
        "hang": "Yonex", 
        "gia": 1150000, 
        "loi_choi": "Tấn công công thủ toàn diện", 
        "dac_diem": "Dòng vợt kiểm soát cầu đỉnh cao, cho đường cầu đi cực kỳ chính xác."
    },
    {
        "ten": "Yonex Astrox 88D Play", 
        "hang": "Yonex", 
        "gia": 1250000, 
        "loi_choi": "Tấn công mãnh liệt", 
        "dac_diem": "Mẫu vợt thiên công tầm trung hot nhất, hỗ trợ đập cầu đầy uy lực ở tuyến sau."
    },
    {
        "ten": "Lining Windstorm 72", 
        "hang": "Lining", 
        "gia": 1450000, 
        "loi_choi": "Phản tạt phòng thủ", 
        "dac_diem": "Trọng lượng siêu nhẹ (chỉ 72g), bắt lưới thần tốc và phản tạt cực nhanh."
    },

    # --- PHÂN KHÚC CAO CẤP (Trên 2 triệu) ---
    {
        "ten": "Yonex Astrox 100 Game", 
        "hang": "Yonex", 
        "gia": 2100000, 
        "loi_choi": "Tấn công mãnh liệt", 
        "dac_diem": "Thân cứng trung bình, nặng đầu, phiên bản dễ chơi của dòng 100ZZ."
    },
    {
        "ten": "Mizuno Altrax 81", 
        "hang": "Mizuno", 
        "gia": 2200000, 
        "loi_choi": "Tấn công công thủ toàn diện", 
        "dac_diem": "Khung vợt xoắn độc đáo giúp giảm lực cản không khí, kiểm soát cầu tốt."
    },
    {
        "ten": "Yonex Astrox 88D Pro", 
        "hang": "Yonex", 
        "gia": 3789000, 
        "loi_choi": "Tấn công mãnh liệt", 
        "dac_diem": "Siêu phẩm tấn công của các vận động viên thế giới, đập quả nào chết quả đó."
    },
    {
        "ten": "Yonex Astrox 100ZZ Dark Navy", 
        "hang": "Yonex", 
        "gia": 4470000, 
        "loi_choi": "Tấn công mãnh liệt", 
        "dac_diem": "Huyền thoại vợt thiên công, đũa siêu nhỏ, đòi hỏi người chơi có lực tay tốt."
    }
]

# 3. Phần hiển thị các ô lựa chọn trên màn hình
loi_choi_chon = st.selectbox(
    "Bạn muốn tìm vợt theo lối chơi nào?",
    ["Tấn công mãnh liệt", "Phản tạt phòng thủ", "Tấn công công thủ toàn diện"]
)

ngan_sach_max = st.slider(
    "Số tiền bạn muốn chi trả (VND):",
    min_value=300000,
    max_value=5000000, # Đã nâng giới hạn lên 5 triệu để vừa các dòng vợt cao cấp mới
    value=1500000,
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

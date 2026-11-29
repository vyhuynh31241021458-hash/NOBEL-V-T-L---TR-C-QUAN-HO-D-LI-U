# T11 – Chart Makeover

## 1. Biểu đồ gốc

| | |
|---|---|
| **Tên biểu đồ** | Vietnam's exports by market |
| **Nguồn** | Mirae Asset Securities Vietnam (MASVN), báo cáo vĩ mô 10/2024, trang 11 |
| **Link** | https://masvn.com/api/attachment/file/1728875339186-MASVN_RS_20241010_Macro_EN_final.pdf |
| **Ngày truy cập** | 24/11/2026 |
| **Dữ liệu** | Xuất khẩu theo tháng sang 6 thị trường, 01/2023–09/2024, triệu USD |

![Biểu đồ đường gốc của MASVN: 6 thị trường, 6 màu, chú giải bên phải, đường làm mượt.](../../outputs/t11_makeover/t11_original_masvn.png)

## 2. Nhận xét theo nguyên tắc Buổi 3

| Vấn đề | Nguyên tắc | Ảnh hưởng |
|---|---|---|
| 6 đường nổi bật ngang nhau | Preattentive attributes | Không có điểm nhấn, người xem không biết nhìn Mỹ hay Trung Quốc trước |
| Chú giải tách riêng bên phải | Gestalt – proximity, connection | Phải dò màu qua lại giữa đường và chú giải |
| Nhiều màu gần nhau (xanh: Trung Quốc, EU; nâu, cam: Nhật Bản, Hàn Quốc) | Colour, channel ranking | Khó phân biệt, nhất là khi in xám |
| Nhật Bản và Hàn Quốc chồng sát nhau ở đáy | Gestalt – similarity | Hai đường gần như không tách được |
| 21 mốc tháng, đường làm mượt | Clutter, cognitive load | Trục dày đặc; làm mượt tạo đỉnh, đáy không có trong số liệu |
| Tiêu đề chỉ mô tả | Visual hierarchy | Không nêu phát hiện chính |

## 3. Bản vẽ lại

![Biểu đồ đường 2005–2024: Hoa Kỳ màu cam và Trung Quốc màu xanh nổi bật, 4 thị trường còn lại màu xám, nhãn tên và giá trị 2024 ở cuối mỗi đường.](../../outputs/t11_makeover/t11_redesign.png)

![So sánh trước và sau.](../../outputs/t11_makeover/t11_before_after.png)

| Quyết định | Lý do |
|---|---|
| Hoa Kỳ, Trung Quốc có màu theo house style; 4 thị trường còn lại xám | Một điểm nhấn trên nền xám (preattentive) |
| Nhãn tên và giá trị 2024 ở cuối đường, bỏ chú giải | Gần nhau thì đọc như một nhóm (proximity) |
| Đường thẳng nối các năm, trục Y từ 0 | Không tạo đỉnh giả; so độ lớn đúng tỷ lệ |
| Số năm 2005–2024 thay cho số tháng | Cùng phạm vi dự án, ít mốc hơn |
| Tiêu đề nêu kết luận, phụ đề có số | Người xem nắm thông điệp trước khi đọc trục |

**Số liệu:** CEPII BACI HS2002 V202601 (`data/clean/partner_year.csv`), xuất khẩu theo năm, loại mã tổng hợp. EU-27 tính theo thành phần hiện nay cho mọi năm; ASEAN gồm 9 nước, không tính Việt Nam. Năm 2024: Hoa Kỳ 140.5, Trung Quốc 94.0, EU-27 66.4, ASEAN 38.7, Hàn Quốc 28.4, Nhật Bản 26.5 tỷ USD. Bản gốc dùng số tháng của hải quan nên số không so trực tiếp với BACI.

## 4. Giải thích (~150 từ)

Biểu đồ gốc cho sáu thị trường cùng độ nổi bật, mỗi thị trường một màu và đặt chú giải tách riêng. Người xem phải dò màu qua lại, còn Nhật Bản và Hàn Quốc gần như chồng lên nhau. Đường làm mượt và 21 mốc tháng khiến hình rối và có thể tạo đỉnh, đáy không có trong số liệu. Tiêu đề chỉ mô tả nội dung, chưa nêu phát hiện. Bản vẽ lại giữ dạng đường vì nhiệm vụ là theo dõi xu hướng, nhưng chỉ tô màu hai thị trường lớn nhất theo house style, đưa bốn thị trường còn lại về xám và ghi nhãn trực tiếp ở cuối mỗi đường. Trục Y bắt đầu từ 0, các năm nối bằng đường thẳng. Tiêu đề nêu kết luận: Hoa Kỳ bỏ xa các thị trường khác, năm 2024 đạt 140.5 tỷ USD, gấp 1.5 lần Trung Quốc. Dữ liệu chuyển sang BACI theo năm để khớp phạm vi 2005–2024 của dự án.

## 5. Tái tạo hình

```powershell
python -m docs.appendix.t11_makeover
```

Script đọc `partner_year.csv`, xuất `t11_redesign.png`, `t11_redesign.svg`, `t11_before_after.png` vào `outputs/t11_makeover/`. [Script](t11_makeover.py)

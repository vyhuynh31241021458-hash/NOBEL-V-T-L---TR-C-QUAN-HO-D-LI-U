# T07 – Cây câu hỏi

## 1. Người xem và quyết định

| | |
|---|---|
| **Ai xem** | VietTrade Insight Unit (khách hàng chính); sau đó là bộ, ngành, doanh nghiệp xuất khẩu, công chúng |
| **Quyết định** | Chọn 3 tổ hợp sản phẩm – thị trường để xúc tiến |
| **Cần biết** | Việt Nam mạnh ở đâu, phụ thuộc vào đâu, gặp rủi ro gì |
| **Hình thức** | Tối đa 3 biểu đồ giải thích + 1 công cụ khám phá (explorer) |

## 2. Câu hỏi lớn

Vị thế của Việt Nam trong thương mại toàn cầu đã thay đổi như thế nào trong 20 năm qua (2005–2024), và mức độ tập trung, phụ thuộc của Việt Nam vào một số ít sản phẩm và đối tác lớn đến đâu?

## 3. Câu hỏi phụ → Task (hành động + đối tượng)

### Q1. Xuất khẩu và nhập khẩu thay đổi thế nào theo nhóm sản phẩm (phần và chương HS)?

| Mã | Hành động | Đối tượng | Dữ liệu | Phục vụ |
|---|---|---|---|---|
| Q1.1 | Xác định xu hướng | Kim ngạch XK, NK, cán cân thương mại 2005–2024 | trade_year | Bối cảnh |
| Q1.2 | So sánh | Cơ cấu XK theo phần HS qua các mốc năm | section_year | Mạnh |
| Q1.3 | Xác định | Chương HS có tỷ trọng lớn nhất và tăng nhanh nhất | product_year_enriched | Mạnh |
| Q1.4 | So sánh | XK và NK của cùng một chương HS | product_year | Phụ thuộc |
| Q1.5 | Đặt trong bối cảnh | Thương mại so với GDP, FDI | baci_wdi_vietnam_2005_2024 | Bối cảnh |

### Q2. Mức độ tập trung đối tác thay đổi thế nào theo thời gian?

| Mã | Hành động | Đối tượng | Dữ liệu | Phục vụ |
|---|---|---|---|---|
| Q2.1 | Xếp hạng | Top 10 đối tác XK và NK năm 2024 | partner_year | Phụ thuộc |
| Q2.2 | So sánh thay đổi | Tỷ trọng các đối tác lớn năm 2005 và 2024 | partner_year | Phụ thuộc |
| Q2.3 | Đo xu hướng | HHI và tỷ trọng top 5 đối tác, theo XK và NK | partner_year | Rủi ro |
| Q2.4 | Phát hiện bất thường | Năm và đối tác tăng, giảm đột biến | partner_year | Rủi ro |
| Q2.5 | Theo dõi thứ hạng | Top 10 đối tác thay đổi vị trí qua 20 năm | partner_year | Bối cảnh |
| Q2.6 | Phân nhóm | Kiểu đối tác theo cơ cấu sản phẩm và tăng trưởng | partner_section_year | Chọn thị trường |
| Q2.7 | Xếp hạng | Đối tác lớn nhất trong từng chương HS *(từ phỏng vấn)* | partner_product_year | Phụ thuộc, chọn thị trường |
| Q2.8 | Đo xu hướng | HHI theo từng chương HS qua các năm *(từ phỏng vấn)* | partner_product_year | Rủi ro |

### Q3. Mạng lưới Việt Nam – ASEAN – đối tác lớn có cấu trúc thế nào, và thay đổi ra sao?

| Mã | Hành động | Đối tượng | Dữ liệu | Phục vụ |
|---|---|---|---|---|
| Q3.1 | Xác định | Nước trung tâm của mạng lưới (dòng thương mại lớn nhất) | network_year | Bối cảnh |
| Q3.2 | So sánh | Thương mại nội khối ASEAN với ASEAN – đối tác lớn, 2005 và 2024 | network_year | Phụ thuộc |
| Q3.3 | Tìm quan hệ bất đối xứng | "Ai phụ thuộc vào ai" giữa từng cặp nước | network_year | Rủi ro |

### Q4. Trong cửa hàng tại TP.HCM, bao nhiêu hàng là "Made in Vietnam", theo ngành hàng (phần HS) và mức giá?

| Mã | Hành động | Đối tượng | Dữ liệu | Phục vụ |
|---|---|---|---|---|
| Q4.1 | So sánh | Tỷ trọng "Made in Vietnam" giữa các phần HS | survey_final | Mạnh, phụ thuộc |
| Q4.2 | So sánh | Tỷ trọng "Made in Vietnam" theo mức giá thấp / trung bình / cao | survey_final | Mạnh |
| Q4.3 | Đo lường | Tập trung xuất xứ trên kệ: tỷ trọng cộng dồn 3 xuất xứ đứng đầu mỗi phần HS | survey_final | Phụ thuộc |
| Q4.4 | Đối chiếu | Hàng Việt xuất khẩu mạnh so với hàng Việt trên kệ, cùng chương HS | survey_final, baci_hs_summary | Mạnh, rủi ro |

Ngành hàng = phần HS, để nối trực tiếp dữ liệu kệ hàng với BACI (đề mục 2.2, 5.2).

## 4. Tiêu chí chọn 3 tổ hợp sản phẩm – thị trường

Tổ hợp = một chương HS × một thị trường (`partner_product_year`, 2005–2024).

| # | Tiêu chí | Đo bằng | Chấm |
|---|---|---|---|
| 1 | Quy mô | Kim ngạch XK 2024 | Càng lớn càng tốt |
| 2 | Tăng trưởng | Tăng trưởng kép 2015–2024 | Càng cao càng tốt |
| 3 | Dư địa | Tỷ trọng thị trường trong XK của chương | Thấp – trung bình tốt hơn quá cao |
| 4 | Giảm phụ thuộc | Tổ hợp tăng thì HHI XK có giảm không | Giảm HHI → điểm cao |
| 5 | Thế mạnh "Made in VN" | XK so với NK đầu vào cùng chương; % hàng Việt trên kệ | Càng cao càng tốt |
| 6 | Rào cản | Thuế, tiêu chuẩn, truy xuất nguồn gốc | Điều kiện loại hoặc ghi chú |

**Cách chọn:**
1. Lọc tổ hợp có XK 2024 ≥ 500 triệu USD, thêm các cặp gợi ý từ phỏng vấn (cá tra → EU/Brazil, nghêu → Tây Ban Nha/Ý, cá trê → Mỹ).
2. Chấm tiêu chí 1–5 trên thang 0–1, trọng số 25 / 20 / 15 / 20 / 20; tiêu chí 6 dùng để loại.
3. Lấy top 10, chọn 3 tổ hợp không trùng thị trường và không trùng chương HS.
4. Kiểm tra độ nhạy: đổi trọng số ±10 điểm, ghi lại kết quả.

Biên lợi nhuận, tỷ trọng chế biến sâu, thị phần so với đối thủ (người phỏng vấn B đề nghị) chưa đo được bằng dữ liệu hiện có, ghi vào giới hạn.

## 5. Big Idea v0 (giả thuyết)

> "Việt Nam đã trở thành một công xưởng xuất khẩu lớn, nhưng hơn một nửa mức tăng xuất khẩu 20 năm qua đến từ máy móc, thiết bị điện, và thương mại ngày càng dồn vào hai đối tác: Mỹ là thị trường mua lớn nhất, còn Trung Quốc vừa là nguồn đầu vào lớn nhất, vừa là thị trường lớn nhất của hàng điện tử. Vì vậy chương trình xúc tiến nên ưu tiên những tổ hợp vừa có giá trị 'Made in Vietnam' thực chất, vừa giúp giảm sự phụ thuộc đó."

**Bằng chứng ban đầu** (BACI và khảo sát đã làm sạch):
- Phần XVI (chương 84–85) tăng từ 9% lên 55% kim ngạch XK (2005 → 2024), đóng góp 58.5% mức tăng XK.
- Năm 2024, Mỹ nhận 28% XK; Trung Quốc cung cấp 42% NK (2005: 15%) và nhận 19% XK.
- HHI NK tăng từ khoảng 820 lên khoảng 2,140; HHI XK từ khoảng 760 lên khoảng 1,250.
- Chương 85 năm 2024: NK 139 tỷ USD, bằng 71% XK (197 tỷ USD); 42% nguồn NK từ Trung Quốc.
- Chương 85 chiếm 39% XK, nhưng 0/18 phụ kiện điện tử khảo sát ghi "Made in Vietnam" (17 Trung Quốc, 1 Thái Lan; chỉ ở AEON Bình Tân).

**Kiểm tra điều kiện bác bỏ:**
- Nhóm hàng khác cũng tăng nhanh? Tăng 6.7 lần nhưng chậm hơn: 10.5%/năm so với 25.8%/năm của chương 84–85 → "tập trung" vẫn đứng.
- Chương 85 chủ yếu bán ngoài Mỹ – Trung Quốc? Không: hai nước nhận khoảng 49%, Trung Quốc lớn nhất (27%).
- Đầu vào nhập khẩu của chương 85 nhỏ? Không: NK bằng 71% XK.

**Đối chiếu phỏng vấn (T08):** người B: rủi ro khi 60–70% kim ngạch một mặt hàng dồn vào một thị trường → ủng hộ vế "tập trung – phụ thuộc". Người A: cùng nhãn "Made in Vietnam" có hàng chỉ gia công → ủng hộ vế "giá trị thực chất". Người A ước tính 80–90% hàng trên kệ là hàng Việt; khảo sát cho thấy 59.5% (237/398). Big Idea v0 giữ nguyên.

## 6. Giới hạn

- Khảo sát kệ: 398 sản phẩm, 4 siêu thị TP.HCM (AEON Bình Tân 175, GO! An Lạc 175 ngày 12/11; GO! Tô Hiến Thành 35, AEON Tạ Quang Bửu 13 ngày 22/11). Không đại diện cả nước; Phần XVI chỉ 19 mẫu.
- Tỷ lệ trên kệ siêu thị không phản ánh nhu cầu trong nước (nhiều hàng bán ở chợ truyền thống).
- Nhãn "Made in" không cho biết nguồn nguyên liệu hay quốc gia của thương hiệu.
- Khảo sát dùng HS2022, BACI dùng HS2002; giả định tương đương ở cấp chương.
- BACI cao hơn WDI 7.7% (2011) đến 24.8% (2024); dữ liệu BACI 2024 ít hơn 2023 khoảng 17% số dòng.
- Chưa tách tái xuất, quá cảnh; tỷ lệ NK/XK chỉ là chỉ báo gần đúng, không phải giá trị gia tăng.
- USD danh nghĩa, chưa điều chỉnh lạm phát.
- Số ở mục 5 tính khi còn giữ mã S19 (Other Asia, nes). Từ M4 nhóm loại S19 khỏi tỷ trọng đối tác và HHI (C04, C05), ví dụ HHI NK 877 → 2,298.

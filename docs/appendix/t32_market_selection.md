# T32 — Đánh giá và đề xuất ba cặp sản phẩm–thị trường

## 1. Quyết định và phạm vi

**Ba cặp cần ưu tiên nghiên cứu thêm:** HS 84–Ấn Độ, HS 84–Canada, HS 39–Ba Lan. Đây là kết quả sàng lọc dữ liệu lịch sử, không phải khuyến nghị chắc chắn nên đầu tư, dự báo doanh thu hoặc khẳng định nhu cầu chưa được đáp ứng.

Đề T32 được cung cấp không chỉ định hướng thương mại, thời kỳ, tiêu chí, trọng số, ngưỡng hay ràng buộc đa dạng hóa danh mục. Phân tích chủ động chọn hướng xuất khẩu từ Việt Nam, cấp chương HS × đối tác và giai đoạn 2020–2024; không áp đặt mỗi chương chỉ được xuất hiện một lần. Nhóm cần xác nhận các giả định này trước khi sử dụng như quyết định chính thức.

## 2. Nguồn và phạm vi ứng viên

- `data/baci/data_clean/partner_product_year.csv`: kim ngạch xuất khẩu danh nghĩa USD, BACI HS2002 V202601.
- `data/clean/partner_year.csv`: tên và ISO3 theo mã BACI, ghép nhiều-một; áp dụng quy tắc đối tác hợp lệ giống C05/T30 (ISO3 ba chữ cái in hoa, loại mã tổng hợp và mã rỗng/999).
- `data/baci/data_clean/hs_classification.csv`: tên chương HS2002.
- `data/clean/survey_final.csv`: khảo sát 398 lượt ghi nhận tại bốn điểm bán; chỉ sử dụng mẫu có xuất xứ Việt Nam và `verify_status=OK` để xác định chương có liên hệ với khảo sát. Không dùng tỷ lệ mẫu làm thị phần, năng lực sản xuất hay nhu cầu tại nước ngoài. HS2022 và HS2002 chỉ nối theo mã chương; chưa kiểm chứng concordance chi tiết.

Điều kiện cơ sở: có ít nhất một mẫu khảo sát như trên, có kim ngạch dương được quan sát đủ năm 2020–2024, kim ngạch 2024 ≥ 1 triệu USD. Ngưỡng 1 triệu là giả định sàng lọc nhiễu, không phải tiêu chuẩn đầu tư. Không điền 0 cho năm thiếu. Có 1.381 cặp đủ điều kiện cơ sở; các cặp bị loại không được xem là không có tiềm năng. Tỷ trọng đối tác tính trên toàn bộ đối tác hợp lệ của chương năm 2024, trước khi lọc ứng viên.

## 3. Mô hình chấm điểm

| Tiêu chí | Trọng số | Cách tính | Hướng ưu tiên |
|---|---:|---|---|
| Quy mô | 40% | Xuất khẩu cặp năm 2024 (USD) | Cao |
| Tăng trưởng | 30% | CAGR = ((X2024/X2020)^(1/4) − 1) × 100 | Cao |
| Ổn định | 20% | Độ lệch chuẩn dân số của 4 tốc độ tăng YoY, điểm phần trăm | Thấp |
| Dư địa đa dạng hóa | 10% | X2024 của cặp / tổng xuất khẩu chương tới mọi đối tác hợp lệ năm 2024 × 100 | Thấp |

Quy mô và tăng trưởng được ưu tiên để cân bằng nền tảng giao thương hiện hữu với động lực tăng trưởng; ổn định và đa dạng hóa là yếu tố bổ sung. Tỷ trọng thấp chỉ là proxy cho đa dạng hóa danh mục thị trường của Việt Nam, không phải thị phần nhập khẩu tại đích. Điểm chuẩn hóa bằng 100 × (rank − 1)/(N − 1), dùng rank trung bình nếu đồng hạng, đảo chiều với tiêu chí càng thấp càng tốt. Điểm tổng là tổng điểm thành phần nhân trọng số. Xếp giảm dần theo điểm, rồi kim ngạch 2024 giảm dần, mã HS và mã đối tác tăng dần. Không làm tròn trước xếp hạng. Điểm tương đối với tập ứng viên, không phải xác suất thành công.

## 4. Kết quả cơ sở

| Hạng | Cặp | XK 2024 (triệu USD) | CAGR (%) | Biến động YoY (điểm %) | Tỷ trọng đối tác (%) | Điểm /100 | Top 3 trong 8 kịch bản |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | HS 84 – Ấn Độ | 1.223,19 | 34,66 | 12,51 | 1,55 | 83,58 | 5 |
| 2 | HS 84 – Canada | 1.949,78 | 39,60 | 16,30 | 2,47 | 82,54 | 5 |
| 3 | HS 39 – Ba Lan | 208,13 | 50,92 | 10,76 | 2,08 | 82,42 | 3 |

- **HS 84 – Ấn Độ:** quy mô lớn, tăng trưởng 34,66%/năm, biến động thấp hơn Canada; đứng đầu cơ sở. Nghiên cứu tiếp mã HS6 cụ thể, khách hàng công nghiệp, tiêu chuẩn kỹ thuật và khả năng cung ứng của doanh nghiệp Việt Nam.
- **HS 84 – Canada:** quy mô lớn nhất trong ba cặp, CAGR 39,60%; biến động YoY cao hơn hai cặp còn lại. Nghiên cứu tiếp HS6, quy tắc xuất xứ, chi phí logistics và các điều kiện tiếp cận thị trường.
- **HS 39 – Ba Lan:** quy mô nhỏ hơn nhưng CAGR cao nhất, biến động thấp nhất trong ba cặp; chỉ vào top 3 ở ba kịch bản nên ưu tiên có điều kiện. Nghiên cứu tiếp loại sản phẩm nhựa cụ thể, yêu cầu môi trường, tiêu chuẩn EU, cạnh tranh và biên lợi nhuận.

Khảo sát chỉ có 1 mẫu Việt Nam trạng thái OK ở HS 84 và 2 ở HS 39, đều tại một điểm bán cho mỗi chương. Không thể suy rộng sang năng lực xuất khẩu của từng doanh nghiệp. Hai cặp HS 84 cùng chương nên danh mục chưa đa dạng theo sản phẩm; nếu nhóm yêu cầu ba chương khác nhau cần chạy lại với ràng buộc riêng.

## 5. Phân tích độ nhạy

| Kịch bản | Quy mô / Tăng trưởng / Ổn định / Đa dạng hóa | Top 3 theo thứ tự |
|---|---|---|
| Cơ sở | 40/30/20/10 | 84–IND; 84–CAN; 39–POL |
| Bằng nhau | 25/25/25/25 | 84–SLV; 85–MUS; 84–NIC |
| Ưu tiên quy mô | 60/20/15/5 | 84–IND; 84–CAN; 85–GBR |
| Ưu tiên tăng trưởng | 25/50/15/10 | 39–POL; 84–IND; 84–CAN |
| Ưu tiên ổn định | 25/20/45/10 | 85–GBR; 84–THA; 84–BRA |
| Ưu tiên đa dạng hóa | 25/20/20/35 | 85–MUS; 84–SLV; 84–NIC |
| Ngưỡng 0,5 triệu USD | 40/30/20/10 | 84–IND; 39–POL; 84–CAN |
| Ngưỡng 5 triệu USD | 40/30/20/10 | 84–IND; 84–CAN; 84–BRA |

Ngưỡng thay đổi làm số ứng viên thay đổi từ 1.601 xuống 928 và percentile được tính lại. Không có cặp nào nằm trong top 3 ở mọi kịch bản. Ấn Độ và Canada bền hơn Ba Lan, nhưng vẫn nhạy với trọng số. Không diễn giải tần suất top 3 như xác suất thành công; đây chỉ là tám cấu hình giả định. Tệp sensitivity ghi cả ứng viên không đạt điều kiện ở từng kịch bản, để trống điểm/hạng thay vì gán 0.

## 6. Dữ liệu còn thiếu và bước tiếp theo

Chưa có tổng nhập khẩu tại thị trường đích, thị phần Việt Nam trong tổng nhập khẩu, đối thủ, thuế và hàng rào phi thuế, nhu cầu theo HS6, chi phí logistics, giá bán/biên lợi nhuận, năng lực sản xuất cụ thể, hoặc bằng chứng phỏng vấn đủ để xác nhận khả thi. Kim ngạch USD danh nghĩa chịu ảnh hưởng giá và tỷ giá; CAGR không phải dự báo. Điều kiện đủ năm và ngưỡng quy mô có thể loại các thị trường mới nổi. Vì vậy cần xác minh các nguồn trên và thử trọng số do nhóm thống nhất trước khi đưa ra quyết định đầu tư.

## 7. Tái lập và bàn giao

Mở `notebooks/story/T32_scoring.ipynb` từ thư mục dự án, chọn Python kernel có pandas, numpy và chạy Restart & Run All. Notebook tự tạo `outputs/story/scoring/` và ba CSV: `candidate_scores.csv` (1.381 dòng, điểm và hạng cơ sở), `selected_pairs.csv` (3 dòng, quyết định và độ bền), `sensitivity.csv` (12.808 dòng, 1.601 cặp × 8 kịch bản). Kiểm tra schema, khóa ghép, dữ liệu hữu hạn/không âm, phạm vi tỷ trọng/điểm, số top 3 mỗi kịch bản và thứ hạng đầu ra đã chạy thành công trên bản ZIP dự án. Không sửa T30/C05 hoặc dữ liệu nguồn.

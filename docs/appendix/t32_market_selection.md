# T32 – Đánh giá và đề xuất ba cặp sản phẩm–thị trường

## 1. Quyết định và phạm vi

VietTrade Insight Unit cần ba tổ hợp chương HS × thị trường để ưu tiên nghiên cứu cho xúc tiến xuất khẩu. Phương pháp đánh giá tuân theo cây câu hỏi và bộ tiêu chí thống nhất tại T07 (`docs/appendix/t07_question_tree.md`). Dữ liệu BACI HS2002, USD danh nghĩa; khảo sát HS2022. Không sử dụng dữ liệu nhập khẩu như doanh số tại thị trường đích.

## 2. Sàng lọc và phương pháp

- Dùng partner_product_year.csv, partner_year.csv, product_year.csv, survey_final.csv. Lọc đối tác giống C05/T30: ISO3 ba chữ cái, loại WLD/WORLD/ALL/TOT/TOTAL/XXX và mã rỗng/999; ghép bằng partner_code. Giữ HS2 hai ký tự. Không thay dòng kim ngạch thiếu bằng 0.
- Ứng viên: xuất khẩu 2024 ≥500 triệu USD hoặc gợi ý T08. Gợi ý cá tra/nghêu/cá trê được đại diện bằng HS03, không suy ra kim ngạch riêng từng loài. EU được mở rộng thành 27 thị trường thành viên, gồm Tây Ban Nha, Ý; thêm Brazil và Mỹ. Đây là giả định mở rộng vì T07 chọn thị trường không trùng và BACI dùng mã đối tác. Hàng chế biến có thể thuộc chương khác; cần xác minh HS6. Các ứng viên phỏng vấn không cần đạt ngưỡng. Thiếu năm đầu hoặc cuối dương thì không chấm CAGR, không được xếp hạng.
- Rào cản T08 là điều kiện loại nếu có bằng chứng không đáp ứng; hồ sơ hiện chỉ có ghi chú chung về chất lượng, tiêu chuẩn, thuế, truy xuất. Không có bằng chứng đủ để xác nhận một cặp cụ thể bị loại hay đã đạt. Tất cả đánh dấu UNVERIFIED, chưa có cặp bị loại vì rào cản đã xác minh. Do đó kết quả là danh sách nghiên cứu có điều kiện, không phải danh sách đủ điều kiện triển khai. Cần cập nhật dữ liệu rào cản và chạy lại trước quyết định.

| Tiêu chí | Trọng số | Công thức vận hành (điểm 0–1) |
|---|---:|---|
| Quy mô | 25% | Percentile rank của XK 2024, (rank trung bình − 1)/(n−1) |
| Đà tăng trưởng | 20% | Percentile rank CAGR = (XK2024/XK2015)^(1/9)−1 |
| Dư địa | 15% | min(1,(1−s)/0.9), s là tỷ trọng đối tác trong XK chương năm 2024, trên đối tác hợp lệ; ≤10% đạt 1, giảm tuyến tính sau đó. Đây là giả định vận hành, không phải đo cầu chưa đáp ứng. |
| Giảm phụ thuộc | 20% | Percentile rank của HHI trước − HHI sau khi XK cặp tăng 10%, các đối tác khác giữ nguyên. HHI cấp chương trên toàn bộ đối tác hợp lệ, không gộp Khác. |
| Made in VN thực chất | 20% | 0.5 × XK/(XK+NK) cấp chương năm 2024 + 0.5 × tỷ lệ hàng Việt trên kệ (mẫu xác minh OK cùng HS2). |

Điểm tổng = tổng điểm thành phần nhân trọng số (thang 0–1). Tiêu chí 6 không có trọng số. Percentile tính trên tập đủ điều kiện. Với tiêu chí 4, HHI sau = [HHI trước + 10000×(1.1²−1)×s²]/(1+0.1×s)². HHI cấp chương được chọn vì T07 quan tâm tập trung từng chương (Q2.8); không khẳng định HHI toàn quốc sẽ giảm. Tăng 10% chỉ là mô phỏng, không dự báo. Tiêu chí 5 dùng toàn bộ đối tác trong product_year.csv; không đo trực tiếp đầu vào nhập khẩu hay giá trị gia tăng. Mẫu kệ chỉ lấy 384 dòng OK; dưới 10 mẫu gắn cảnh báo, không tự loại. Thiếu mẫu kệ giữ NaN ở chỉ số gốc; giả định điểm thành phần kệ trung tính 0.5 khi tính cơ sở và kiểm tra hai biên 0/1. Đây không phải tỷ lệ quan sát. T07 chưa quy định ngưỡng dư địa, cỡ tăng HHI, phép chuẩn hóa và trọng số nội bộ tiêu chí 5; các lựa chọn này cần nhóm xác nhận.

## 3. Kết quả

Có 160 ứng viên đủ điều kiện chấm điểm. Bảng kiểm tra ứng viên ghi thêm trường hợp HS39–Ba Lan không đạt ngưỡng sàng lọc (không xếp hạng). Chọn tổ hợp ba cặp có tổng điểm cao nhất trong Top 10, không trùng HS2 và không trùng ISO3; nếu hòa, ưu tiên thứ tự xếp hạng đã sắp theo điểm, kim ngạch, HS, ISO3. Không tự mở rộng Top 10 nếu không tìm được tổ hợp khả thi.

### Top 10 cơ sở

| Hạng | HS | ISO3 | Điểm /100 | Chọn? |
|---:|---|---|---:|---|
| 1 | 84 | KOR | 88.47 | Có |
| 2 | 84 | MEX | 85.80 | Không |
| 3 | 84 | HKG | 84.22 | Không |
| 4 | 84 | CAN | 80.51 | Không |
| 5 | 61 | JPN | 79.32 | Có |
| 6 | 62 | CHN | 79.32 | Có |
| 7 | 85 | HKG | 78.97 | Không |
| 8 | 61 | KOR | 78.46 | Không |
| 9 | 61 | DEU | 77.89 | Không |
| 10 | 44 | USA | 77.60 | Không |

### Ba cặp cần ưu tiên nghiên cứu thêm

| HS | Thị trường | XK 2024 (triệu USD) | CAGR | NK/XK chương | HHI giảm (điểm) | Hàng Việt trên kệ | Điểm /100 | Số kịch bản chọn |
|---|---|---:|---:|---:|---:|---|---:|---:|
| 84 | Rep. of Korea (KOR) | 5186.48 | 37.21% | 43.05% | 15.44 | 50.00% (n=2) | 88.47 | 13/13 |
| 61 | Japan (JPN) | 2268.34 | 6.56% | 9.68% | 23.04 | 100.00% (n=24) | 79.32 | 9/13 |
| 62 | China (CHN) | 1146.52 | 13.79% | 9.71% | 11.35 | 85.71% (n=21) | 79.32 | 9/13 |

HS84–Hàn Quốc đứng đầu và có quy mô cao; tỷ trọng thị trường tương đối thấp, mô phỏng HHI giảm, nhưng bằng chứng kệ chỉ có 2 mẫu OK. HS61–Nhật Bản và HS62–Trung Quốc có tỷ lệ NK/XK thấp và tỷ lệ hàng Việt trên kệ cao hơn; đồng thời thỏa ràng buộc đa dạng chương và thị trường. Trung Quốc là đối tác lớn chung của Việt Nam: lựa chọn HS62–CHN chỉ giảm tập trung trong chương 62 theo mô phỏng, không chứng minh giảm phụ thuộc Trung Quốc ở cấp quốc gia. Cần rà lại định hướng này trước xúc tiến.

### Kiểm tra trường hợp không đạt ngưỡng: HS39–Ba Lan

XK cặp năm 2024 = 208.126031 triệu USD, dưới 500 triệu USD, không thuộc gợi ý T08. Loại ngay vòng sàng lọc, không có điểm tổng/hạng chính thức. XK cả chương 39 khoảng 10.12 tỷ USD, NK 19.68 tỷ USD, tỷ lệ NK/XK khoảng 194.45%. Điều này làm yếu chỉ báo thế mạnh thực chất, nhưng không chứng minh tỷ lệ nguyên liệu nhập khẩu. Tỷ lệ NK/XK được sử dụng trong tiêu chí 5, không phải một điều kiện loại trừ độc lập.

## 4. Độ nhạy

13 kịch bản: cơ sở, từng tiêu chí tăng/giảm 10 điểm phần trăm (10 kịch bản, các trọng số còn lại co giãn tỷ lệ để tổng 100%), và 2 biên giả định mẫu kệ thiếu. Mỗi kịch bản xếp hạng lại, tối ưu bộ ba trong Top 10 theo cùng ràng buộc. Cả 13 kịch bản đều tìm được bộ ba hợp lệ. HS84–KOR được chọn 13/13, HS61–JPN và HS62–CHN đều 9/13. Kết quả chưa bất biến với trọng số; không diễn giải số lần chọn là xác suất thành công.

## 5. Hạn chế và bước tiếp theo

- BACI năm 2024 có nguy cơ chưa đầy đủ và khác WDI; USD danh nghĩa, không điều chỉnh giá. So sánh HS2022–HS2002 ở cấp chương chỉ là giả định.
- Mẫu 398 sản phẩm tại 4 siêu thị, 384 xác minh OK dùng để chấm, không đại diện quốc gia; n nhỏ và dữ liệu kệ thiếu làm điểm bất định. Made in không đồng nghĩa giá trị gia tăng nội địa.
- CAGR dựa hai đầu mút, không phản ánh biến động nội kỳ; HHI mô phỏng không đo nhu cầu hoặc rủi ro địa chính trị.
- Thiếu dữ liệu thuế, chuẩn kỹ thuật, truy xuất, chi phí logistics, biên lợi nhuận, tỷ trọng chế biến sâu, thị phần so với đối thủ và đầu vào thực tế. Cần kiểm tra từng mặt hàng HS6, từng thị trường, rồi áp dụng điều kiện loại rào cản và xếp hạng lại.
- Kết luận: ba cặp cần ưu tiên nghiên cứu thêm, không khẳng định nên đầu tư.

## 6. Tái lập

Mở notebooks/story/T32_scoring.ipynb, Run All. Ba CSV được ghi vào outputs/story/scoring. candidate_scores lưu cả chỉ số gốc, điểm thành phần, trạng thái rào cản, lý do đủ/không đủ điều kiện; selected_pairs lưu 3 cặp và số lần chọn; sensitivity lưu từng ứng viên mỗi kịch bản và trọng số. Điểm CSV trên thang 0–1; tỷ lệ gốc dạng 0–1. Các chỉ số HHI sử dụng trong phân tích được tính từ dữ liệu đối tác hợp lệ, nhất quán với quy tắc của C05 và T30.

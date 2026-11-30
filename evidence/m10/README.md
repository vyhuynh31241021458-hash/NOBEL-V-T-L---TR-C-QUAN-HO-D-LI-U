# M10 · Đánh giá và cải thiện P03

Dashboard M5 tổng hợp thương mại hàng hóa Việt Nam 2005–2024 theo quy mô, cơ cấu xuất khẩu và tập trung đối tác. M10 lấy dashboard Python tĩnh làm bản đánh giá và chỉnh sửa. T31 được kiểm kỹ thuật như explorer bổ trợ.

**Kết quả bàn giao:** 11 cải tiến V2, một mục ghi nhận từ lịch sử Git và một đề xuất riêng cho T31. Bản mô phỏng V1 gồm 30 lượt tác vụ từ năm hồ sơ sinh viên, 70% đạt và 2/5 hồ sơ nhớ đúng hai đối tác dẫn đầu trong Five-Second Test. Kết quả kỹ thuật trực tiếp xác nhận 15/15 tham chiếu ở mỗi phiên bản và 7 bảng xuất giống từng byte. Chưa có phiên người dùng thật hoặc trao đổi peer review với nhóm khác.

| Đầu ra | Tệp |
| --- | --- |
| Bối cảnh, đối tượng, luồng sử dụng, lịch sử và kiểm định lồng nhau | [Khảo sát dự án](project_assessment.md) |
| Quy trình, nhiệm vụ, tiêu chí và phân tích usability | [Báo cáo](usability.md) · [Lượt mô phỏng](usability_simulated.csv) · [Tổng hợp](usability_summary.csv) · [Phiếu phiên thật](usability_live_template.csv) |
| Five-Second Test của C04A/B | [Báo cáo](five_second.md) · [Câu trả lời mô phỏng](five_second_simulated.csv) · [Tổng hợp](five_second_summary.csv) · [Ảnh V1](before/five_second_v1.png) · [Ảnh V2](after/five_second_v2.png) |
| Cộng tác và đánh giá đồng đẳng | [Bản nháp gửi](peer_review_outgoing.md) · [Phiếu chờ phản hồi](peer_review_incoming.md) · [Self-review](self_review.md) |
| Nhật ký cải tiến | [Bảng vị trí từng thay đổi](verification.md#vị-trí-các-cải-tiến-trên-dashboard) · [improvement_log.csv](improvement_log.csv) |
| Bằng chứng | [Trước](before/) · [Sau](after/) · [Báo cáo kiểm chứng](verification.md) |
| Code và bản V2 | [Notebook M5](../../notebooks/m5_dashboard.ipynb) · [PNG](../../outputs/dashboard/dashboard_v2.png) · [PDF](../../outputs/dashboard/dashboard_v2.pdf) |
| Tái tạo | [Tính chỉ số mô phỏng](summarize.py) · [Kiểm tra và xuất hình](verify.py) |

## M10 đã kiểm tra gì và chỉnh ở đâu?

Người chấm có thể mở [hướng dẫn đối chiếu từng tác vụ](usability.md#hướng-dẫn-người-chấm-kiểm-tra-từ-v1-đến-v2) để xem câu trả lời, bằng chứng, vị trí sửa và cách xác nhận trên V2.

| Cách kiểm tra | Kết quả phát hiện ở V1 | Chỉnh ở V2 và vị trí |
| --- | --- | --- |
| Xem trực tiếp dashboard ở chiều rộng 1440 px và rà theo checklist đồng đẳng đề xuất | Nhãn nhập khẩu 39.7 năm 2005 sát trục. Hai ô đối tác dùng thang khác nhau. Tiêu chí chọn sáu đối tác chỉ thấy khi đọc code. | Dời hai nhãn năm 2005 ở **C01A, ô trên trái** (I02). Cho **C04A/B, hai ô dưới bên trái và ở giữa** dùng chung thang 0–50% (I04). Ghi cách chọn sáu đối tác và cách tính HHI trong **chú thích cuối trang** (I11). |
| Mô phỏng usability với năm hồ sơ sinh viên, sáu tác vụ mỗi hồ sơ. Ghi đáp án, thời gian, lỗi và think-aloud mô phỏng. | 21/30 lượt đạt. T4 đọc chênh lệch tỷ trọng và T6 nêu bước điều tra tiếp theo cùng đạt 2/5. T3 có một lượt tìm được số nhưng thiếu tên ngành. T5 có hai lượt đọc được chiều tập trung hơn nhưng giải thích hoặc ghi đơn vị chưa đúng. | Tách **hai cột số 2005/2024 và cột Δ** trong C04A/B, giải thích pp (I05–I06). Đưa **tên ngành và hai mốc tỷ trọng** lên tiêu đề C02A, ô trên phải (I03). Viết lại **tiêu đề và giải thích HHI** ở C05A, ô dưới phải (I08). Thêm **bước xem theo chương HS và kiểm tra rào cản** ở cuối trang (I09). |
| Mô phỏng Five-Second Test. Dùng ảnh cắt hai ô C04A/B trong 5 giây, sau đó hỏi về chủ đề, hai đối tác đứng đầu và tỷ trọng nguồn cung lớn nhất. | 4/5 nhận ra chủ đề, 2/5 nhớ đúng hai đối tác dẫn đầu, 3/5 nhớ đúng quy mô nguồn cung. Tiêu đề C04A V1 nhấn mức tăng của Trung Quốc, dễ lẫn với câu hỏi thị trường xuất khẩu dẫn đầu. | Nêu **Hoa Kỳ dẫn đầu XK** và **Trung Quốc dẫn đầu NK** ngay trên hai ô C04, xếp hàng theo tỷ trọng 2024 (I07). Rút gọn **tiêu đề đầu trang** để người xem thấy thông điệp tăng trưởng và tập trung trước các số chi tiết (I01). |
| Dò cách đọc thẻ KPI và đối chiếu số với dữ liệu nguồn | Thẻ cán cân V1 chỉ ghi +128.4 tỷ USD. Người đọc phải nhìn tiêu đề hoặc tự lấy xuất khẩu trừ nhập khẩu để xác nhận ý nghĩa. | Ghi **Xuất siêu (XK − NK)** ngay dưới số ở **thẻ KPI thứ ba** (I10). |
| Chạy lại V1 và V2 với cùng CSV, chạy kernel Jupyter, kiểm phần dựng hình và House Style | Mỗi bản đạt 15/15 đối chiếu. Bảy CSV xuất giống từng byte. V2 tạo ảnh inline, PNG/PDF. Hai nhãn C01A năm 2005 tách nhau trên renderer. Cả 14 test House Style đạt. | **Code V2** ở mục 3 trong notebook M5. **Ảnh và PDF** ở outputs/dashboard. Bằng chứng kiểm tra lại nằm trong thư mục after. |
| Kiểm thử kỹ thuật explorer T31 ở phía Python | Ba bộ lọc đổi được ảnh. Cell kiểm tra cuối trỏ tới đường dẫn T30 cũ. | I12 ghi đề xuất sửa đường dẫn trong notebook T31. Frontend Jupyter của T31 còn chờ kiểm tra. |

[Ảnh V1](before/dashboard_v1_preview.png) · [Ảnh V2](after/dashboard_v2_preview.png) · [Vị trí từng thay đổi trong code](verification.md#vị-trí-các-cải-tiến-trên-dashboard) · [Nhật ký đầy đủ](improvement_log.csv)

Các tỷ lệ usability và Five-Second Test ở trên thuộc **mô phỏng V1**. Việc kiểm lại V2 đã xác nhận thay đổi trên hình và số liệu. Tác động đến thời gian, tỷ lệ hoàn thành và insight cần đo với sinh viên thật. Peer review hiện có self-review và phiếu chờ nhóm khác phản hồi.

## Đưa vào báo cáo cuối kỳ

1. Dùng khảo sát dự án để nối yêu cầu Buổi 10 với bốn tầng Nested Model. Trình bày kết quả kỹ thuật M5 và T31 ở tầng triển khai.
2. Đưa bảng T1–T6 và hai ảnh C04A/B vào mục đánh giá. Ghi rõ nhãn **mô phỏng V1** bên cạnh mọi tỷ lệ, thời gian và lời think-aloud trong gói này.
3. Trích I04, I07 và I09 làm ví dụ xuyên suốt từ quan sát V1 đến quyết định V2. Đính kèm toàn bộ CSV và báo cáo kỹ thuật để truy xuất 11 thay đổi.
4. Thu thêm năm phiên thật với sinh viên ngoài nhóm, thực hiện FST thật, lấy CP4 chính thức và lưu phiếu trao đổi hai chiều khi việc này diễn ra. Đưa kết quả thật vào báo cáo cùng phiên bản, điều kiện xem và ngày đánh giá. Xác nhận với giảng viên nếu chỉ sử dụng được dữ liệu mô phỏng.

Checklist đề xuất dành cho gói tập dượt. Phiếu gửi và phiếu nhận được chuẩn bị trong repo, đang chờ nhóm thực hiện trao đổi.

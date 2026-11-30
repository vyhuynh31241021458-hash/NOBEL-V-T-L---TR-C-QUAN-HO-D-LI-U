# Khảo sát dự án và kiểm định theo mô hình lồng nhau

| Thành phần | Vai trò trong M10 |
| --- | --- |
| README, T07, T34 và T32 | Nguồn dữ liệu, khách hàng VietTrade Insight Unit, câu hỏi cơ cấu/phụ thuộc và quyết định chọn ba cặp để nghiên cứu, xúc tiến. |
| notebooks/m5_dashboard.ipynb và outputs/dashboard | Tổng quan Python với bốn KPI, C01A, C02A, C04A/B và C05A. PNG/PDF tĩnh dựa vào nhãn và chú giải. T16 Excel là bản công cụ thứ hai có ghi chú đối chiếu. |
| notebooks/02_core_charts.ipynb, notebooks/core_charts, outputs/core_charts và evidence/sketches | Bản đầy đủ và biến thể của biểu đồ lõi. C03 xếp hạng, C05B là CR5, C06/C07 kết nối khảo sát kệ. Bản phác thảo và ảnh xuất thể hiện quá trình phát triển. |
| notebooks/multivariate, notebooks/structure, notebooks/story, evidence/m8 | C08–C10 và phân cụm đối tác phục vụ phân tích sâu. T30/T31 khám phá theo chương, năm và chiều. T32 sàng lọc cặp. T33 kể chuyện thứ hạng. M8 đánh giá Globe/Matrix riêng. |
| data/baci/scripts → data/baci/data_clean → data/clean | BACI HS02 V202601. M5 lấy trade, section và partner. Kim ngạch là USD hiện hành. Tỷ trọng đối tác loại nhóm gộp, tổng kim ngạch giữ phạm vi rộng hơn. WDI và khảo sát kệ bổ trợ phần khác. |
| notebooks/house_style | Xanh XK, cam NK, nét liền/tròn và đứt/vuông, hoa văn và màu theo mã HS, font Bricolage Grotesque/Platypi. Có test tương phản, màu, font và định dạng. |

Luồng đọc bắt đầu ở KPI/C01 để hiểu quy mô và xu hướng, qua C02 để thấy vai trò nhóm ngành, rồi C04/C05 để xác định đối tác, mức tập trung và câu hỏi tiếp. C04A/B được chọn cho phép thử ấn tượng đầu vì kết nối với hai thị trường dẫn đầu trong Big Idea T34. M5 hỗ trợ cuộn/zoom qua trình xem. T31 chạy riêng trong Jupyter, có dropdown HS, range slider và toggle chiều. Ba hình cập nhật cùng bộ lọc, chú giải đối tác và chỉ số hiển thị trong ảnh. Các điểm trong hình ảnh widget không có tooltip dữ liệu riêng.

Data card ghi nhận kim ngạch xuất khẩu BACI của P03 cao hơn WDI 24.8% năm 2024. Phạm vi USD hiện hành và cách xử lý đối tác tổng hợp ảnh hưởng cách diễn giải quy mô và tỷ trọng. Dữ liệu thương mại gộp chỉ hỗ trợ sàng lọc bước đầu. T32 cần thêm bằng chứng về nhu cầu, thuế, tiêu chuẩn và chi phí ở thị trường đích. [Data card](../../data/data_cards.md) · [Cây câu hỏi T07](../../docs/appendix/t07_question_tree.md) · [Big Idea T34](../../docs/appendix/t34_big_idea_v1.md) · [Sàng lọc T32](../../docs/appendix/t32_market_selection.md)

## Kiểm định theo bốn tầng

| Tầng | Kiểm định | Kết quả và việc cần xác nhận |
| --- | --- | --- |
| Nghiệp vụ | Đối chiếu phạm vi M5 với T07/T34 và bước tiếp theo của người dùng. | Số quốc gia giúp đặt câu hỏi. Sàng lọc theo cặp cần T31/T32 và kiểm tra rào cản. I09 bổ sung bước chuyển. Người gần khách hàng cần xác nhận tính hữu ích. |
| Trừu tượng hóa dữ liệu và nhiệm vụ | Tra cứu, so theo năm, so chiều, diễn giải mức tập trung và tổng hợp. | Giữ USD danh nghĩa. Phân biệt % và pp, tập đối tác hợp lệ và sáu dòng hiển thị. Kiểm bằng bảng nguồn và tác vụ T1–T6. |
| Mã hóa và tương tác | Đọc trục, dấu mốc, chú giải, nhãn và thông điệp. | Kiểm tra ảnh, Five-Second Test mô phỏng và checklist. V1 có nhãn sát trục, thang C04 lệch, thuật ngữ HHI cần diễn giải. V2 được xem lại ở 1440 px. Cần phiên người thật để đo hiểu và thời gian. |
| Thuật toán và triển khai | Tái tạo số liệu và ảnh, kiểm callback T31. | M5 chạy các cell, khớp tham chiếu và CSV. Ba callback Python T31 chạy. Cell kiểm tra cuối có đường dẫn cũ, giao diện Jupyter chưa kiểm tra trực tiếp. |

Kiểm định triển khai xác nhận được phép tính. Cần bằng chứng ở tầng nghiệp vụ và mã hóa để xác nhận khách hàng có hiểu đúng và dùng được kết quả. [Tamara Munzner, A Nested Model for Visualization Design and Validation (2009)](https://www.cs.ubc.ca/labs/imager/tr/2009/NestedModel/)

## Lịch sử và chuẩn môn

7db8313 đưa M5 và tệp xuất vào Git, có cell REF. e2794c7 cập nhật dashboard, ảnh và workbook T16. Chọn trạng thái làm việc tại f91d5d1 cùng ảnh có sẵn làm V1 của M10. Big Idea v1 của T34 là phiên bản thông điệp, độc lập tên V1/V2 dashboard. Cây làm việc ban đầu có thay đổi T11 và xung đột 05_beyond_flat.ipynb. [Trạng thái trước chỉnh sửa](before/git.txt)

Đã tìm CP4/rubric theo tên tệp, nội dung tài liệu, cell notebook đọc được và tên commit. Chưa thấy bản chính thức trong snapshot. M10 dùng checklist đề xuất. M8 cung cấp mẫu lưu kết quả, với đối tượng và giao diện kiểm thử riêng.

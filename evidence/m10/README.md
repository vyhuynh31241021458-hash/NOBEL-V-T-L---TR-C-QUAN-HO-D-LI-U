# M10 · Đánh giá và cải thiện P03

Dashboard M5 tổng hợp thương mại hàng hóa Việt Nam 2005–2024. M10 rà soát dashboard tĩnh V1 theo checklist đồng đẳng P1–P8 và kiểm chứng 11 cải tiến trên V2. P03 đã điền nhận xét sơ bộ vào phiếu để nhóm phản biện xác nhận hoặc bổ sung.

| Đầu ra | Tệp |
| --- | --- |
| Đánh giá đồng đẳng | [Phiếu P1–P8 và các mục I01–I11](peer_review_incoming.md) · [Hướng dẫn gửi nhóm phản biện](peer_review_outgoing.md) |
| Bối cảnh và kiểm định lồng nhau | [Khảo sát dự án](project_assessment.md) |
| Nhật ký cải tiến | [improvement_log.csv](improvement_log.csv) · [Vị trí từng thay đổi](verification.md#vị-trí-các-cải-tiến-trên-dashboard) |
| Bằng chứng V1 và V2 | [Ảnh V1](before/dashboard_v1_preview.png) · [Ảnh V2](after/dashboard_v2_preview.png) · [Kiểm chứng kỹ thuật](verification.md) |
| Code và bản V2 | [Notebook M5](../../notebooks/m5_dashboard.ipynb) · [PNG](../../outputs/dashboard/dashboard_v2.png) · [PDF](../../outputs/dashboard/dashboard_v2.pdf) · [Script kiểm tra](verify.py) |

Ưu tiên I04 và I07 để người đọc so sánh đúng tỷ trọng và nhận diện đúng đối tác dẫn đầu ở C04A/B. Dùng I09 để chỉ rõ bước phân tích theo chương HS và kiểm tra rào cản trước khi sàng lọc thị trường.

Kiểm chứng kỹ thuật xác nhận 15/15 tham chiếu ở mỗi phiên bản và bảy bảng xuất giống từng byte. Nhật ký ghi thêm H01 từ lịch sử Git và I12 là đề xuất kỹ thuật riêng cho explorer T31.

Khi ghép báo cáo, trích phiếu P1–P8 và liên kết từng phát hiện V1 với thay đổi V2 bằng mã I01–I11. Khi nhận được phản hồi, ghi tên nhóm, ngày và phiên bản được đánh giá trên phiếu.

# T33 - Đối chiếu hoạt ảnh và biểu đồ tĩnh

## Phạm vi

Cả hai bản dùng xuất khẩu hàng hóa danh nghĩa của Việt Nam trong giai đoạn 2005–2024 từ `data/clean/partner_year.csv` (CEPII BACI HS2002 V202601). Chọn năm đối tác có tổng kim ngạch lớn nhất cả kỳ là Hoa Kỳ, Trung Quốc, Nhật Bản, Hàn Quốc và Đức. Mỗi năm xếp hạng trong đúng nhóm cố định này. Bản động dùng thanh ngang và thang **0–150 tỷ USD** cố định. Bản tĩnh dùng một ô cho mỗi đối tác, hạng 1 ở trên và mỗi điểm là một năm. Hai bản dùng cùng màu theo đối tác.

[Hoạt ảnh HTML](../../outputs/story/animation/T33_partner_rank_animation.html) - [Bản tĩnh PNG](../../outputs/story/animation/T33_partner_rank_static.png) - [Notebook](../../notebooks/story/T33_animation.ipynb)

## Quan sát đọc thử ngày 29/11/2026

Đây là lượt tự rà của người dựng. Mình đọc hình tĩnh và kiểm tra các khung trên Chrome, gồm thao tác chọn năm, phát từ 2020 và tạm dừng ở 2021. Chưa có người đọc độc lập và chưa đo thời gian đọc. Bảng ghi thao tác đã kiểm tra và điểm dễ đọc hoặc khó đọc quan sát được.

| Câu hỏi | Bản động HTML | Bản tĩnh | Đối chiếu |
| --- | --- | --- | --- |
| Trung Quốc đứng hạng mấy năm 2005 và 2024? | Chọn hai đầu thanh năm. Từng khung hiện số hạng cạnh tên đối tác. Người đọc cần nhớ khung trước để so với khung sau. | Hai điểm đầu và cuối hiện cùng lúc trong một ô. Có thể so trực tiếp với vạch hạng. | Hạng **3 → 2**. |
| Nhật Bản và Hàn Quốc đổi thứ tự khi nào? | Phát từ 2020. Hai thanh đổi chỗ ở khung 2021. Tạm dừng giữ nguyên khung 2021 để kiểm tên và số hạng. | Hai ô cho thấy hai đường bậc cùng đổi ngay sau vạch 2020. Vì trục chỉ ghi vài mốc, cần dò điểm kế tiếp để xác định chính xác là 2021. | Năm **2021**. Nhật Bản từ **3 → 4**, Hàn Quốc từ **4 → 3**. |
| Hoa Kỳ có giữ hạng 1 suốt giai đoạn không? | Mỗi khung chỉ cho biết một năm. Để kiểm đủ giai đoạn phải theo dõi cả lượt phát hoặc lần qua các mốc. | Cả 20 điểm nằm trên vạch hạng 1, nên đọc được ngay trong một ô. | Hoa Kỳ đứng hạng **1 ở cả 20 năm**, trong nhóm được chọn. |

Ở khung 2005, thang cố định làm các thanh khá ngắn vì kim ngạch thấp so với cuối kỳ. Nhãn số ở đầu thanh giúp đọc giá trị mà vẫn giữ được phép so chiều dài qua các năm. Kiểm tra trên Chrome cũng xác nhận chọn năm cập nhật đúng hạng và tạm dừng giữ nguyên năm.

## Chọn bản trình bày

Chọn **small multiples** làm hình chính nếu câu hỏi là *dò lại và so sánh thứ hạng qua cả giai đoạn*. Nó cho thấy đầu–cuối kỳ và các quãng giữ hạng trong một lần nhìn. Giữ **HTML** để minh họa cú đổi hạng Nhật Bản–Hàn Quốc và để xem kim ngạch cụ thể theo từng năm. Kết luận này dựa trên các thao tác trong bảng và quan sát của người dựng.

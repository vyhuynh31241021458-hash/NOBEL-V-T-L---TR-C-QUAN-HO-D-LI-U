# Kiểm chứng kỹ thuật M10 · V1 → V2

## Baseline

Snapshot trước sửa chứa notebook, PNG và PDF V1, Git HEAD, trạng thái cây làm việc và SHA-256 của ba CSV đầu vào cùng các bảng tool2 gốc. V1 là trạng thái M5 trong workspace tại f91d5d1. [Baseline](before/) · [Manifest](before/sha256.csv)

## Vị trí các cải tiến trên dashboard

Mở [ảnh V1](before/dashboard_v1_preview.png) và [ảnh V2](after/dashboard_v2_preview.png) để đối chiếu theo bảng. Cả 11 thay đổi nằm trong cell dựng hình ở mục 3 của [notebook M5](../../notebooks/m5_dashboard.ipynb). Cột cuối là đoạn cần tìm trong cell.

| Mã | Vị trí trên dashboard | Đã chỉnh | Đoạn code |
| --- | --- | --- | --- |
| I01 | Đầu trang, phía trên các thẻ KPI | Rút ngắn tiêu đề, đưa hai bội số tăng trưởng và hai tỷ trọng đối tác xuống phần tóm tắt. | TITLE và KEY |
| I02 | C01A, ô trên bên trái | Dời hai nhãn 37.5 và 39.7 năm 2005 lên khỏi trục và tách sang hai bên. | A · C01A |
| I03 | C02A, ô trên bên phải | Đưa tên Máy móc, thiết bị điện và mức 9.4% → 54.9% lên tiêu đề. | B · C02A |
| I04 | C04A và C04B, hai ô dưới bên trái và ở giữa | Dùng cùng thang tỷ trọng 0–50% cho hai ô. | share_max trong C, D · C04A/B |
| I05 | Cột Δ bên phải từng ô C04 | Tách chênh lệch thành cột riêng, thêm dấu +/− và giải thích pp dưới hình. | dumb, cột Δ (pp) |
| I06 | Hai cột số trước cột Δ ở từng ô C04 | Căn riêng số năm 2005 và 2024, dùng dấu tròn rỗng và vuông đặc để nối với điểm trên hình. | dumb, columns và ký hiệu năm |
| I07 | Tiêu đề và thứ tự hàng của hai ô C04 | Nêu Hoa Kỳ dẫn đầu XK, Trung Quốc dẫn đầu NK năm 2024. Xếp các đối tác hiển thị theo tỷ trọng năm 2024. | dumb, sort_values và hai lời gọi hàm |
| I08 | C05A, ô dưới bên phải | Nêu kết luận về mức tập trung trong tiêu đề. Giải thích HHI dưới hình. | E · C05A |
| I09 | Dòng cuối dưới cả dashboard | Chỉ rõ bước phân tích theo chương HS và kiểm tra rào cản thị trường, tham chiếu T31/T32. | fig.text chứa dòng Tổng quan cấp quốc gia |
| I10 | Thẻ KPI thứ ba ở đầu trang | Thêm chữ Xuất siêu và công thức XK − NK dưới số cán cân. | Hàng số liệu, balance_label |
| I11 | Dòng phương pháp dưới cả dashboard | Nêu cách chọn sáu đối tác hiển thị và tập đối tác dùng tính HHI. | fig.text chứa dòng Nguồn |

Chi tiết bằng chứng và kết quả cho từng mục nằm trong [improvement_log.csv](improvement_log.csv).

## Chạy và kiểm tra

Môi trường đã dùng Python 3.12.12, pandas 2.2.3, NumPy 2.3.5, Matplotlib 3.10.8 và ipywidgets 8.1.8 trên Windows. Từ gốc repo trong môi trường có dependencies của dự án, chạy:

```powershell
python -m pip install -r requirements.txt ipywidgets==8.1.8
python evidence/m10/verify.py
python -m unittest discover -s notebooks/house_style/tests
python evidence/m10/summarize.py
```

Script chạy lần lượt cả năm cell code M5 cho mỗi bản, dùng thư mục tạm cho PNG/PDF và bảng tool2, rồi sao chép PNG/PDF V2 vào outputs/dashboard. Agg render hình mà không mở cửa sổ. Để xem trong Jupyter, mở notebook M5 và chạy từ đầu.

| Kiểm tra thực tế | Kết quả |
| --- | --- |
| M5 · đối chiếu C01A/C01B, C02A, C04A/B, C05A | 15/15 chỉ tiêu mỗi bản, cùng tập phần HS và đối tác. |
| M5 V2 · chạy kernel Jupyter | nbclient chạy cả năm cell code, render ảnh inline và ghi PNG/PDF vào thư mục tạm. |
| M5 · so dữ liệu và phương pháp | 7 DataFrame giống chính xác, 7 CSV tái tạo giống từng byte giữa V1 và V2. V2 chỉ thay trình bày và tên đầu ra PNG/PDF. |
| M5 · kiểm tra vùng nhãn | Hai nhãn C01A năm 2005 nằm trên trục và không chồng theo renderer. C04A/B chung xlim và vạch chia, đúng thứ tự, dấu cột và giá trị hàng đầu. Đối tác dẫn đầu khớp với toàn bộ tập lọc 2024. |
| M5 · xem ảnh trước/sau ở 1440 px | Đọc được chú thích và các nhãn khi xem kích thước chuẩn. Chênh lệch pp nằm trong cột riêng. Nhãn và phần nguồn vẫn cần zoom khi trình bày trên màn hình hẹp. |
| House Style | 14/14 test hiện có chạy đạt. |
| T31 · kiểm ở phía Python | Chọn HS85, đổi chiều NK, đổi năm 2019–2024 đều tạo PNG mới. Có đủ 6 năm hợp lệ. 40 cặp năm–chiều khớp HHI/CR5 với T30. Đầu vào rỗng không sinh hình. |
| T31 · giới hạn kiểm tra | Script kiểm các cell dựng widget và callback, dùng bảng T30 ở vị trí thực tế. Cell kiểm tra cuối của notebook gốc dùng đường dẫn cũ (I12). Chưa xác nhận thao tác chuột và bộ lọc trên frontend Jupyter. |
| Tóm tắt mô phỏng | Script kiểm đủ 30 lượt người–tác vụ, 5 hồ sơ FST và mã nhật ký hợp lệ, rồi sinh hai bảng chỉ số. |

[Log chạy](after/technical.txt) · [Log House Style](after/house_style_tests.txt) · [Diff source notebook](after/code.diff) · [Preview V1](before/dashboard_v1_preview.png) · [Preview V2](after/dashboard_v2_preview.png)

Kết quả kỹ thuật xác nhận việc dựng hình, số liệu và các điều kiện kiểm tra ở trên. Tỷ lệ hoàn thành, thời gian và điểm insight của người dùng V2 còn chờ kiểm thử thực địa.

# T31 - Hướng dẫn dùng công cụ khám phá

## Mở notebook

1. Giải nén gói T31 vào thư mục gốc repo. Giữ các tệp T30 và House Style theo cấu trúc hiện có.
2. Mở `notebooks/story/T31_explorer.ipynb` bằng JupyterLab với kernel Python của repo. Trong môi trường đó, cài các gói từ `requirements.txt` hiện có của nhóm và bổ sung `ipywidgets` nếu cần:

   ```bash
   python -m pip install ipywidgets==8.1.8
   ```

3. Chạy từ đầu đến cell hiển thị điều khiển. Repo cần `notebooks/story/story_data.py`, `notebooks/house_style/house_style.py`, `data/baci/data_clean/partner_product_year.csv` và `data/clean/partner_year.csv`. Cell kiểm tra cuối dùng thêm `outputs/story/t30_validation.csv`.

## Sử dụng

- Chọn **Tất cả chương HS** hoặc chọn một chương theo mã hai chữ số.
- Kéo hai đầu thanh **Khoảng năm**. Khoảng năm bao gồm cả hai mốc. Hình cập nhật khi thả thanh.
- Bấm **Xuất khẩu** hoặc **Nhập khẩu**. Ba hình dùng cùng một bộ lọc, ghi chiều và phạm vi ở tiêu đề chung.
- Cột tỷ trọng chia thành các đối tác theo màu cố định T10 và nhóm **Khác**. HHI đo mức tập trung, có thang lý thuyết 0–10.000 điểm. CR5 là tỷ trọng của 5 đối tác lớn nhất, từ 0% đến 100%. Hai trục chỉ số tự co giãn theo phạm vi hiển thị.
- Khi một vài năm thiếu dữ liệu hoặc có tổng kim ngạch bằng 0, notebook liệt kê các năm đó và để trống trên hình. Nếu cả khoảng thiếu chỉ số, notebook hiện thông báo.

## Kiểm tra và ảnh minh họa

Chạy cell cuối để đối chiếu HHI và CR5 với T30, thử thay đổi ba điều khiển và xuất lại ảnh PNG. Hai ảnh minh họa tương ứng với tất cả chương xuất khẩu trong toàn kỳ và HS85 nhập khẩu giai đoạn 2019–2024.

Bản tương tác chạy trong Jupyter với kernel Python đang hoạt động. Ảnh PNG dùng để xem trước hoặc đưa vào báo cáo.

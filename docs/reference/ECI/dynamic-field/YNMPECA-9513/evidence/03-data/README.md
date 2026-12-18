# Dữ liệu kiểm thử tổng hợp

Mỗi lần tạo dữ liệu dùng thư mục riêng theo phiên bản. Ghi liên kết tới bộ dữ liệu do `test-data-generator` sinh ra.

| TC ID | TD ID | Môi trường | Input và ID thuộc lần chạy | Expected | Setup, verify, cleanup | Trạng thái |
|---|---|---|---|---|---|---|

Tách expected khỏi dữ liệu đưa vào hệ thống. Ghi rõ dữ liệu mới chuẩn bị, đã seed, đã xác minh hay đã dọn. Chỉ thay đổi dữ liệu theo phạm vi đã được xác nhận.

## Mẫu offline · chưa seed

TC_SYNC_001 không dùng ID. Các file sau chỉ kiểm số lượng. Cần xác minh định dạng ID và quyền trên build testing trước khi dùng.
- [TC_SYNC_002](TC_SYNC_002.txt) · 5000 ID duy nhất trong từng file
- [TC_SYNC_003](TC_SYNC_003.txt) · 5001 ID duy nhất trong từng file
- [TC_SYNC_004](TC_SYNC_004.txt) · 10000 ID duy nhất trong từng file
- [TC_SYNC_005](TC_SYNC_005.txt) · 10001 ID duy nhất trong từng file

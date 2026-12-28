# Bộ case chốt thiết kế 08-F01 — 09/11/2026

Bản dùng tiếp: TestCases_08-F01_Mobile_Price_WS_MS_FINAL.md/.csv/.json. Các bản55 và78 case là bản trước review.

- Tổng82 case,8 module; tất cả OPEN, chưa execute.
- Gộp027→008,030→036,056→002,058→009,068→039; không đổi ID các case còn lại.
- Thêm079 abnormal khi Detect sửa tuần;080 số tròn Shopee;081 tháng2;082 deadline weekly;083 Restricted Industries;084 thiếu giá niêm yết;085 giữ giá khi tính lại tuần do buff;086 snapshot list;087 ngưỡng giá trung bình100triệu.
- Dữ liệu và expected được xuống dòng mỗi ý. Fixture khó phân biệt đã sửa, đặc biệt021,031,032,040,044,067,072,077,078.
- 25 case có Need Confirm. Đây là chốt thiết kế theo nguồn hiện có, không phải BA/Dev đã chốt các xung đột hoặc test đã PASS. Phần chưa có oracle không được tự PASS.

## Sheet

Đã đồng bộ đủ82 case vào tab testcase ngày09/11/2026. Dòng2–83 chứa82 ID duy nhất; case bổ sung nằm ở dòng57–83. Đã đọc lại và đối chiếu toàn bộ15 cột với JSON bản chốt: không có ô sai khác. Module khớp OverView. Các cột execution: OPEN, Priority theo case, Functional/Performance, LAMTT; Actual Result/Bug ID trống.

Tab có thêm hàng đến91; các dòng84–91 trống. OverView description đã được cập nhật thành82 case. File 27 case chờ đồng bộ là bản trung gian đã hoàn thành và không còn cần nhập thủ công.

File backup trước chỉnh: Sheet_Backup_B2_P56_Before_Final_2026-11-09.json.

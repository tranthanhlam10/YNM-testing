# Ghi nhận bàn giao và review độc lập · Antigravity

- **Thời điểm bắt đầu**: 2026-12-16 14:50 ICT · nhận bàn giao từ Claude Code, thực hiện bước 3b (review độc lập bản v2) và kiểm điều kiện vào bước 5b.
- **File nhận (bản hiện hành từ HANDOFF)**: [01-test-plan-v2.md](../01-test-plan-v2.md), [02-test-cases-v2.md](../02-test-cases-v2.md), đối chiếu [sources.md](sources.md) (kèm [02-review.md](../review-01/02-review.md), [03-data/README.md](../03-data/README.md), [04-results-ui.md](../04-results-ui.md), [04-results.md](../04-results.md)).
- **ID case (5 case duy nhất, 1 module `Create Sync Request`)**: `TC_SYNC_001` (chỉ có `By Specific Product Id`), `TC_SYNC_002` (thường 5.000), `TC_SYNC_003` (thường 5.001), `TC_SYNC_004` (super system admin 10.000), `TC_SYNC_005` (super system admin 10.001).
- **Trần từng vai trò (khớp US-06-AC-07, BR-25, A1 chốt 07/12/2026)**:
  - User thường có quyền sync: **5.000** Product ID trên FE (`TC_SYNC_002`, `TC_SYNC_003`).
  - Super system admin: **10.000** Product ID trên FE (`TC_SYNC_004`, `TC_SYNC_005`).
  - SL-API không kiểm số lượng; không gửi request.
- **Tình trạng hai phát hiện cũ**:
  - **F1 (MINOR · TC 001–005)**: **Đã sửa** — cả 5 case trong `02-test-cases-v2.md` đã có nhãn ưu tiên và loại case (`[High] [Positive]`, `[High] [Edge]`), đồng thời tách rõ Pre-condition độc lập.
  - **F2 (MINOR · TP §6)**: **Đã sửa** — `01-test-plan-v2.md` §6 đã đổi tham chiếu sang đúng `TC_SYNC_003, TC_SYNC_005` và cập nhật đường dẫn sang bản v2/`review-01/`.
  - Kết luận 3b: thiết kế v2 **Đạt** trong phạm vi offline (lưu ý nhỏ: `TC_SYNC_005` có thể bổ sung vế "không có quá 10.000 ID hợp lệ" cho cân xứng với `TC_SYNC_003`, không chặn chạy).
- **Hạn chế**:
  - Chỉ review tài liệu offline, chưa chạy UI và không có kết luận PASS/FAIL cho sản phẩm (0/5 case chạy).
  - `sources.md` chưa nêu cách FE phản ứng khi vượt trần (chặn nhập, cắt hay báo lỗi), nên expected của `TC_SYNC_003`/`TC_SYNC_005` còn tổng quát.
  - Bộ dữ liệu `03-data/` mới kiểm số lượng offline; chưa xác minh định dạng Product ID (`SYN-...`) và hành vi nhập liệu trên build thật.
- **Kiểm điều kiện vào 5b và điều kiện tiếp tục**:
  - Bước 5b vẫn **⛔ BLOCKED** (mới đạt điều kiện review 3b; thiếu môi trường, tài khoản và xác minh định dạng ID).
  - Để tiếp tục: người dùng cấp URL/build testing hoặc staging, 2 tài khoản đúng vai trò (user thường có quyền sync, super system admin) và xác minh định dạng ID hợp lệ trên form; hỏi BA nếu phản ứng vượt trần thực tế khác kỳ vọng. Sau đó **Antigravity** chạy 5b (không gửi request), ghi `04-results-ui.md` + `evidence/screenshots/`, rồi **Claude Code** cập nhật `04-results.md` và kết luận bước 7.

# Tổng hợp kết quả kiểm thử

Trong lúc chạy song song, Codex ghi [backend](04-results-backend.md), Antigravity ghi [UI](04-results-ui.md). Người tổng hợp cập nhật file này khi nhận bàn giao.

**Phạm vi** · Offline, không có build hay môi trường. Codex đối soát 2026-12-16 14:52. Bộ TC: [TC_SYNC_001–005](02-test-cases-v2.md) theo [test plan v2](01-test-plan-v2.md). Nguồn: US-06-AC-07, BR-25, A1.

| Nhóm | Trong phạm vi | PASS | FAIL hoặc BUG | BLOCKED | NOT RUN | Chưa kết luận |
|---|---|---|---|---|---|---|
| Backend | 0 (➖ không áp dụng: trần nằm ở FE, không gửi request) | 0 | 0 | 0 | 0 | 0 |
| UI | 5 (TC_SYNC_001–005) | 0 | 0 | 5 | 0 | 0 |

Không có case nào chạy thật. Không có kết luận PASS hay lỗi sản phẩm. Không cộng trùng: mỗi TC chỉ thuộc tầng UI.

## Mức nghiệm thu

- **Đạt ở mức quy trình bàn giao offline**: yêu cầu (bước 1), test plan v2 (2), 5 test case v2 (3), review chéo (3b), test data đã chuẩn bị (4), kết quả 5a/5b/6 đã ghi lý do rõ ràng, HANDOFF nhất quán.
- **Chưa đạt ở mức sản phẩm**: 0/5 case đã chạy, chưa có bằng chứng. Chưa xác nhận hành vi `Select Data Set` và trần 5.000/10.000 trên form. Không đủ căn cứ kết luận sản phẩm đạt hay không đạt.
- Chưa đạt tiêu chí kết thúc của test plan (mục 5: 5/5 case đã chạy có bằng chứng).

## Việc cần xử lý

- **Chưa chạy**: TC_SYNC_001–005 (BLOCKED). Thiếu build/URL testing hoặc staging, phiên đăng nhập hai vai trò (user thường, super system admin), dữ liệu hợp lệ trên môi trường. Antigravity đã ghi [review độc lập](acceptance/antigravity.md). Cần xác minh định dạng ID trước khi chạy.
- **Câu hỏi còn mở**: cách FE phản ứng khi vượt trần (chặn nhập, cắt, báo lỗi). Expected TC_SYNC_003, TC_SYNC_005 hiện là "không chấp nhận ID vượt trần". Hỏi BA nếu thực tế lệch.
- **Dữ liệu**: [bộ dữ liệu](03-data/README.md) đã kiểm số lượng, chưa seed. Không có gì cần dọn.
- **Bug**: không có bug sản phẩm, không tạo Jira. F1/F2 là lỗi tài liệu đã sửa ở v2. Xem [05-bugs.md](05-bugs.md).

# Test plan

Bản nháp · [Yêu cầu](requirements-01/00-context.md) · [Câu hỏi](requirements-01/00-need-confirm.csv)

## 1. MỤC TIÊU & TỔNG QUAN (Introduction & Objective)

YNMPECA-9513 · Dynamic Field. Kiểm US-06-AC-07 (BR-25): popup `Create Sync Request` với mode `Sync Only Segmentation` chỉ cho chọn PI bằng `By Specific Product Id`, và trần số Product ID trên FE theo vai trò. Người dùng: user thường có quyền sync, super system admin.

## 2. PHẠM VI KIỂM THỬ (Scope of Testing)

- Trong phạm vi: danh sách `Select Data Set` của mode `Sync Only Segmentation`; trần 5.000 ID (user thường) và 10.000 ID (super system admin) trên form, kiểm tại trần và vượt 1.
- Ngoài phạm vi: SL-API không kiểm số lượng (A1), nên không áp trần này; không gửi request; hai mode đang chạy chỉ đối chiếu cách nhập, không kiểm lại đầy đủ.
- Lý do: nghiệm thu bàn giao offline, không có build live.

## 3. CHIẾN LƯỢC KIỂM THỬ (Test Strategy & Approach)

- R1 (US-06-AC-07): mở danh sách `Select Data Set`, kiểm chỉ có một lựa chọn.
- R2 (BR-25): kiểm biên theo vai trò, mỗi vai trò 2 case: đúng trần và trần + 1. Dữ liệu tổng hợp 5.000/5.001 và 10.000/10.001 ID, khác nhau về số lượng để tách nhánh vai trò.
- Cách kiểm: thủ công trên form, không bấm gửi. Bằng chứng: ảnh chụp form và bộ đếm/thông báo, lưu vào `evidence/screenshots/`.
- Hiện chỉ thiết kế case. Chưa thực thi.

## 4. MÔI TRƯỜNG KIỂM THỬ (Test Environment)

- Testing hoặc staging, chưa xác định build và URL. Cần bổ sung trước khi chạy.
- Quyền: một tài khoản user thường có quyền sync, một tài khoản super system admin (tài khoản kiểm thử, không ghi thông tin đăng nhập vào file).
- Dữ liệu: hai danh sách Product ID tổng hợp, định dạng hợp lệ, không trùng, không dùng dữ liệu khách hàng. Chuẩn bị ở bước 4.

## 5. TIÊU CHÍ ĐÁNH GIÁ (Entry & Exit Criteria)

- Bắt đầu: có build testing/staging, có 2 tài khoản đúng vai trò, có bộ ID tổng hợp, test case đã qua review chéo 3b.
- Kết thúc: 5/5 case TC_SYNC_001–005 đã chạy và có bằng chứng; mọi case lỗi có bug hoặc bản nháp; không còn case chưa chạy mà không có lý do.
- Căn cứ: US-06-AC-07, BR-25, A1 (chốt 07/12/2026).

## 6. RỦI RO & HƯỚNG GIẢI QUYẾT (Risks & Mitigations)

| Rủi ro | Tác động | Dấu hiệu | Cách xử lý | Owner |
|---|---|---|---|---|
| Nguồn không nêu cách FE phản ứng khi vượt trần (chặn nhập, cắt, báo lỗi) | Expected của TC_SYNC_003, TC_SYNC_005 chưa chính xác tuyệt đối | Hành vi thực tế khác diễn giải | Ghi nhận hành vi thực tế; hỏi BA nếu bị lệch kỳ vọng "không chấp nhận ID vượt trần" | Claude Code → BA |
| Chưa có build live | Không chạy được | Không có URL/tài khoản | Giữ case ở dạng thiết kế, chờ môi trường | Người dùng |
| Nhầm trần FE với SL-API | Kiểm sai phạm vi | Case gửi request | Không gửi request, chỉ kiểm form | Codex |
| Antigravity bị chặn xác minh Google | Review chéo 3b trễ | Không đăng nhập được | Chuyển 3b cho Codex | Codex |

## 7. TÀI LIỆU BÀN GIAO (Deliverables)

- [Test case](02-test-cases-v2.md) · gửi Codex làm review chéo 3b.
- [Yêu cầu](requirements-01/00-context.md) và [Câu hỏi](requirements-01/00-need-confirm.csv) · đầu vào từ bước 1.
- Sau 3b: [Review](review-01/02-review.md), [Phát hiện](review-01/02-findings.csv), [Coverage](review-01/02-coverage.csv).

# YNMPECA-9513 · Hồ sơ QC cho Report Synchronization

Ngày tổng hợp 18/12/2026. Phạm vi hồ sơ là **US-06-AC-07 và BR-25 của Dynamic Field**, cụ thể là cách chọn Product ID và giới hạn số ID trên form `Create Sync Request` khi chọn `Sync Only Segmentation`. Đây là bản lưu các artefact từ quy trình QC đã thực hiện ở repo `qc-engineer-skills`. [Danh sách file và SHA-256](evidence/MANIFEST.sha256) cho phép đối chiếu bản sao.

## Task yêu cầu gì

Người dùng có quyền tạo sync request chọn mode `Sync Only Segmentation`. Trong `Select Data Set`, lựa chọn PI là `By Specific Product Id`. Cách nhập Product ID giữ theo hai mode đang chạy. Mỗi request của user thường có trần **5.000 ID**. Trần **10.000 ID** cho `super system admin` là quy tắc hiện có của codebase được giữ lại theo quyết định A1 ngày 07/12/2026. Trần này được kiểm ở giao diện. Ghi chú kỹ thuật nêu SL-API không tự kiểm số lượng. [Trích nguồn BA và quyết định A1](evidence/acceptance/sources.md) · [BA docs trong repo](../dynamic-field-ba-docs.md) · [Dev docs trong repo](../dynamic-field-dev-docs.md).

Phạm vi kiểm thử đã chốt là **quan sát form, không gửi sync request**. Bộ case kiểm một lựa chọn dataset, trần đúng bằng giới hạn và vượt giới hạn một ID cho hai vai trò. Đây là một phần của Dynamic Field, không phải kết luận cho toàn bộ tính năng hay luồng đồng bộ backend. [Requirement review](evidence/requirements-01/00-context.md) · [Test plan v2](evidence/01-test-plan-v2.md).

## Trạng thái tổng thể

| Hạng mục | Kết quả | Bằng chứng |
|---|---|---|
| Requirement và thiết kế | 1 AC đã rà, 5 biến thể được thiết kế và review, 2 lỗi tài liệu F1/F2 đã sửa trong v2 | [Coverage](evidence/review-01/02-coverage.csv) · [Findings](evidence/review-01/02-findings.csv) · [Review](evidence/review-01/02-review.md) |
| Dữ liệu | 4 file ID tổng hợp có 5.000, 5.001, 10.000 và 10.001 ID duy nhất trong từng file, chưa seed và chưa xác minh ứng dụng chấp nhận định dạng | [Hướng dẫn fixture](evidence/03-data/README.md) |
| UI | **0 PASS · 0 FAIL · 5 BLOCKED**. Chưa có run, ảnh, trace hoặc log sản phẩm | [Kết quả UI](evidence/04-results-ui.md) · [Báo cáo v2](evidence/04-results-v2.md) |
| Backend | Không thuộc phạm vi 5 case FE này | [Báo cáo v2](evidence/04-results-v2.md) |
| Bug Jira | Không tạo bug sản phẩm do chưa chạy thực tế | [Nhật ký bug](evidence/05-bugs.md) |

Quy trình bàn giao offline giữa Codex, Claude Code và Antigravity đã được nghiệm thu. **Chưa nghiệm thu sản phẩm** vì chưa có build hoặc phiên đăng nhập để chạy UI. [Biên bản nghiệm thu](evidence/PHASE-2-ACCEPTANCE.md) · [HANDOFF](evidence/HANDOFF.md).

## Bằng chứng theo từng case

Các expected dưới đây lấy từ [TC v2](evidence/02-test-cases-v2.md). File dữ liệu chứng minh **số lượng và tính duy nhất trong file**. Nó chưa chứng minh Product ID hợp lệ trên môi trường. Trạng thái BLOCKED lấy từ [kết quả UI](evidence/04-results-ui.md). Không có screenshot hoặc actual UI cho case nào.

| Case | Mục đích và expected | Artefact đã có | Trạng thái và bằng chứng thực thi |
|---|---|---|---|
| **TC_SYNC_001** | User thường mở `Create Sync Request`, chọn `Sync Only Segmentation`. `Select Data Set` chỉ có `By Specific Product Id`. | [TC v2](evidence/02-test-cases-v2.md) · [Coverage](evidence/review-01/02-coverage.csv). Không cần file ID. | **BLOCKED**. Chưa có URL/build và phiên user có quyền sync. Chưa quan sát danh sách trên UI. |
| **TC_SYNC_002** | User thường nhập đúng **5.000** ID. Form nhận đủ và không báo vượt trần. | [Fixture 5.000 ID](evidence/03-data/TC_SYNC_002.txt) · [TC v2](evidence/02-test-cases-v2.md). | **BLOCKED**. Chưa có build, phiên user và xác nhận định dạng ID. Chưa có actual hoặc screenshot. |
| **TC_SYNC_003** | User thường nhập **5.001** ID. Form không chấp nhận ID vượt trần, bằng cách chặn, báo lỗi hoặc không cho gửi. Không có request hợp lệ chứa trên 5.000 ID. | [Fixture 5.001 ID](evidence/03-data/TC_SYNC_003.txt) · [TC v2](evidence/02-test-cases-v2.md). | **BLOCKED**. Chưa có actual UI. Cách FE phản ứng cụ thể khi vượt trần cần đối chiếu với build và hỏi BA nếu khác expected tổng quát. |
| **TC_SYNC_004** | `Super system admin` nhập đúng **10.000** ID. Form nhận đủ và không báo vượt trần. | [Fixture 10.000 ID](evidence/03-data/TC_SYNC_004.txt) · [A1](evidence/acceptance/sources.md) · [TC v2](evidence/02-test-cases-v2.md). | **BLOCKED**. Chưa có build, phiên super system admin và xác nhận định dạng ID. |
| **TC_SYNC_005** | `Super system admin` nhập **10.001** ID. Form không chấp nhận ID vượt trần, bằng cách chặn, báo lỗi hoặc không cho gửi. | [Fixture 10.001 ID](evidence/03-data/TC_SYNC_005.txt) · [A1](evidence/acceptance/sources.md) · [TC v2](evidence/02-test-cases-v2.md). | **BLOCKED**. Chưa có actual UI. Cách FE phản ứng cụ thể cần được kiểm trên build. |

## Cách tiếp tục và thu thập evidence

1. Xác nhận URL/build trên testing hoặc staging, một phiên user thường có quyền tạo sync request và một phiên `super system admin`. Kiểm định dạng Product ID hợp lệ trên chính môi trường đó. File `SYN-...` hiện là dữ liệu tổng hợp để kiểm số lượng.
2. Chạy riêng `TC_SYNC_001` đến `005` theo [TC v2](evidence/02-test-cases-v2.md). Mỗi lượt ghi build, môi trường, role, thời điểm, run ID, expected, actual và trạng thái. Lưu ảnh hoặc trace tại đúng bước quan sát, liên kết vào [bảng kết quả UI](evidence/04-results-ui.md) hoặc bản kết quả tiếp theo trong workspace thực thi.
3. Giữ kết quả cũ khi retest. Nếu thấy sai khác, phân biệt bug sản phẩm với câu hỏi expected. Kiểm tra bug trùng và chuẩn bị bản nháp trước khi ghi Jira.
4. Sau khi đủ evidence cho cả 5 case, cập nhật báo cáo tổng hợp và HANDOFF ở workspace đang chạy. Đối chiếu lại số PASS, FAIL, BLOCKED và kết luận release. Hồ sơ này là bản chụp tại thời điểm tổng hợp.

## Nguồn và giới hạn

Các file trong `evidence/` là bản sao của artefact ticket `YNMPECA-9513` ở repo `qc-engineer-skills`. Chúng lưu thiết kế, review, fixture và báo cáo offline. [BA docs](../dynamic-field-ba-docs.md) và [Dev docs](../dynamic-field-dev-docs.md) cung cấp ngữ cảnh rộng hơn. Nếu tài liệu nguồn hoặc build thay đổi, kiểm lại rule A1, `US-06-AC-07`, các TC và expected trước khi thực thi. Không dùng số liệu từ benchmark model làm evidence kiểm thử sản phẩm.

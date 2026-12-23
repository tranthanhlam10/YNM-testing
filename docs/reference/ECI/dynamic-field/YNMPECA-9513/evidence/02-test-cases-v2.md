# Test cases

**Nguồn đang dùng** · Bảng bên dưới (không dùng Sheet). Căn cứ: US-06-AC-07, BR-25, A1.

**Module** · Dynamic Field · Create Sync Request

| TEST CASE ID | MODULE/FEATURE | TEST NAME | PRE-CONDITION | TEST STEPS | TEST DATA | EXPECTED RESULT |
|---|---|---|---|---|---|---|
| TC_SYNC_001 | Create Sync Request | [High] [Positive] Mode Sync Only Segmentation chỉ có By Specific Product Id | Đăng nhập user thường có quyền sync trên testing/staging | 1. Mở popup `Create Sync Request`<br>2. Chọn `Sync Only Segmentation`<br>3. Mở danh sách `Select Data Set` | Không cần | `Select Data Set` chỉ có `By Specific Product Id`, không có lựa chọn khác |
| TC_SYNC_002 | Create Sync Request | [High] [Edge] User thường nhập đúng trần 5.000 Product ID | User thường có quyền sync; chọn `Sync Only Segmentation` và `By Specific Product Id` | 1. Nhập danh sách 5.000 Product ID<br>2. Quan sát form, không gửi request | 5.000 ID tổng hợp, hợp lệ, không trùng (vd: `SYN-000001` đến `SYN-005000`) | Form nhận đủ 5.000 ID, không báo vượt giới hạn |
| TC_SYNC_003 | Create Sync Request | [High] [Edge] User thường nhập vượt trần 1 ID (5.001) | User thường có quyền sync, Sync Only Segmentation, By Specific Product Id | 1. Nhập danh sách 5.001 Product ID<br>2. Quan sát form, không gửi request | 5.001 ID tổng hợp (`SYN-000001` đến `SYN-005001`) | Form không chấp nhận ID thứ 5.001 (chặn, báo lỗi hoặc không cho gửi); không có quá 5.000 ID hợp lệ cho một request |
| TC_SYNC_004 | Create Sync Request | [High] [Edge] Super system admin nhập đúng trần 10.000 Product ID | Đăng nhập super system admin trên testing/staging; chọn `Sync Only Segmentation` và `By Specific Product Id` | 1. Nhập danh sách 10.000 Product ID<br>2. Quan sát form, không gửi request | 10.000 ID tổng hợp, hợp lệ, không trùng (`SYN-000001` đến `SYN-010000`) | Form nhận đủ 10.000 ID, không báo vượt giới hạn |
| TC_SYNC_005 | Create Sync Request | [High] [Edge] Super system admin nhập vượt trần 1 ID (10.001) | Super system admin, Sync Only Segmentation, By Specific Product Id | 1. Nhập danh sách 10.001 Product ID<br>2. Quan sát form, không gửi request | 10.001 ID tổng hợp (`SYN-000001` đến `SYN-010001`) | Form không chấp nhận ID thứ 10.001 (chặn, báo lỗi hoặc không cho gửi) |

Ghi kết quả thực thi ở [phần kết quả](04-results.md). Chuyển bản đã soạn sang [review](review-01/02-review.md).

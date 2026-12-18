/Users/tranthanhlam/product-ai-docs/EcomHeat/specs/07-dynamic-field/business-specs/07-F01-dynamic-field-product-management.md 1425 1433
**US-06-AC-07** · Cách chọn PI không đổi *(BR-25)*

```gherkin
Given user đang mở popup `Create Sync Request`
When user chọn `Sync Only Segmentation`
Then `Select Data Set` chỉ có `By Specific Product Id`
And user nhập danh sách Product ID như với 2 mode đang chạy
And mỗi request nhận tối đa 5,000 Product ID, như với 2 mode đang chạy
```
/Users/tranthanhlam/product-ai-docs/EcomHeat/specs/07-dynamic-field/technical-specs/_code-vs-business-gaps.md 39 39
| A1 | Giữ trần FE: **5.000** Product ID, super system admin **10.000**. SL-API không kiểm số lượng (câu 1) | BR-25, US-06-AC-07 — **đã sửa** ở FRD 1.4 (01/12/2026): trần 5.000. Trần 10.000 của super system admin là luật hiện có của codebase, giữ nguyên, FRD không cần nêu (chốt 07/12/2026) |
Phạm vi nghiệm thu bàn giao offline. Chỉ kiểm cách chọn Product ID trên form và trần theo hai vai trò. Không có build live. Không gửi request.

# QA Test Reports

Thư mục này lưu trữ các báo cáo thực thi kiểm thử (Test Execution Reports), báo cáo tổng kết theo đợt kiểm thử (Sprint/Release Audit Reports), và các bảng tóm tắt kết quả kiểm thử định kỳ.

## Quy ước đặt tên file
- Báo cáo chạy test theo ticket: `report_<ticket-id>_<YYYY-MM-DD>.md`
- Báo cáo audit dữ liệu: `audit_report_<platform>_<YYYY-MM-DD>.md`
- Báo cáo tổng kết đợt test: `summary_report_<milestone>_<YYYY-MM-DD>.md`

## Nội dung tiêu chuẩn của một báo cáo
1. **Thông tin chung**: Ticket ID, Người thực hiện, Ngày chạy, Môi trường (Local / Staging / K8s).
2. **Phạm vi kiểm thử**: Các luồng, API, Queue hoặc Platform được test.
3. **Kết quả tổng quan**: Số case Pass / Fail / Blocked / Skipped.
4. **Chi tiết Bug / Issue**: Danh sách bug tìm thấy kèm link Jira.
5. **Đánh giá & Khuyến nghị**: Đạt chất lượng release / Cần hotfix.


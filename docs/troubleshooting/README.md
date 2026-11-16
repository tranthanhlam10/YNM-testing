# Troubleshooting Guide

Thư mục lưu trữ các bài viết hướng dẫn xử lý sự cố thường gặp trong quá trình vận hành và kiểm thử các luồng crawl.

## Các sự cố thường gặp
- **RabbitMQ**:
  - Lỗi ECONNREFUSED hoặc xác thực thất bại.
  - Queue bị nghẽn (Unacknowledged message tăng cao).
  - Message bị kẹt trong Dead Letter Exchange (DLX).
- **Solr**:
  - Solr query timeout khi fetch batch lớn.
  - Schema mismatch khi query trường dữ liệu mới.
- **Loader / Crawler**:
  - Token expired hoặc proxy bị ban.
  - Redis deduplication set chặn message hợp lệ.
  - Pod loader không pick cycle tiếp theo.


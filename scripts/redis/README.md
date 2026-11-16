# Redis Testing Scripts

Thư mục chứa các script hỗ trợ thao tác và kiểm tra Redis trong quá trình test:
- Kiểm tra danh sách key chống trùng (`deduplication Set`) của Loader/Crawler.
- Flush hoặc xóa key test theo pattern (ví dụ: `identity:*`, `token:*`).
- Kiểm tra TTL và giá trị cache của proxy, tokens.


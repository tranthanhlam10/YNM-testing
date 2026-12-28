# Architecture & Schema Documentation

Thư mục lưu trữ tài liệu kiến trúc luồng dữ liệu và danh sách schema của các collection/core chính trong hệ thống.

## Tài liệu hiện có

- [schemas.md](schemas.md) — Danh sách đầy đủ các field của 7 collection/core chính: `mentions`, `topic` (Solr), `identity`, `instagram_post`, `youtube_posts`, `article_post`, `product_items` (ECI).

## Đề xuất bổ sung thêm sau này

- `crawler_pipeline_overview.md`: Sơ đồ luồng tổng thể Solr → Loader → RabbitMQ → Builder → Crawler → Pusher.
- `loader_specifications.md` / `builder_specifications.md` / `pusher_specifications.md`: Đặc tả chi tiết từng tầng dịch vụ.

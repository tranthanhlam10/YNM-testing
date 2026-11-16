# Architecture & Data Flow Documentation

Thư mục lưu trữ các tài liệu kiến trúc, sơ đồ luồng dữ liệu, lifecycle của message và các dịch vụ trong pipeline crawler.

## Các tài liệu chính
- `crawler_pipeline_overview.md`: Luồng tổng thể từ Solr -> Loader Service -> RabbitMQ -> Builder Service -> Crawler Worker -> Pusher Service.
- `loader_specifications.md`: Cơ chế query nguồn từ Solr, batch chunk, deduplication Redis Set và publish message.
- `builder_specifications.md`: Cơ chế consume message từ Loader queue, chuẩn bị request payload và dispatch cho Crawler.
- `pusher_specifications.md`: Cơ chế thu thập dữ liệu crawl, chuẩn hóa định dạng, enrich language/metric và đẩy tiếp vào storage.


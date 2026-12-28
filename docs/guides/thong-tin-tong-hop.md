# Thông tin tổng hợp — Mục lục tra cứu nhanh

Toàn bộ nội dung trước đây trong file này đã được tách thành các tài liệu chuyên đề rõ ràng (giữ nguyên toàn bộ câu query, lệnh vận hành, schema và tài khoản test; chỉ ẩn các JWT/OAuth token đã hết hạn) để dễ tìm kiếm và bảo trì:

| Nhu cầu tra cứu | Tài liệu chuyên đề | Nội dung chính |
| --- | --- | --- |
| **Query & test ECI / EcomHeat** | [ECI Queries Cheatsheet](../cheatsheets/eci-queries.md) | SQL Model/Brand/Manufacturer/Groups, Solr JSON Facets (Sold/GMV), Solr Atomic Updates, tạo shard `product_item_weekly`, MongoDB Compass regex/Brand Extraction, API metric Production |
| **Vận hành Social Crawler, K8s, Redis, Mongo, BigQuery, Newman** | [Social Crawler & Ops Cheatsheet](../cheatsheets/social-crawler-ops.md) | `kubectl` & `tsh` login Staging, copy bài viết Solr → Topic (`sl-testing`/`sl-staging`), SQL `monitor_keywords_v2` & `tokens`, Solr `fq` sentiment/noisy, `mongosh`, `redis-cli`, BigQuery CLI + Postman, Newman song song, `/etc/resolv.conf`, tài khoản Social Suite |
| **Chuỗi `shards=` Solr mẫu** | [Shard Lists Cheatsheet](../cheatsheets/shard-lists.md) | Các chuỗi shard dựng sẵn (2024 – 2026) để copy nhanh |
| **Đối chiếu Schema các collection/core** | [Tổng hợp Schema](../architecture/schemas.md) | `mentions`, `topic`, `identity`, `instagram_post`, `youtube_posts`, `article_post`, `product_items` |

## Tài liệu hướng dẫn khác trong `docs/guides/`

- [Template log bug & Timeline](template-log-bug.md)
- [Automation QC Guideline](automation-qc-guideline.md)
- [Tổng quan luồng Log Bug Jira (V2 — mới nhất)](TONG-QUAN-LUONG-LOG-BUG-JIRA-V2.md)
- [Tổng quan luồng Log Bug Jira (V1 — tham khảo cũ)](TONG-QUAN-LUONG-LOG-BUG-JIRA.md)
- [Phân tích Jira Skill](jira-skill-analysis.md)

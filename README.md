# YNM Testing Workspace

Workspace tổng hợp toàn bộ kiến thức nghiệp vụ, tài liệu kiểm thử, cheatsheet vận hành, QA artifacts và script hỗ trợ công việc QC/QA tại công ty.

## Cấu trúc thư mục

| Thư mục | Nội dung chính | Mục lục |
| --- | --- | --- |
| `docs/` | Cheatsheets vận hành (ECI, K8s, Redis, Mongo, Solr, BigQuery, Newman), Schema, Guides, Postman và ghi chú theo 11 platform/domain | [docs/README.md](docs/README.md) |
| `qa/` | Toàn bộ Test Plan, Test Case, Test Data (seed SQL), Analysis/Review, Prompt Templates (`codex`, `gemini`, `mapping`, `sdet`) và QA Skills | [qa/README.md](qa/README.md) |
| `scripts/` | Script vận hành Node.js/Python: RabbitMQ (get/filter/push/purge), verification JSON, helpers (proxy/token/shard/URL), utilities & Solr | [scripts/README.md](scripts/README.md) |
| `tools/` | Tool & skill độc lập có source code và unit test riêng (Jira bug generator/reviewer, skill log bug) | [tools/README.md](tools/README.md) |
| `tests/` | Unit test tự động có thể chạy độc lập (`npm test`) | — |
| `fixtures/` | Dữ liệu mẫu nhỏ được quản lý bằng Git | — |
| `config/` | Kubeconfig mẫu đã loại bỏ thông tin nhạy cảm | — |
| `playground/` | Code luyện tập thuật toán / thử nghiệm cá nhân | — |
| `reports/` & `logs/` | Output kết quả và log chạy script local (gitignored) | — |

> **Thư mục dữ liệu cục bộ (không đưa vào Git & giữ nguyên):** `Data_get_from_rabbitMQ_by_scripts/` và `TestData/`.

## Tra cứu nhanh thường dùng

- **Query ECI (MySQL / Solr Facets / Mongo / Atomic Update):** [docs/cheatsheets/eci-queries.md](docs/cheatsheets/eci-queries.md)
- **Lệnh K8s, Teleport (`tsh`), Copy Data Solr→Topic, Redis, Mongo, Newman:** [docs/cheatsheets/social-crawler-ops.md](docs/cheatsheets/social-crawler-ops.md)
- **Chuỗi Shard Solr mẫu:** [docs/cheatsheets/shard-lists.md](docs/cheatsheets/shard-lists.md)
- **Schema các collection/core (`mentions`, `topic`, `identity`, `product_items`, ...):** [docs/architecture/schemas.md](docs/architecture/schemas.md)
- **Template Log Bug & Timeline:** [docs/guides/template-log-bug.md](docs/guides/template-log-bug.md) | [Luồng Log Bug Jira V2](docs/guides/TONG-QUAN-LUONG-LOG-BUG-JIRA-V2.md)
- **Mục lục toàn bộ ghi chú theo Platform/Domain:** [docs/reference/README.md](docs/reference/README.md)

## Lệnh kiểm tra nhanh

```bash
npm install
npm test
npm run typecheck
```

## Quy ước thêm nội dung mới

- Ghi chú task mới theo platform/domain → đặt vào `docs/reference/<Domain>/`.
- Câu lệnh / query dùng lặp lại nhiều lần → bổ sung vào `docs/cheatsheets/`.
- Test plan / test case / analysis mới → đặt theo thư mục feature trong `qa/test_plans/`, `qa/test_cases/`, hoặc `qa/analysis/`.
- Script mới → đặt đúng nhóm trong `scripts/<system>/`; kiểm tra kỹ constant cấu hình đầu file trước khi chạy (nhất là thao tác push/purge RabbitMQ).
- Không commit credential thật, JWT token còn hạn, service account hay dữ liệu get dung lượng lớn.

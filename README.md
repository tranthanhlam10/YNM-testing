# YNM Testing Workspace

Workspace này tập hợp script hỗ trợ QA, tài liệu nghiệp vụ, test artifact và các tool dùng trong quy trình kiểm thử.

## Cấu trúc

| Thư mục | Nội dung |
| --- | --- |
| `qa/` | Test plan, test case, test reports, checklists, môi trường, analysis, template và skill phục vụ QA |
| `docs/` | Tài liệu kiến trúc pipeline, troubleshooting, cheatsheet, tham khảo platform và hướng dẫn dùng chung |
| `scripts/` | Script vận hành theo nhóm RabbitMQ, verification, helper, utility, Solr, clickhouse, redis, k8s và generators |
| `tests/` | Test tự động có thể chạy độc lập |
| `tools/` | Tool/skill độc lập có source code và test riêng (Jira logger, review bugs, AI skills) |
| `fixtures/` | Dữ liệu mẫu nhỏ được quản lý bằng Git |
| `reports/` | Output kết quả sinh ra từ các script verification / audit |
| `logs/` | File log tạm thời sinh ra trong quá trình chạy script local (đã gitignore) |
| `config/` | Cấu hình mẫu đã được loại bỏ thông tin nhạy cảm |
| `playground/` | Code học tập hoặc thử nghiệm, không thuộc luồng vận hành |

Hai thư mục `TestData/` và `Data_get_from_rabbitMQ_by_scripts/` chứa dữ liệu cục bộ hoặc output dung lượng lớn nên không được đưa vào Git.

## Bắt đầu nhanh

```bash
npm install
npm test
npm run typecheck
```

Các script vận hành thường chứa tham số môi trường hoặc đường dẫn input ngay trong file. Hãy kiểm tra cấu hình ở đầu script trước khi chạy, đặc biệt với các thao tác RabbitMQ có thể push hoặc purge message.

## Quy ước thêm nội dung

- Script mới được đặt theo hệ thống mà nó thao tác, không đặt trực tiếp ở root.
- Dữ liệu mẫu ổn định và nhỏ đặt trong `fixtures/`; dữ liệu chạy thực tế đặt trong thư mục đã được ignore.
- Test plan/test case mới đặt dưới `qa/` theo feature hoặc ticket.
- Tài liệu nghiệp vụ đặt dưới `docs/reference/<platform>/`.
- Không commit credential, service account, log, cache hay output sinh ra khi chạy script.

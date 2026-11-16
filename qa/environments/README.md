# QA Environments & Infrastructure Mapping

Thư mục lưu trữ tài liệu về thông tin cấu hình, kết nối, mapping pod và các cụm môi trường test (Dev, Testing, Staging, Pre-prod).

## Quy định an toàn
> **LƯU Ý:** Không commit thông tin nhạy cảm (passwords, private tokens, service account keys thật) vào Git. Mọi thông tin cấu hình nhạy cảm phải được redact hoặc đặt trong file cấu hình local được gitignore.

## Cấu trúc tài liệu môi trường
- `testing_cluster.md`: Thông tin về Kubernetes namespace, deployments, configmaps và Redis/RabbitMQ của môi trường testing.
- `staging_cluster.md`: Thông tin cụm Staging và các Pod pipeline liên quan.
- `port_forward_guide.md`: Hướng dẫn mở port kết nối RabbitMQ, Solr, Redis từ K8s về máy local.


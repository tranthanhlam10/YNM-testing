# Scripts (`scripts/`)

Tập hợp các script vận hành (Node.js / Python) hỗ trợ lấy dữ liệu, kiểm chứng luồng crawler và tiện ích QA.

> **Lưu ý an toàn:** Các script chủ yếu chạy trực tiếp và thường chứa hằng số môi trường, queue hoặc đường dẫn file ngay ở đầu file. Luôn kiểm tra cấu hình trước khi chạy — đặc biệt với các script **push** hoặc **purge** RabbitMQ.

## Phân nhóm thư mục

| Thư mục | Số file | Chức năng chính |
| --- | ---: | --- |
| `rabbitmq/` | 21 | Lấy message từ queue (`GetMessageRabbitMQ*.js`, bản mới thường dùng: `GetMessageRabbitMQ_enhance2_jsonOnly_new.js`, `GetMessageRabbitMQ_enhance8_new.js`, `GetMessageRabbitMQ_enhance8_log.js`), lọc JSON (`FilterResultAfterGetMesssage.js`, `filterJsonFile.js`), push message (`pushMessageToQueue*.js`, `pushMessageToRabbitMQ*.js`), purge queue (`purgeMessage.js`), lấy identity Threads (`getThreadsIden.js`) |
| `verification/` | 5 | Đối chiếu dữ liệu JSON cho Loader (`verifyLoadersByReadJsonFile.js`), Mentions (`verifyMentionsByReadJsonFile*.js`) và Post/Comment/Reply (`verifyPostCommentReplyByReadJsonFile*.js`) |
| `helpers/` | 13 | Kiểm tra ảnh (`checkLegitImage*.py`), kiểm tra & insert proxy/token (`checkProxy.js`, `insertProxy.js`, `insertToken.js`), sinh chuỗi shard (`createShards.js`), fake data (`datafaker.js`), detect ngôn ngữ (`detectLanguage*.js`), parse link sang UUID (`parseLinkToUUID.js`), validate URL (`validateURL.js`) |
| `utilities/` | 18 | Tiện ích chuyển đổi ID (`IdScript/*`, `id_covert_news.js`, `id_engage*.js`), regex kiểm tra link/title/Facebook URL (`Regex/*`), sinh dữ liệu giá Tiki (`generate_tiki_price_records.js`), tính công thức & shard |
| `solr/` | 1 | Truy vấn dữ liệu Solr `product_item_monthly` (`QuerySolr_product_item_monthly.js`) |
| `clickhouse/`, `generators/`, `k8s/`, `redis/` | 4 | Thư mục khung sẵn sàng để bổ sung script chuyên biệt sau này |

## Đường dẫn dữ liệu mặc định

Nhiều script đọc/ghi trực tiếp vào `Data_get_from_rabbitMQ_by_scripts/` hoặc `TestData/` (2 thư mục đã được gitignore). Giữ nguyên vị trí các thư mục này để tránh gãy đường dẫn chạy.

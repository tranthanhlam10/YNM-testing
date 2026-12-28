# QA Artifacts (`qa/`)

Thư mục tập trung toàn bộ tài liệu thiết kế kiểm thử, test case, seed data, phân tích/review, prompt templates và QA skills (đã hợp nhất với thư mục `Ai_Agents/` trước đây).

## Cấu trúc

| Thư mục | Nội dung |
| --- | --- |
| `test_plans/local/` | Test Plan theo từng feature/ticket: `03-F01_label_validation`, `04-F03_crisis_content_monitoring`, `auto_refill_token_renew_proxies`, `eci_ch_valid_sold_selection`, `eci_clickhouse_fill_missing_date`, `eci_clickhouse_product_item_histories`, `eci_crawl_pi_detail_priority`, `eci_dynamic_field_segmentation`, `eci_mobile_price_ws_ms`, `eci_shop_mall`, `eci_shopee_pi_voucher_seller_api`, `eci_weekly_solr_sync`, `lock_industry_sync`, `product_tracking_title_change`, `x_crawling_from_reply`, `x_special_cases_article_space_broadcast`, `ynmpdp_6024_refactor_token_management`, `youtube_post_crawler` |
| `test_plans/testing/` | Scope retest / hướng dẫn QA trên môi trường testing (`auto_refill_token_renew_proxies`, `ynmpeca_9240_improve_co_official_mall`) |
| `test_cases/` | Bộ Test Cases (`.md`, `.csv`, `.json`) & data mapping theo feature: `auto_refill_token_renew_proxies`, `data_mapping`, `eci_clickhouse_fill_missing_date`, `eci_clickhouse_product_item_histories`, `eci_mobile_price_ws_ms`, `eci_weekly_solr_sync`, `lock_industry_sync`, `move_Youtube_from_old_2_new_source`, `pantip_crawl`, `x_crawling_from_reply`, `x_special_cases_article_space_broadcast` |
| `test_data/` | Seed SQL & runbook dữ liệu kiểm thử (`eci_clickhouse_fill_missing_date`) |
| `analysis/` | Báo cáo review Test Plan / Test Case, re-audit dữ liệu, phân tích BA vs Dev: `04-F05_crisis_negative_level`, `automation-crawler-pipeline`, `general`, `topic_types`, `ynmpdp_5679`, `ynmpeca_9280`, `ynmpeca_9513_dynamic_field`, `ynmshgysg_1169`, `ynmshgysg_829`, `eci_clickhouse_integration_2026-08-24.md` |
| `templates/` | Prompt mẫu chia theo nhóm: `codex/` (30 file), `gemini/` (16 file), `mapping/` (1 file), `sdet/` (`Câu prompt về SDET.md`) |
| `skills/` | Định nghĩa skill QA (`test-ui`, `write-test-cases`, `write-test-plan`, `template_build_skills_gen_test_data.md`) |
| `checklists/`, `environments/`, `reports/`, `config/` | Khung checklist, cấu hình môi trường, báo cáo thực thi và `test_conf.py` |

## Quy ước

- Đặt tài liệu mới theo thư mục feature/ticket thay vì để rời ở thư mục gốc.
- Tài liệu review/audit đặt trong `analysis/<ticket_or_feature>/`, không đặt chung với prompt trong `templates/`.
- Khi gắn ảnh minh họa (ví dụ YNMPECA-9513), ưu tiên dùng đường dẫn tương đối trỏ về nguồn ảnh duy nhất thay vì copy nhân bản.

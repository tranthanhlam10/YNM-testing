# Task tính lại WS và MS của anh Minh dựa theo giá Variant


## Scope

Cần phải tính toán lại giá WS và MS dựa theo giá variant

Trước luồng Detect Invalid và Calculate Report, dev có chạy thêm 1 luồng tính toán toán MobilePriceOverride


-> Nhiệm vụ của Job này là cập nhật lại các records ở clickhouse (Chỉ cần quan tâm 2 bảng là variant_item_histories và product_item_histories)



Integration/data integrity: truy vết PI list → variant history → history được job xử lý → Detect/WS/MS → Solr/Slack. Kiểm version mới nhất khi đọc ClickHouse ReplacingMergeTree; không đếm mọi version là các ngày/variant riêng.


Reliability/recovery: dry run, chạy thật, chạy lại, retry sau khi pod chết, dữ liệu variant về muộn và lịch sử đã khóa; kiểm không bỏ sót/trùng/đổi giá web gốc (nếu cách lưu được BA chấp nhận).





## Luồng chạy:


https://k8s.ynm.local/#/cronjob/crawler-testing/cronjob-eca-mobile-price-override-job-testing?namespace=crawler-testing



## Giải thích theo cách hiểu của QC


Input:

- Phải vào bản job xóa tiến trình chạy trước 

- Hiện tại phải query vào product_item_vouchers để xác định PI nào cần tính toán (PIs đó phải có is_crawling_active = 1)

- Sau đó, tìm kiếm những PIs ở eci.variant_item_histories_distributed và eci.product_item_histories_distributed (id.product_item_vouchers=product_items_id.variant_item_histories_distributed = product_items_id.product_item_histories_distributed)


[cronjob-eca-ws-ms-calculate-pi-histories-testing](https://k8s.ynm.local/#/cronjob/crawler-testing/cronjob-eca-ws-ms-calculate-pi-histories-testing?namespace=crawler-testing)


[cronjob-eca-detect-invalid-job-testing](https://k8s.ynm.local/#/cronjob/crawler-testing/cronjob-eca-detect-invalid-job-testing?namespace=crawler-testing&q=detect-invalid)


Thay vì bạn chạy trên airflow, thì các 






| Case | Nội dung cần chạy lại |
|---|---|
| **001** | PI ngoài list: so baseline trước/sau deploy | -> DONE
| **005** | Re-add xác định first valid từ `created_date` mới |
| **013** | Original thiếu/0 và discount cắt đúng precision | -> DONE
| **014** | Đồng giá min/max; rerun giữ lựa chọn đã lưu | -> DONE
| **023** | Cả kỳ NONE hoặc sold=0 không tạo PIW/PIM | -> DONE
| **025** | Giá kỳ và các average không làm tròn thêm | -> DONE
| **032** | Bổ sung **R7**: sold=0 không bật sold anomaly, rule giá vẫn xét | -> DONE
| **044** | Round giá ngày, cắt GMV từng ngày rồi cộng kỳ | -> DONE
| **059** | Original web và cắt discount trước average | -> DONE
| **078** | PIM loại NONE, tổng GMV và giá kỳ không round | 
| **084** | Original **NULL/0** bị loại khỏi average |
| **085** | Detect tính lại tuần sau khi PI inactive |
| **088** | Inactive trước MS: dùng web từ `*_old`, giữ history |
| **104** | Bổ sung **R13**: loại PI có `created_date` sau cuối kỳ |
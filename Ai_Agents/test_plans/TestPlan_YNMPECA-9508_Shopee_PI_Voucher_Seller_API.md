# TEST PLAN — YNMPECA-9508 · Shopee PI Voucher qua Seller API

| Thuộc tính | Giá trị |
|---|---|
| Dự án | ECI Operation · Shopee Việt Nam |
| Ngày lập | 03/12/2026 |
| Trạng thái | Draft để BA/Dev/QA review các `Need Confirm` ở mục 3.5 |
| Task | [YNMPECA-9508](https://jira.younetco.com/browse/YNMPECA-9508), subtask [Testing 9524](https://jira.younetco.com/browse/YNMPECA-9524), [Testcases 9525](https://jira.younetco.com/browse/YNMPECA-9525) |
| Nguồn kỹ thuật nền | [Luồng crawling-loader hiện có](</Users/tranthanhlam/Downloads/docs 2/eca/services/crawling-loader/flows/product-item-vouchers/03-data-flow.md>), [rule chọn PI](</Users/tranthanhlam/Downloads/docs 2/eca/services/crawling-loader/flows/product-item-vouchers/04-business-logic.md>), [luồng data-pusher](</Users/tranthanhlam/Downloads/docs 2/eca/services/data-pusher/flows/product-item-vouchers/03-data-flow.md>) |
| Nguồn đối chiếu | [Test plan 9432](/Users/tranthanhlam/YNM-testing/Ai_Agents/test_plans/TestPlan_08-F01_Mobile_Price_WS_MS.md) và kết quả test đã trao đổi về `PI_VOUCHER`/`PI_VARIATION`; chỉ dùng để đánh giá tác động, không dùng làm AC của 9508 |

**Quy ước:** PI = product item. `PI_VOUCHER` và `PI_VARIATION` là hai giá trị `crawler_type` trong nguồn PI của crawler; chúng là **hai luồng crawl**, không phải hai bảng MySQL riêng. “Queue suffix” là giá trị cấu hình loader; “queue thực” là tên RabbitMQ sau khi áp prefix. Các đường dẫn tài liệu service là mô tả luồng cũ, cần kiểm lại với build của task 9508.

## 1. MỤC TIÊU & TỔNG QUAN (Introduction & Objective)

Luồng Shopee crawl `PI_VOUCHER` hiện thường gặp CAPTCHA; trong khi `PI_VARIATION` vẫn crawl được. Task 9508 tách việc lấy PI thành hai luồng: **loader mới chỉ đưa `PI_VOUCHER` tới crawler dùng tài khoản gọi Seller API trên web**, còn **loader cũ chỉ đưa `PI_VARIATION` tới crawler hiện tại**. Mục tiêu kiểm thử là voucher crawl được qua đường mới, variation không bị ảnh hưởng, và không có PI bị gửi sai/đúp/mất ở ranh giới hai luồng. Nguồn: mô tả Jira 9508.

Luồng cần quan sát:

`eca_crawler.product_item_vouchers` (hai `crawler_type`) → loader mới/cũ lọc PI → RabbitMQ queue tương ứng → crawler Seller API hoặc crawler variation hiện tại → kết quả crawl và nơi lưu downstream **[Need Confirm]**.

Trong context task 9432, MySQL `product_item_vouchers` cũng là đầu vào xác định PI được tính Mobile Price, còn giá variant đến từ lịch sử `PI_VARIATION`. Vì vậy kiểm regression hai luồng và khả năng tạo dữ liệu đầu vào là cần thiết; **không coi việc tính lại WS/MS toàn kỳ là yêu cầu của task 9508** nếu không có AC bổ sung.

## 2. PHẠM VI KIỂM THỬ (Scope of Testing)

### 2.1 In-Scope

| Thành phần | Phạm vi cần kiểm |
|---|---|
| PI selection | Hai loader trên Shopee/VN chọn đúng `crawler_type`; kiểm active, đúng nguồn/country, đến hạn crawl, cursor, Redis chống gửi trùng và queue capacity theo luồng loader nền hiện có. |
| Routing/message | Loader mới đưa voucher vào queue Seller API; loader cũ chỉ đưa variation vào queue cũ. Kiểm ID, `crawler_type`, platform/domain, `createdBy`/context và các field mà consumer cần, trên message thực. |
| Seller API crawler | Consumer nhận voucher, gọi web Seller API bằng tài khoản đã cấu hình, tạo kết quả crawl thành công; quan sát lỗi CAPTCHA, auth, rate limit/network và cơ chế retry theo contract Dev cần bổ sung. |
| Dữ liệu sau crawl | Kiểm response/parser/pusher và nơi lưu cuối khi contract được Dev chỉ rõ. Kiểm dữ liệu voucher không bị gán nhầm thành variant; trạng thái, `next_crawl_time`, lỗi và số lần retry theo quy tắc đã chốt. |
| Vận hành | Ba deployment testing nêu trong Jira, health endpoint, metrics endpoint, queue type `quorum`, khả năng tiếp tục sau restart/failure có kiểm soát. |
| Regression | Luồng `PI_VARIATION` cũ vẫn nhận và xử lý PI variation; một smoke downstream xác nhận input variant cho task 9432 vẫn có nếu môi trường hỗ trợ. |

### 2.2 Out-of-Scope

- Thuật toán tính giá Mobile Override và công thức WS/MS của task 9432: task 9508 không mô tả thay đổi công thức. Chỉ smoke liên kết đầu vào khi cần.
- Thiết kế UI hoặc app Seller Center: Jira chỉ yêu cầu crawler/backend và health/metrics, không nêu thay đổi UI.
- Các sàn Lazada/TikTok, Shopee domain ngoài Việt Nam: cấu hình và deployment Jira đang chỉ Shopee/VN.
- Đánh giá hiệu năng quy mô lớn hoặc bảo đảm “không bao giờ CAPTCHA”: Jira không có SLA/tỷ lệ thành công định lượng. Ghi số liệu quan sát được thay vì đặt ngưỡng mới.

## 3. CHIẾN LƯỢC KIỂM THỬ (Test Strategy & Approach)

### 3.1 Thứ tự thực thi và oracle

1. **Config/deployment:** chụp image digest và env không chứa secret của loader mới, loader cũ, Seller API crawler. Xác nhận enable/context/filter/queue theo Jira; giữ các deployment dùng chung không bị QA sửa ngoài lượt test.
2. **Selection/routing:** seed PI QA riêng trong **bảng MySQL testing chung**, không lập bảng mới; precheck ID trước seed. Đặt PI đến hạn crawl, active, Shopee/VN. Quan sát loader log, message RabbitMQ và Redis/cursor; xác nhận đúng **một** đường nhận từng `crawler_type`.
3. **Consumer/data:** với voucher QA, đối chiếu message trước crawler, log request/response đã che credential, output/parser và bản ghi downstream theo contract Dev. Với variation QA, kiểm luồng cũ vẫn xử lý và dữ liệu variant về nơi cũ.
4. **Failure/recovery:** thử lỗi tài khoản/API và restart trong môi trường kiểm soát; đối chiếu trạng thái ack/requeue/dead-letter, retry, không mất hoặc ghi đúp dữ liệu. Chỉ chốt expected sau khi Dev cung cấp contract lỗi.
5. **Cleanup:** lưu snapshot/log và message ID; xóa đúng PI/message/result QA thuộc case, kiểm queue/Redis/DB về trạng thái trước chạy. Không xóa cursor, account, queue hoặc dữ liệu PI của người khác.

### 3.2 Ma trận dữ liệu tối thiểu

Mỗi dòng dùng **PI ID riêng** để có thể chạy độc lập và cleanup rõ ownership. Tên ID cụ thể chọn sau khi precheck testing; bảng dưới là điều kiện logic, không phải script seed.

| Nhóm | `crawler_type` / điều kiện | Oracle tại loader và queue |
|---|---|---|
| A · Voucher hợp lệ | `PI_VOUCHER`, active, Shopee/VN, `next_crawl_time` đến hạn, chưa có trong Redis | Loader mới gửi một message vào queue Seller API; loader cũ không gửi. |
| B · Variation hợp lệ | `PI_VARIATION`, cùng điều kiện | Loader cũ gửi vào queue variation; loader mới không gửi. |
| C · Không đủ điều kiện | Mỗi biến thể: inactive, chưa đến hạn, sai `country_code`, sai `source_id` | Không vào queue của loader đang kiểm. Kiểm từng lý do bằng PI riêng để tránh mơ hồ. |
| D · Trùng/áp lực queue | Voucher đã có Redis score; queue tới ngưỡng `MAX_MSG_IN_QUEUE=100` theo config Jira | Không gửi đúp; khi queue có chỗ, loader tiếp tục theo hành vi đã xác minh. Không làm đầy queue dùng chung bằng data hàng loạt nếu không có vùng test cô lập. |
| E · Consumer lỗi | Voucher hợp lệ nhưng Seller API trả lỗi auth/CAPTCHA/rate limit/network | Message và trạng thái lỗi được xử lý đúng contract retry/dead-letter **[Need Confirm]**; không báo crawl thành công giả. |

### 3.3 Kiểm queue và message

Jira đặt `PRODUCT_ITEM_VOUCHERS_CRAWLING_LOADER_OUTPUT_QUEUE=product_item_voucher_seller_crawling` ở loader và `ECA_QUEUE_SHOPEE_PRODUCT_ITEM_MOBILE_CRAWLING=eca_shopee_product_item_voucher_seller_crawling` ở crawler. Tài liệu loader nền cho biết tên queue thực được ghép prefix/platform/domain. **Oracle là producer và consumer cùng trỏ một queue RabbitMQ thực**, không chỉ hai chuỗi env nhìn tương tự; kiểm qua deployment env đã resolve, queue detail, message publish/consume và consumer count.

Với một PI QA, lưu message trước consumer (hoặc queue mirror/test sink được Dev chỉ định), đối chiếu `id`, `social_id`, `source_id=shopee.vn`, `platform=shopee`, `domain=vn`, `crawler_type`, `category`, `createdBy`/`created_by`, `next_crawl_time` và link với row MySQL. Các field exact khác theo schema hiện hành, không tự bịa expected từ message mẫu cũ. Không publish trực tiếp vào queue để thay thế bài test loader khi đang kiểm routing.

### 3.4 Tín hiệu PASS/FAIL tại từng chặng

| Chặng | PASS khi có bằng chứng | Không đủ để kết luận |
|---|---|---|
| Loader mới/cũ | PI A/B được chọn đúng bộ lọc, PI C bị loại đúng lý do; chỉ một queue có message theo ID. | Pod `Running` hoặc log “load 1” nhưng không thấy PI ID/queue. |
| Seller crawler | Voucher A được consume, có response hợp lệ và output đã map đúng; lỗi E không bị đánh dấu success. | Health 200 nhưng chưa thấy message được xử lý. |
| Persistence | Bản ghi/result đúng PI, đúng giá trị và đúng thời điểm crawl; trạng thái/lịch crawl theo contract. | Chỉ thấy raw response mà không biết đã lưu ở đâu. |
| Regression variation | B vẫn qua loader/crawler cũ và variant history tiếp tục cập nhật. | Chỉ thấy voucher A thành công. |

### 3.5 Điểm phải chốt trước khi sign-off end to end

1. **[Giả định - Assumption] (Need Confirm) — output contract:** Seller API response được parser nào xử lý, ghi vào queue/bảng/collection nào, field nào là bắt buộc? **Owner: Dev 9508.** Thiếu thông tin này thì chỉ chấm được routing/consumer, chưa chấm dữ liệu crawl cuối.
2. **[Giả định - Assumption] (Need Confirm) — account và lỗi:** Tài khoản test, chính sách refresh/đổi account, retry/backoff, ack/dead-letter cho 401/403/CAPTCHA/429/timeout? **Owner: Dev/ECI Operation.** Ảnh hưởng test failure và recovery.
3. **[Giả định - Assumption] (Need Confirm) — queue thực:** Prefix của loader mới tạo ra chính xác `eca_shopee_product_item_voucher_seller_crawling` hay tên khác? Queue `quorum` được khai báo/tạo ở đâu? **Owner: Dev/DevOps.** Nếu producer/consumer khác queue, end to end không chạy.
4. **[Giả định - Assumption] (Need Confirm) — AC business:** Tiêu chí thành công của voucher là đủ field/độ mới nào, và có yêu cầu giữ tương đương dữ liệu crawl cũ không? **Owner: BA/Dev.** Cần để so output và quyết định release.
5. **[Giả định - Assumption] (Need Confirm) — contract quan sát:** Endpoint/metric name của health và metrics, log correlation ID hoặc cách liên kết một PI qua ba service? **Owner: Dev/DevOps.** Cần cho evidence và kiểm failure.

## 4. MÔI TRƯỜNG KIỂM THỬ (Test Environment)

| Thành phần | Cấu hình/điểm kiểm có nguồn |
|---|---|
| Namespace | K8s `crawler-testing` theo Jira 9508. |
| Loader mới | `shopee-pi-voucher-ynm-cl-eca-crawling-loader-service-testing`; enable=true, context=`ProductItemVouchersSellerCrawlingLoader`, extra filter `PI_VOUCHER`, queue suffix `product_item_voucher_seller_crawling`, queue type `quorum`, batch size 1, delay 60 giây, max message 100 (Jira). |
| Loader cũ | `shopee-ynm-cl-eca-crawling-loader-service-testing`; extra filter `PI_VARIATION` (Jira). |
| Seller API crawler | `eci-testing-crawler-shopee-pi-vouchers-seller-api`; queue input trong Jira là `eca_shopee_product_item_voucher_seller_crawling`; script `shopeeCrawlPIVoucherUsingSocketIO_UsingAgent.js`, delay trước request 90.000 ms; health/metrics và subdomain `vn-shopee-pi-vouchers-seller-api-testing.ynm.local`. |
| Store/observability | MySQL `eca_crawler.product_item_vouchers` làm nguồn PI; RabbitMQ queue/message; Redis cache/cursor loader theo tài liệu luồng nền; log/metrics của ba deployment. Store đích của kết quả Seller API **Need Confirm**. |
| Quyền và data | Quyền đọc config/log/queue, quyền seed và cleanup PI QA theo ID, tài khoản Seller API test do owner cung cấp; không ghi credential vào test artifact. Cần biết queue/Redis dùng chung hay cô lập trước khi test capacity/recovery. |

Trước khi execute, chụp config/image thực tế vì tài liệu cũ và Jira có thể khác runtime. `MAX_MSG_IN_QUEUE=100`, batch 1, chờ 60 giây và delay request 90 giây là **config Jira**, không phải SLA thời gian đáp ứng. Không suy ra fail khi một PI chưa xuất hiện ngay trong vài giây.

## 5. TIÊU CHÍ ĐÁNH GIÁ (Entry & Exit Criteria)

### Entry

- Ba deployment testing đã lên đúng build và env nêu ở Jira; loader cũ/new filter không chồng lấn; producer/consumer xác nhận cùng queue thực.
- Có PI QA với ID riêng cho A/B/C, dữ liệu active/due/country/source được snapshot; Redis và queue không đang giữ ID đó từ lần trước.
- Có tài khoản Seller API testing hoạt động, quyền xem log/queue/DB và nơi lưu output; contract output/retry tối thiểu tại mục 3.5 được Dev cung cấp cho các case liên quan.
- Không có Job/crawler khác đang xử lý các PI QA này; có cách quan sát message và cleanup không ảnh hưởng PI khác.

### Exit / đề xuất QA cho sign-off

- Các nhóm A–C và success path của Seller crawler đều có evidence từ selection → queue → consumer → output; regression variation đạt. Các nhóm D/E hoàn tất theo contract Dev đã xác nhận.
- Không còn defect chặn luồng voucher hoặc làm variation đi sai/mất dữ liệu. Defect còn lại được ghi severity, impact và được owner chấp nhận trước release; không tự xem task `Testing` hay pod khỏe là PASS.
- Đã đối chiếu result với output contract, ghi rõ case nào `PASS`/`FAIL`/`BLOCKED`, lưu log/message/result và kiểm cleanup PI QA. BA/Dev/QA sign-off các `Need Confirm` ảnh hưởng release.

## 6. RỦI RO & HƯỚNG GIẢI QUYẾT (Risks & Mitigations)

| Rủi ro | Dấu hiệu/tác động | Giảm thiểu và owner |
|---|---|---|
| Queue producer/consumer không khớp sau prefix | Loader log publish nhưng crawler không consume; voucher backlog tăng | So tên queue thực, binding, consumer count và một message ID đầu cuối trước test rộng. Dev/DevOps. |
| Filter sai hoặc hai loader cùng lấy voucher | Voucher crawl trùng, variation biến mất hoặc đi sai đường | Ma trận A/B/C với ID riêng; đối chiếu MySQL → hai queue → logs, kiểm không có message cross-route. Dev/QA. |
| Redis/cursor/queue từ test cũ che mất PI | PI đủ điều kiện nhưng không publish, dễ kết luận sai về filter | Precheck score/cursor/queue; dùng ID mới, snapshot và cleanup đúng ownership, không reset Redis/queue chung. QA/DevOps. |
| Seller account bị CAPTCHA/khóa/429 | Không có output dù routing đúng; có thể gây retry storm hoặc thất thoát message | Account test và failure contract; quan sát status, retry/dead-letter/metrics, giới hạn thử lỗi trên môi trường kiểm soát. Dev/ECI Operation. |
| Response Seller API khác schema cũ | Crawl thành công nhưng dữ liệu voucher sai hoặc không được lưu | Chốt mapping/output contract, so field với response nguồn và store đích; regression một PI voucher có dữ liệu rõ. Dev/QA. |
| Delay 60/90 giây và queue quorum gây đánh giá quá sớm | QA báo fail khi message còn chờ xử lý | Timestamp cho từng chặng, deadline theo config thực tế và trạng thái queue/consumer; không dùng timeout tùy tiện. QA. |

## 7. TÀI LIỆU BÀN GIAO (Deliverables)

- Test plan này, kèm danh sách `Need Confirm` đã chốt hoặc còn mở.
- Test cases và data tối thiểu theo nhóm A–E, ID độc lập và cleanup script theo đúng store đã xác nhận; link testcase nằm ở [subtask 9525](https://jira.younetco.com/browse/YNMPECA-9525).
- Evidence theo từng PI: snapshot MySQL/config, message queue, log loader/crawler, response đã che secret, store output, health/metrics và kết quả regression.
- Bug report nếu lệch oracle; test summary/sign-off nêu tỷ lệ thực thi, lỗi còn mở và giới hạn bằng chứng.

**Trạng thái kế hoạch:** đủ để bắt đầu kiểm routing và deployment. Kết luận end to end cần Dev/BA chốt các điểm 3.5, nhất là output contract và retry/account behavior.

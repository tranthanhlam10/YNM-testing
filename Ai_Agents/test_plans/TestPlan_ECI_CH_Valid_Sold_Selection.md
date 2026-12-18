# TEST PLAN — ECI ClickHouse Pusher · Chọn sold hợp lệ

| Thuộc tính | Thông tin |
|---|---|
| Ngày lập | 15/12/2026 |
| Trạng thái | Draft để BA/Dev/QA review; chưa sign-off rule ngưỡng 1.000 |
| Task | Chưa được cung cấp Jira cho thay đổi này; dùng feature key `ECI_CH_Valid_Sold_Selection` để đặt tên artifact, không suy ra task 9432/9508 |
| Nguồn Dev | [Wiki Product Item Histories To Clickhouse](https://wiki.younetco.com/pages/viewpage.action?pageId=330399843), version 7; diff version 6 → 7 |
| Nguồn BA/AC | Chưa có AC riêng được cung cấp; Wiki là tài liệu Dev, chưa thay thế quyết định BA cho điểm mâu thuẫn |
| Build đã review | `ynmedia/ynm-cl-eca-data-pusher-service:1.14.0-a.17`; digest `sha256:d8534ba42283269d641fc4413dbfcbc970a852d95a4cefb8b7829bd08c8a5305` |
| Evidence | [Report đối chiếu](/Users/tranthanhlam/Documents/Codex/2026-11-10/l-1-ba-v-1-tester/outputs/clickhouse-pusher-sold-review-20261215/report.md), [Wiki snapshot](/Users/tranthanhlam/Documents/Codex/2026-11-10/l-1-ba-v-1-tester/outputs/clickhouse-pusher-sold-review-20261215/wiki-v7.md), [processor live](/Users/tranthanhlam/Documents/Codex/2026-11-10/l-1-ba-v-1-tester/outputs/clickhouse-pusher-sold-review-20261215/processor-live.js:368) |

## 1. MỤC TIÊU & TỔNG QUAN (Introduction & Objective)

Pusher nhận số bán tích lũy của PI, đọc lịch sử gần nhất từ Redis hoặc ClickHouse, chọn số bán phù hợp rồi nối với lần crawl trước. Thay đổi đang xét bổ sung ngưỡng 1.000 khi quyết định dùng số bán toàn cục thay cho số bán vừa crawl bị giảm. Nếu chọn sai, `total_sold` và mốc `last_total_sold` có thể sai, ảnh hưởng các bước tính số bán ngày và báo cáo sau đó.

Mục tiêu QA: xác định đúng **số nào được chọn**, hai nhánh lịch sử cho kết quả nhất quán, liên kết đúng thời gian và ghi đúng DB/cache; không dùng kết quả khớp code để tự kết luận đúng business.

Luồng chính: RabbitMQ → map input → phân nhóm invalid/zero/abnormal/normal → đọc Redis → nếu miss thì đọc ClickHouse → loại record không mới hơn lịch sử → chọn sold hợp lệ → nối chuỗi → ghi ClickHouse/cập nhật Redis → sự kiện title nếu có.

Thuật ngữ: sold mới = giá trị vừa nhận; sold cũ = `total_sold` trong lịch sử được chọn; global = `global_total_sold` của message. Đây là **số bán tích lũy**, không mặc định là số bán trong ngày.

## 2. PHẠM VI KIỂM THỬ (Scope of Testing)

### In-Scope

- Rule ngưỡng, quan hệ sold mới/cũ, validation global và mapping input trong `ProductItemHistoryProcessor`.
- Cache hit; cache miss + DB hit; không có lịch sử; lịch sử không đủ field hoặc timestamp không hợp lệ theo contract cần chốt.
- Shopee Việt Nam, ưu tiên `PI_BY_SHOP` với sold không tròn để đi vào Normal. Kiểm đối chứng Shopee `PI_VOUCHER`, sold tròn, zero và invalid để chứng minh đúng phân nhánh.
- Platform khác: xác minh phạm vi rule, chỉ chấm business khi BA/Dev chốt có áp dụng ngoài Shopee.
- Tích hợp từ queue pusher đến lịch sử ClickHouse và Redis; nhiều message cùng PI, đến muộn, trùng, khác PI và lỗi ghi/retry có liên quan đến tính nhất quán.
- Hồi quy title và các field giá/identity không bị thay đổi ngoài mapping đã xác minh.

### Out-of-Scope

- Crawl thật, Seller API, sinh variation, loader nguồn MySQL: đầu vào case này bắt đầu tại message gửi pusher, không cần seed `product_item_vouchers`.
- Chạy Mobile Override, Detect Invalid, Calculate WS/MS hoặc Airflow: chưa có yêu cầu đổi các job này. Không dùng test plan này để sign-off GMV/PIW/PIM/UI/export.
- Migration/backfill dữ liệu lịch sử, benchmark hiệu năng hoặc kiểm security diện rộng: chưa có requirement tương ứng. Nếu release yêu cầu sửa dữ liệu cũ, phải bổ sung scope và oracle trước execute.

## 3. CHIẾN LƯỢC KIỂM THỬ (Test Strategy & Approach)

### 3.1 Oracle và điểm khác nhau phải chốt

| Nguồn | Điều kiện dùng global |
|---|---|
| Wiki v7 | `1000 < sold_mới < sold_cũ`, cho cả lịch sử Redis và ClickHouse |
| Build a.17 quan sát được | `sold_cũ >= 1000` và `sold_mới < sold_cũ`, global không null/NaN/âm |

Code kiểm **sold cũ**, Wiki kiểm **sold mới**; điều kiện biên cũng khác `>=` và `>`. Kết quả ở cột build chỉ là baseline kỹ thuật. Sau khi chốt rule, cập nhật expected theo quyết định có nguồn, không chỉnh để khớp actual.

| Rule | Căn cứ đã có | Cách kiểm |
|---|---|---|
| R01 Mapping | Config live ưu tiên input `sold`; null/undefined mới fallback `total_sold`. Global map cùng tên `global_total_sold` | Có cả hai field khác nhau, chỉ một field, null/missing; gửi riêng `global_sold` để phát hiện sai tên field |
| R02 Ngưỡng | Mâu thuẫn Wiki/build ở trên | Decision table 3.2, cả cache và DB |
| R03 Global lỗi | Code giữ input khi global null/undefined/NaN/âm, nhận 0, không kiểm finite hoặc global ≥ sold cũ | Kiểm giá trị hợp lệ, thiếu, 0, âm, số dạng string, chuỗi không phải số; expected business NC02 |
| R04 Phân nhóm | Code invalid → zero → abnormal → normal. Shopee PI_VOUCHER sold dương hợp lệ luôn abnormal; sold dạng 1.000/2.000/10.000 cũng abnormal | Đối chứng nguồn/type/biên; không dùng PI_VOUCHER chứng minh nhánh Normal |
| R05 Thời gian | Cache/DB hit chỉ đi tiếp khi crawled_date mới hơn lịch sử; linker có lookback | Mới hơn, bằng, cũ hơn; quanh lookback thực tế sau khi đọc config |
| R06 Nối chuỗi | Global chọn với map ban đầu; linker sau đó gắn last từ record trước theo series order | Cùng PI nhiều timestamp, đảo thứ tự message; kiểm total/last và ngày tương ứng |
| R07 Lưu trữ | Zero/abnormal có trong itemsToDb; itemsToCache chỉ gồm các series Normal theo processor live | Đọc DB/cache thực tế theo ID; mâu thuẫn ZeroSold cần NC03 |

### 3.2 Decision table tối thiểu cho Normal

Data minh họa: global hợp lệ 6.789; title/giá không đổi; timestamp mới hơn lịch sử và trong lookback. Mỗi hàng vật lý khi tạo fixture dùng PI ID riêng. Các kết quả là **sau bước chọn sold**, chưa mặc định là toàn bộ record cuối.

| Sold cũ | Sold mới | Theo Wiki v7 | Theo build a.17 | Ưu tiên |
|---|---|---|---|---|
| 5.123 | 999 | 999 | 6.789 | High, phân biệt rule |
| 5.123 | 1.000 | Không chọn global theo cận >1000 | 6.789 nếu gọi hàm trực tiếp | High, kiểm hàm; Shopee tích hợp sẽ đi Abnormal |
| 5.123 | 1.001 | 6.789 | 6.789 | High |
| 5.123 | 5.122 | 6.789 | 6.789 | High |
| 5.123 | 5.123 | 5.123 | 5.123 | High |
| 5.123 | 5.124 | 5.124 | 5.124 | High |
| 1.000 | 999 | 999 | 6.789 | High, phân biệt sold cũ ở biên |
| 999 | 900 | 900 | 900 | Medium |

Với global khác, thêm partition global nhỏ hơn/bằng/lớn hơn sold cũ; 0; null/missing; âm; string số; string lỗi. Infinity/NaN không phải JSON number hợp lệ: kiểm trực tiếp hàm; kiểm lỗi input JSON ở tầng queue bằng testcase riêng nếu contract cho phép. Không nhét literal NaN/Infinity vào fixture JSON chuẩn.

### 3.3 Cách thực hiện và quan sát

**Functional:** kiểm hàm chọn sold bằng fixture in-memory để bắt chính xác lỗi ngưỡng; kết quả này không thay test tích hợp.

**Integration/Data consistency:** dùng một message QA vào input pusher, chuẩn bị lịch sử rồi xác minh trên cả ClickHouse và Redis. Nhánh cache-hit nên có giá trị DB khác để phát hiện đọc sai nguồn; nhánh DB-hit phải xác nhận key QA thật sự absent. Không có lịch sử phải absent ở cả hai nơi.

Trình tự mỗi case:

1. Ghi image/digest/config, kiểm ID chưa tồn tại hoặc xác minh ownership; chụp DB/cache/queue theo đúng PI.
2. Seed lịch sử vào đúng ClickHouse testing hoặc cache key theo nhánh. Xác nhận timestamp, total_sold, title hash và TTL/schema; chỉ insert field theo DDL thật.
3. Publish đúng một message JSON vào queue pusher, ghi ID/timestamp/case marker trong manifest ngoài payload. Dùng title ổn định cho case sold, title thay đổi chỉ ở case regression title.
4. Đọc log xác nhận nhóm/nhánh và xử lý đúng PI; kiểm latest logical record, `total_sold`, `last_total_sold`, `last_crawled_date`, identity và giá. Kiểm cache giá trị cuối/TTL. Log “completed” không đủ chứng minh PASS.
5. Case batch: kiểm từng record theo timestamp và hai PI đối chứng; case retry: xác minh latest record và không phát thừa sự kiện theo contract đã chốt. Không kết luận duplicate từ count vật lý sau merge.
6. Lưu before/input/after/assertion rồi cleanup đúng ID/key/message QA. Chờ mutation nếu cần và kiểm Distributed về 0; không purge queue/flush Redis hoặc sửa PI thật.

**Reliability:** chỉ gây lỗi ghi ClickHouse/Redis và kiểm retry trong consumer/queue cô lập; không tắt DB/service dùng chung. Deadline theo config runtime và observation window được Dev/QA chốt, không tự coi vài giây chưa có output là FAIL.

### 3.4 Câu hỏi cần chốt

| ID | Need Confirm | Tác động và owner |
|---|---|---|
| NC01 | **[Giả định - Assumption] (Need Confirm):** Wiki v7 được dùng làm expected tài liệu tạm thời; BA/Dev phải chốt ngưỡng thuộc sold mới hay sold cũ và cận > hay ≥ | Block sign-off rule chính; BA + Dev |
| NC02 | **[Giả định - Assumption] (Need Confirm):** Global thiếu/không hợp lệ giữ input là hành vi code, chưa có AC business; global=0/nhỏ hơn sold cũ/string có được chấp nhận không? | Chốt expected validation và fallback; BA + Dev |
| NC03 | **[Giả định - Assumption] (Need Confirm):** ZeroSold/Abnormal lưu history nhưng không update cache theo processor hiện tại; Wiki chữ/sơ đồ chưa thống nhất | Chốt dữ liệu đầu ra hai nhóm; BA + Dev |
| NC04 | **[Giả định - Assumption] (Need Confirm):** Hàm global không filter platform, chưa đủ chứng minh business áp dụng mọi sàn/country | Chốt platform matrix và regression; BA + Dev |
| NC05 | **[Giả định - Assumption] (Need Confirm):** Nhiều record cùng PI so map gốc trước linking là baseline code; cần xác nhận expected khi record trước đã được thay global và record đến muộn | Chốt tính nhất quán series; Dev + BA |
| NC06 | Chưa có Jira/release AC riêng; cache namespace/TTL, DDL đích, lookback và queue binding phải capture trước seed | QA/DevOps xác minh routing; Dev cung cấp contract còn thiếu, không block viết plan |

Các câu hỏi không ngăn kiểm kỹ thuật độc lập, nhưng case phụ thuộc chưa có quyết định phải báo `Needs Confirmation`, không gộp thành PASS business.

## 4. MÔI TRƯỜNG KIỂM THỬ (Test Environment)

| Thành phần | Đích và điều kiện |
|---|---|
| K8s | Namespace `crawler-testing`; deployment `cl-team-clickhouse-ynm-cl-eca-data-pusher-service-testing`, live 1/1 ở lượt review |
| Build/config | a.17/digest metadata phía trên; `PRODUCT_ITEM_HISTORIES_PUSHER_ENABLE=true`, domain `vn`, prefix `cl.eca`. Recheck khi execute vì build/config có thể thay đổi |
| Input | Config live: inputExchange `product_items`, inputQueue/routingKey `product_item_histories`, prefix `cl.eca`; tên sau prefix là `cl.eca.product_item_histories`, quorum. Xác nhận binding/consumer ở RabbitMQ trước publish |
| History | ClickHouse testing qua repo `PRODUCT_ITEM_HISTORIES_REPO + CLICKHOUSE`; bảng `eci.product_item_histories_distributed` là đích từng dùng trong context testing, **cần đối chiếu connection/repo/DDL live trước seed**, không mặc định host/bảng từ task 9432 |
| Cache | Redis mà chính pusher dùng; code key dạng `<cacheNameSpace>:<product_item_id>` hoặc `<product_item_id>` nếu namespace rỗng. Phải resolve namespace/DB/TTL thực tế; không dùng Redis lock của crawling-loader làm lịch sử sold |
| Downstream title | Chỉ quan sát sự kiện title theo binding live; tên logic `sync_title_changed`/`sync_title_miss` từ Wiki, tên queue vật lý cần xác minh |
| Quyền | kubectl get/log/exec read-only, quyền publish/seed/cleanup giới hạn đúng QA ID khi execute; network/VPN/Teleport còn hạn; không ghi credential/cookie vào evidence |
| Data | Một PI riêng mỗi case/subcase trong bảng testing chung; thêm lịch sử/cache theo nhánh. Không dùng chung PI giữa case; không bật consumer quét backlog để test riêng một PI |

## 5. TIÊU CHÍ ĐÁNH GIÁ (Entry & Exit Criteria)

### Entry

- Đã ghi build/digest và consumer enable, queue/binding, ClickHouse/Redis đúng testing; có log liên kết được PI/timestamp.
- Các case cần business verdict có NC tương ứng được chốt bằng comment/tài liệu phiên bản rõ ràng. Khi chưa chốt NC01 vẫn chạy kiểm kỹ thuật và lưu mismatch, không gọi PASS release.
- Dev cung cấp kết quả unit/integration liên quan ngưỡng và fallback của build candidate; chưa có evidence thì ghi thiếu, không tự coi đã pass.
- Fixture có ID riêng, DDL/type/unit/timezone/TTL/lookback được kiểm; DB/cache trước test đúng trạng thái và có quy trình cleanup. Case fault chỉ bắt đầu khi có cô lập.

### Exit đề xuất để BA/Dev/QA duyệt

- Các kiểm tra High về hai nguồn lịch sử, threshold, giảm/bằng/tăng và bypass phân nhóm đã execute, có actual/expected cùng evidence theo build candidate.
- NC01 và các NC ảnh hưởng release đã được giải quyết; không còn defect sai sold hoặc sai nguồn lịch sử chưa được xử lý/chấp nhận bởi owner. Case Medium chưa chạy phải có lý do và risk acceptance cụ thể.
- ClickHouse/Redis/last fields khớp rule được duyệt; regression giá/identity/title không phát sinh thay đổi ngoài dự kiến.
- Cleanup QA được xác minh, không còn resource test có thể ảnh hưởng lượt sau; report phân biệt review hàm, integration và phần chưa execute.
- Chỉ sign-off phạm vi pusher; không suy ra toàn luồng WS/MS hoặc UI đã đạt.

## 6. RỦI RO & HƯỚNG GIẢI QUYẾT (Risks & Mitigations)

| Rủi ro | Tác động / dấu hiệu | Giải pháp và owner |
|---|---|---|
| Chốt sai ngưỡng sold mới/cũ | High: case 999 có thể PASS theo code nhưng FAIL tài liệu | NC01, giữ hai oracle và ví dụ phân biệt; BA/Dev |
| PI_VOUCHER hoặc số tròn đi Abnormal | High: tưởng đã test global nhưng hàm không chạy | Dùng PI_BY_SHOP sold 1.001/5.123; xác nhận group trong log/processor; QA |
| Cache QA cũ/nhầm Redis | High: nhánh DB không được chạy, kết quả bị che | Snapshot exact key, miss thật, so DB/cache khác nhau có chủ đích; QA/DevOps |
| Map gốc khác chuỗi record trong batch | High: chọn global khác giữa batch và từng message | Kiểm cùng dữ liệu khi gộp/tách batch và đảo thời gian, chốt NC05; Dev/QA |
| Global=0/string/nonfinite | Sai total_sold hoặc lỗi serialize/write | Kiểm hàm và JSON contract riêng, chốt NC02; Dev/BA |
| Cleanup bất đồng bộ/shared backlog | Nhiễm case sau, xử lý PI ngoài phạm vi | Exact IDs, không purge/flush, chờ mutation và verify; QA/DevOps |
| Tài liệu vẫn nhắc Timescale/ZeroSold end | Expected đích ghi hoặc count sai | Dùng repo live cho routing; quyết định BA cho nghiệp vụ, chốt NC03; Dev |

## 7. TÀI LIỆU BÀN GIAO (Deliverables)

- Đã có: test plan này; report review, Wiki snapshot v7 và source processor trong các link metadata.
- Cần tạo ở bước viết testcase/data: matrix có ID, fixture theo case, manifest owned IDs, queue/schema/cache snapshot và SQL/JSON seed/verify/cleanup. Chưa có bộ data executable cho plan này.
- Sau execute: log đã che secret, before/after, assertion từng case và test summary theo image/digest; defect kèm ví dụ tái hiện nếu phát hiện lệch rule đã chốt.
- Decision log NC01–NC06 và sign-off/risk acceptance của BA/Dev/QA; chưa có quyết định release trong tài liệu này.

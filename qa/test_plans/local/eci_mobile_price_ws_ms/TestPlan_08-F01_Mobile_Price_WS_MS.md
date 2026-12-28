# TEST PLAN — 08-F01 Tính WS/MS bằng giá details mobile

| Thuộc tính | Giá trị |
|---|---|
| Dự án / phạm vi | YouNet Media · EcomHeat · Việt Nam |
| Feature | 08-F01 · Mobile Price Override cho Weekly Sale (PIW) và Monthly Sale (PIM) |
| Ngày lập | 06/11/2026 |
| Phiên bản | 0.2 — cập nhật11/11/2026 |
| Trạng thái | Draft — cần BA và Dev đối chiếu các xung đột ở mục 3.2 trước khi chốt expected result / release |
| Ưu tiên | High theo BA spec |

**Cập nhật v0.2:** Giữ82ID testcase cũ, bổ sung17case088–104 (tổng99); testdatav3 có các lượt độc lập và đích push từng file. Đây là cập nhật thiết kế, chưa seed/chạytest.

**Nguồn nghiệp vụ (test oracle):** [BA FRD 08-F01 v0.5, Ready for Review](/Users/tranthanhlam/product-ai-docs/EcomHeat/specs/08-details-mobile-sell-price/business-specs/08-F01-ws-ms-details-mobile-price.md) (BR-01–13, EC-01–02, S8). **Nguồn thiết kế kỹ thuật:** [Mobile Price Override](/Users/tranthanhlam/Downloads/mobile-price-override (1).md) (mục 2–10). **Nguồn đối chiếu:** [cách tính WS/MS hiện tại](/Users/tranthanhlam/product-ai-docs/_context/products/ecomheat/ws-ms-calculation.md), [review BA](/Users/tranthanhlam/product-ai-docs/EcomHeat/specs/08-details-mobile-sell-price/working-specs/_review-08-F01-ws-ms-details-mobile-price.md) và [cross-review](/Users/tranthanhlam/product-ai-docs/EcomHeat/specs/08-details-mobile-sell-price/working-specs/_cross-review-08.md). Context Ecom Operation Crawling/Transform/Pusher trong cuộc trao đổi trước dùng để xác định điểm bàn giao dữ liệu variant; kết quả test trước đây không được xem là bằng chứng WS/MS đã đạt.

**Quy ước:** PI = Product Item; record mobile = giá từng variant từ luồng details mobile; giá ngày = giá dùng nhân với số bán ngày; ngày miss = ngày đã bắt đầu dùng giá mobile nhưng không có giá mobile hợp lệ trong ngày và 90 ngày trước. `Need Confirm` nghĩa là chưa thể kết luận PASS/FAIL theo expected cuối cùng.

## 1. MỤC TIÊU & TỔNG QUAN (Introduction & Objective)

### 1.1 Mục tiêu nghiệp vụ

Giá cao nhất từ các luồng crawl thông thường có thể cao hơn giá khách trả sau voucher. Với PI trong danh sách ECI theo dõi, job WS/MS phải dùng giá details mobile để tính giá ngày và GMV, làm cho PIW/PIM gần số tiền khách thực trả hơn. Số bán ngày vẫn lấy từ lịch sử crawl thông thường; record mobile không mang số bán. Chỉ PI Việt Nam thuộc Mobile Price PI List được áp logic mới theo thời gian hiệu lực. Kỳ đã tính trước khi thêm/bớt PI không tự tính lại (BA BR-01–03, BR-08–09).

### 1.2 Luồng cần kiểm

`Mobile Price PI List` + lịch sử giá variant + lịch sử số bán PI → xác định giá từng ngày → tính `sold`, `gmv`, `sell_price`, `avg_sell_price`, `avg_price`, `avg_discount`, `abnormal` của PIW/PIM → dữ liệu báo cáo/Solr. Theo thiết kế Dev, Airflow chèn `MobilePriceOverride` trước `DetectInvalid` và `CalculateReport`; job đọc MySQL, đọc/ghi ClickHouse, lưu tiến độ trong MySQL `jobs` (Dev mục 2–3). QA kiểm cả giá trung gian lẫn kết quả kỳ để định vị lỗi.

### 1.3 Ranh giới quyết định

BA FRD là nguồn quyết định hành vi nghiệp vụ. Dev spec là nguồn cho tên component, bảng, cấu hình, lịch thực thi và điểm quan sát. Các điểm khác nhau ở mục 3.2 là **xung đột tài liệu**, chưa tự xem hành vi Dev là expected hoặc tự sửa requirement BA.

## 2. PHẠM VI KIỂM THỬ (Scope of Testing)

### 2.1 In-Scope

| Lớp | Phạm vi |
|---|---|
| Nghiệp vụ giá | PI trong/ngoài danh sách, ngày bắt đầu/kết thúc, ngày có giá thật, giá suy ra, ngày miss; giá 0/trống, nhiều variant, nhiều record cùng ngày, ranh giới 7/90 ngày (BA BR-01–07). |
| Kết quả kỳ | Cách lấy số bán hiện có; `sold`, `gmv`, `sell_price`, `avg_sell_price`, `avg_price`, `avg_discount`; tuần CN–T7, tháng lịch; kỳ chỉ có ngày miss; tính lại tuần do buff; abnormal; thông báo PI thiếu số và lỗi đọc giá (BA BR-08–13, EC-01–02). |
| Tích hợp dữ liệu | MySQL PI list/`jobs`; ClickHouse `variant_item_histories` và `product_item_histories`; Airflow `automate_calculation_pi`; DetectInvalid/CalculateReport; Solr PIW/PIM; quan sát Slack theo BA. Kiểm source variant của Shopee/Lazada/TikTok đủ giá sau voucher của từng variant (BA S7, Dev mục 2–8). |
| Kỹ thuật có tác động kết quả | Lịch và khoảng ngày job; `price_source`/`*_old`/version mới; idempotency, dry run, resume, late variant; phép tính lại GMV và cờ abnormal khi Detect sửa tuần (Dev mục 4–6). |
| Regression | PI Việt Nam ngoài danh sách và PI Thái Lan không đổi kết quả; dữ liệu `product_item_daily.daily_gmv` không được đồng nhất nhầm với PIW GMV; các rule gift, lock tháng và Restricted Industries giữ hành vi đã có (BA S8). |

### 2.2 Out-of-Scope

**Tạm skip theo yêu cầu người dùng:** metadataPI/daily store, UI/export, gift, Restricted Industries/sync-lock và lệnh ad hoc chưa có đích/hợp đồng. Giữ TC055/074/075/076/083 để traceability, ghi rõ chưa thựcthi; Redis đang tạm bỏ qua. Không xem các mục này là đã cover release.


- Thiết bị, lịch, retry và parser của crawler details mobile: thuộc initiative Ecom Operation Crawling. Chỉ kiểm dữ liệu variant đã vào bảng để bảo đảm đầu vào cho 08-F01; nếu đầu vào sai thì log bug đúng owner.
- Thiết kế màn hình quản lý Mobile Price PI List: BA ghi team technical cập nhật database trực tiếp, không có UI trong feature này.
- Test giao diện chi tiết từng màn hình Market Insight/Product Management: chỉ smoke giá trị hiển thị/export đã dùng PIW/PIM mới; chức năng UI sẵn có không đổi (BA S8).
- Thay đổi thuật toán của Thái Lan: BA giới hạn Việt Nam; chỉ regression xác nhận không bị ảnh hưởng.

## 3. CHIẾN LƯỢC KIỂM THỬ (Test Strategy & Approach)

### 3.1 Loại test và thứ tự

1. **Functional/data calculation:** lập bảng expected từng PI–ngày bằng tay hoặc script độc lập; đối chiếu rule giá và kết quả kỳ. Đây là lớp chính.
2. **Integration/data integrity:** truy vết PI list → variant history → history được job xử lý → Detect/WS/MS → Solr/Slack. Kiểm version mới nhất khi đọc ClickHouse ReplacingMergeTree; không đếm mọi version là các ngày/variant riêng.
3. **Reliability/recovery:** dry run, chạy thật, chạy lại, retry sau khi pod chết, dữ liệu variant về muộn và lịch sử đã khóa; kiểm không bỏ sót/trùng/đổi giá web gốc (nếu cách lưu được BA chấp nhận).
4. **Performance theo ràng buộc hiện có:** trên quy mô dự kiến 2.000 PI/sàn, khoảng 6.000 PI, batch mặc định 500 và tháng có thể xử lý tới 33 ngày; ghi thời gian job, timeout 60 phút và khả năng có số WS trước mốc 10h thứ Hai. Không đặt SLA mới ngoài nguồn (BA BR-01/S4, Dev mục 7/10).

### 3.2 Các xung đột BA–Dev quyết định expected result

| ID | BA yêu cầu | Dev mô tả | Tác động / quyết định cần chốt |
|---|---|---|---|
| NC-01/05 · Đã thống nhất công thức trên tài liệu | BR-05/10: trung điểm min/max và original của đúng hai dòng cực trị. | Dev 11/11§5.2/8 đã dùng cùng công thức, không còn average tất cả. | Bỏ blocker công thức; vẫn kiểm thực tế bằng80/100/200→140k và original175k. Identity version/crawl và đồng giá kiểm riêng TC009/014/077. |
| NC-02 · Còn mở một phần | BR-01–03 có start/end; first valid kể từ lần thêm. | PI_VOUCHER AND is_crawling_active=1; trước first_date toàn lịch sử hoặc chưa từng có mobile giữWEB. Bảng testing không có start/end. | Nhánh WEB trước first_date đã rõ; hiệu lực theo ngày/remove/re-add chưa giải quyết. TC002B/004/005/057/086 giữ Need Confirm. |
| NC-03 · Blocker nghiệp vụ | BR-09 kỳ toàn miss vẫn có zero result. | Dev §6.2 không tạo doc;§6.5 cảnh báo lý do không có giá mobile. | Giữ hai expected riêng; notification không giải quyết mâu thuẫn tồn tại doc. |
| NC-04 · Blocker nghiệp vụ | BR-06/12 giá suy ra lưu riêng và giá đã chốt được giữ khi tính lại tuần. | Insert version history, lưu *_old; giá nguồn về muộn có thể đổi giá khi rerun. | Chưa có BA phê duyệt cách lưu và bảo vệ giá kỳ đã chốt. Kiểm kỹ thuật được, chưa sign-off nghiệp vụ. |
| NC-06 · Còn mở một phần | BR-13 thông báo thiếu doc; EC-02 lỗi đọc từngPI thì partial success/no-retry/cảnh báo. | Dev §6.5/7.1b vàF1–F11 mô tả notify cuối kỳ; chưa chốt EC-02. | Bỏ nhận định «chưa có Slack»; partial failure vẫn cần hook/quyết định. |
| NC-07 · Need Confirm | S7 giá sau voucher đầy đủ từngSKU của3sàn. | Đọc variant sell_price_1; chưa chứng minh nguồn đủmọiSKU. | Giữ kiểm mapping nguồn riêng, không kết luận chỉ từ synthetic data. |
| NC-08 · Còn BA chốt | BR-10 chọn original INFERRED theo logic hiện tại, chi tiết còn TBD. | Dev 11/11: web price lần đầu, price_old khi rerun; NULL giữNULL. | Tính được oracle kỹ thuật TC059/084/091/092; chưa tự sửa BA. |
| NC-09 · Need Confirm | Re-add chờ first valid từ lần thêm mới. | First_date toàn lịch sử không tách khoảng hiệu lực. | Giữ case re-add blocked về nghiệp vụ. |
| NC-10 · Need Confirm | BA chưa chốt thứ tự làm tròn/GMV kỳ. | Override2chữ số; CH/Detect GMV toInt64. | Expected có giá trước/sau làm tròn và bước cắt; cần build chứng minh trước sign-off. |
| NC-11 · Mới, Need Confirm | Record hiện hành hay mọi version quyết định «đã từng có mobile» chưa quy định. | Query first_date§8 lọc sell>0 trước dedup; query giá ngày lại dedup latest trước lọc. | TC094: version cũ100k→mới0 có thể kích hoạtNONE thay vìWEB. CầnDev xác nhận first_date contract và BA chốt. |

Các NC-02/03/04/09 có thể đổi kết quả nghiệp vụ; chưa đánh PASS theo BA khi chưa có quyết định. NC-01/05 chỉ được gỡ ở mức tài liệu, không phải xác nhận implementation đã pass.

### 3.3 Oracle nghiệp vụ để tính expected

Với một PI tại ngày D (giờ Việt Nam): (1) xác định hiệu lực danh sách của **ngày D** và ngày đầu tiên có mobile hợp lệ kể từ lúc thêm; (2) nếu chưa áp mobile thì dùng giá bán lớn nhất trong ngày theo logic cũ; (3) nếu đã áp và có giá mobile hợp lệ thì bỏ 0/trống, gộp mọi record, lấy `(min + max)/2`; (4) nếu không có thì lấy trung bình giá ngày của tối đa 7 **ngày có record thật** gần nhất trong `[D−90,D−1]`; không dùng giá đã suy ra làm đầu vào; (5) nếu không có cả 90 ngày thì ngày miss, không cộng cả số bán lẫn GMV. Số bán ngày dùng lũy kế nhỏ nhất của các luồng đang chạy sau rule làm sạch cũ; GMV ngày = số bán ngày × giá ngày (BA BR-02–09).

Ví dụ phân biệt công thức: 3 variant có giá sau voucher 80.000, 100.000, 200.000 và giá gốc lần lượt 100.000, 130.000, 250.000. Theo BA, giá ngày = **140.000**; giá niêm yết ngày = **175.000**; % giảm ngày = **20%**. Nếu số bán ngày = 40 thì GMV ngày = **5.600.000**. Dev cập nhật11/11§5.2 đã cùng expected 140.000/175.000; fixture này dùng kiểm regression công thức, không còn là ví dụ xung đột.

Cuối kỳ: `sold` = tổng số bán của các ngày có giá; `gmv` = tổng GMV các ngày đó; `sell_price=gmv/sold`; `avg_sell_price` = trung bình giá ngày; `avg_price` = trung bình giá niêm yết ngày hợp lệ; `avg_discount` = trung bình % giảm từng ngày hợp lệ (không lấy `%` từ hai giá trung bình). Ngày có số bán 0 nhưng có giá vẫn tham gia trung bình giá ngày theo ví dụ tuần BA; ngày miss bị loại. % giảm âm làm tròn về 0 theo BR-10. Kiểm cách làm tròn 2 chữ số của Dev và kiểu dữ liệu cuối trong CH/Solr riêng; BA chưa chốt mọi bước làm tròn (NC-10).

### 3.3b Oracle kỹ thuật Dev 11/11 để đối chiếu riêng

- Eligibility: chỉ id trong MySQL list có `crawler_type='PI_VOUCHER' AND is_crawling_active=1`. Inactive bị loại hoàn toàn; row đã mobile của PI inactive giữ nguyên, không bị phục hồiWEB.
- Dedup latest theo `(product_item_id, variant_item_id, crawled_date)`; mọi timestamp crawl độc lập trong ngàyVN cùng tham gia min/max. Original từ hai dòng cực trị; NULL/0 thay sell của chính dòng. Đồng giá chấp nhận các original hợp lệ, chưa cam kết chọn cố định giữa rerun.
- Tìm first_date trên toàn lịch sử. Chưa từng mobile hoặc D<first_date: giữWEB/sourceNULL và không version mới nếu row đangWEB. Nếu row từng override: phục hồi đủ6giá từ *_old, xóa6*_old/source; rerun không đổi.
- Sau first_date: ACTUAL nếu ngàyD cógiá; INFERRED nếu có tối đa7 ngày thật gần nhất trong[D−90,D−1]; còn lạiNONE. INFERRED original lấy web `price` lầnđầu/`price_old` rerun, kể cảNULL; ACTUAL→INFERRED cũng phải trả original về web.
- Discount chỉ clamp0 khi `price_source IS NOT NULL`; WEB/sourceNULL giữ công thức cũ kể cả PI active trước first_date. NULL original bị loại khỏi mẫu số avg_price/discount.
- NotifyBR-13: VN và flagtrue; mỗi kỳW/M riêng; phân loại missingdoc: valid-sold / all-NONE-with-sold / no-history được liệt kê; no-sale hoặc chỉabnormal chỉđếm. Không có PI cầnliệt kê thì imlặng, ngoại lệ tấtcảkhôngdoc luônERRORđỏ. Sinkerror chỉlog, jobkhôngfail. Chia danh sách dài theo giới hạn build, không tự đặtSLA/giớihạn Slack.

### 3.4 Ma trận bao phủ ở mức test plan

| Nhóm / nguồn | Dữ liệu và boundary bắt buộc | Quan sát chính |
|---|---|---|
| T01 · Danh sách (BR-01–03) | Trong/ngoài list; start hôm nay, chưa có mobile, first valid vào D+2; end giữa tuần; remove rồi re-add; PI cùng ID ở VN/TH | Đúng regime của từng ngày; kỳ cũ không tự tính lại; PI ngoài list giữ `price_source`/kết quả cũ. NC-02/09. |
| T02 · Giá ACTUAL (BR-04–05/10) | 1 variant; 3 variant giá 80/100/200; nhiều record/ngày có min/max ở hai lần crawl khác nhau; trùng cực trị; giá 0/null; miss một variant; giá gốc null/0 | Min/max và đúng hai giá gốc; không trừ voucher lần hai; giá web thường không tham gia; giữ mọi crawl độc lập, chỉ dedup version cùng key. NC-07 và identity record còn cần kiểm. |
| T03 · INFERRED (BR-06/10) | 1–6, đúng 7, >7 ngày có dữ liệu; ngày rải rác; D−90 có giá, D−91 có giá; nhiều ngày liên tiếp chỉ có giá suy ra | Mỗi ngày lịch sử có trọng số ngang nhau; chỉ dùng giá crawl thật trong 90 ngày; giá suy ra không dây chuyền; giá gốc ngày suy ra theo rule đã chốt. NC-08. |
| T04 · NONE/ngày miss (BR-07/09/13) | Không giá trong 90 ngày sau first valid; cả kỳ miss; có giá lại; không có PI history của một ngày | Loại đúng ngày khỏi sold/GMV/giá trung bình; kết quả kỳ và thông báo theo quyết định NC-03; Dev không tạo history khi thiếu dòng. |
| T05 · Công thức PIW/PIM (BR-08–11) | Hai ngày số bán lệch mạnh; ngày sold=0 nhưng có giá; tuần cắt tháng; tháng lịch; giá biến động > ngưỡng abnormal; ngày miss xen giữa | `sell_price` khác `avg_sell_price` đúng; `avg_discount` theo từng ngày; abnormal giá bỏ ngày miss, abnormal số bán vẫn dùng ngày miss làm ngày liền trước. |
| T06 · Lịch và khóa (Dev mục 4, 6.4; BA BR-12) | Thứ Hai thường; ngày 03; 03 trùng thứ Hai; ngày 01 là thứ Hai; tuần vắt tháng với `readjustable` true/false; tháng 2; late variant; buff & rerun | Mobile → Detect → Calculate theo cùng `dateRun`; khoảng ngày bao trọn; không sửa tháng khóa; rerun giữ giá/nguyên bản ghi theo quyết định NC-04. |
| T07 · Ghi/đọc CH (Dev mục 5) | Version mới/old fields; giá không đổi; giá thay đổi; duplicate; no history; ngày UTC sát 00:00 VN; 2 chữ số lẻ; CH chưa merge | Chỉ latest version dùng tính; `*_old` không biến thành giá mobile; số bán và cột không liên quan giữ nguyên; không nhân bản output khi rerun. |
| T08 · Vận hành/failure (BA EC-01/02/BR-13; Dev 5.4–5.5/7) | Dry run rồi run thật; DONE rerun; kill pod rồi retry; thiếu quyền MySQL list; lỗi đọc giá 1 PI; batch >500; enable=false; timeout | Không ghi khi dry run; resume đúng offset; lỗi list không bị xem là list rỗng; partial failure/Slack theo NC-06; Detect không chạy khi upstream fail theo thiết kế đã chốt. |
| T09 · Regression & 3 sàn (BA S7/S8; Dev 6) | Shopee, Lazada, TikTok có giá variant sau voucher; PI VN ngoài list; PI TH; detect sửa `last_total_sold` và abnormal; all-NONE | PIW/PIM/Solr khớp CH; GMV detect được tính lại; cờ abnormal không bị xoá; gift/lock/daily_gmv không đổi. |

### 3.5 Thiết kế data và evidence tối thiểu

- Dùng PI test riêng cho từng sàn có **cả history số bán web và variant history** trong cùng kỳ. Tạo thêm PI ngoài danh sách làm control và PI trong danh sách có khoảng hiệu lực; không trộn với data crawl thật có thể đổi giữa lúc đối soát. Snapshot trước khi chạy gồm PI list, mọi version của history trong khoảng, variant rows và PIW/PIM hiện có.
- Lập bảng expected độc lập theo `(product_item_id, ngày VN)`: trạng thái list, first-valid date, giá các variant/record, giá ngày và nguồn, giá gốc ngày, lũy kế/số bán ngày, GMV ngày, ngày miss. Cộng expected theo tuần/tháng. Gắn mỗi kết quả với `dateRun`, job id và build/image.
- Từ Dev mục 8, đối chiếu ClickHouse `variant_item_histories_distributed` và `product_item_histories_distributed`; chọn bản mới nhất bằng `updated_date` khi kiểm implementation, đồng thời giữ **tất cả record nguồn** để tính oracle BA theo BR-05. Kiểm MySQL `jobs`, log `[batch]`, `[CH read]`, `[CH write]`, `[dryRun]`, thống kê `inserted/skipped/bySource`; kiểm Solr PIW/PIM và thông báo Slack/sink.
- Dùng `eca_current_date` theo Dev mục 10 chỉ trong môi trường test cô lập; chụp giá trị cũ và khôi phục về `*` sau chạy. Job id đã DONE có thể chặn lần chạy lại; reset `jobs`/`START_FROM_SCRATCH` chỉ với PI/kỳ test và theo runbook Dev, đồng bộ trạng thái của cả Mobile/Detect/Calculate. Không lấy việc Airflow task xanh làm bằng chứng dữ liệu đúng.

### 3.6 Ước lượng thời gian QA

**Delta v0.2:** notify 11 nhánh và restore/transition thêm khoảng 1–1,5 ngày công kiểm thủ công/hook. Baseline bên dưới là ước lượng v0.1; chưa cộng thời gian chờ sink/build/BA. Cần tái ước lượng khi các điều kiện này có sẵn.


**Cơ sở:** 1 QA làm việc 8 giờ/ngày; tính công thiết kế và thực thi các nhóm T01–T09 trên 3 sàn, một lượt retest cho lỗi đã sửa và báo cáo. Môi trường/connection đã cấp, BA–Dev đã chốt các NC còn mở tại mục 3.2, build ổn định và có dữ liệu history đủ cho PI test. Đây là **person-days**, không phải thời gian chạy tự động của job.

| Công việc | Công QA ước lượng | Phạm vi |
|---|---:|---|
| Thiết kế test cases và bảng expected độc lập | 1,5–2 ngày | Rule table, fixture 3 sàn, ranh giới 7/90 ngày, công thức PIW/PIM. |
| Chuẩn bị môi trường và dữ liệu | 1,5–2 ngày | PI list, CH variant/PI histories, control PI, job/dateRun, snapshot và quyền truy cập. |
| Kiểm nghiệp vụ giá ngày | 3–4 ngày | T01–T04: hiệu lực list, ACTUAL, INFERRED, NONE, nhiều record/variant, rìa thời gian. |
| Kiểm job và tính toàn vẹn dữ liệu | 2–2,5 ngày | T06–T08: Airflow range/order, CH version/`*_old`, dry run, rerun, resume, batch. |
| Kiểm WS/MS và downstream | 2–3 ngày | T05/T09: sold/GMV/các giá trung bình, Detect, abnormal, Solr, Slack, kỳ tuần/tháng. |
| Regression, một lượt retest và Test Summary | 1,5–2,5 ngày | PI ngoài list, 3 sàn, nước ngoài scope, đối chiếu bug fix và evidence. |
| **Tổng** | **12–16 ngày công QA** | Làm tròn từ 11,5–16 ngày; với 1 QA tương đương khoảng 2,5–3,5 tuần làm việc nếu không bị chờ. |

**Phần phát sinh cần theo dõi riêng:** Dev mục 10 đã ghi môi trường testing từng có 300 PI trong list nhưng không có cặp history cần thiết. Nếu QA phải phối hợp seed/chọn lại dữ liệu, dự trù thêm **2–3 ngày công**; đây là ước lượng rủi ro, không cộng tự động vào baseline. Thời gian chờ BA/Dev chốt NC, Dev sửa code, deploy, cấp quyền hoặc chờ lịch job không tính vào công QA và có thể kéo dài lịch thực tế. Sau khi các NC còn mở tại mục 3.2 được chốt và data được xác nhận, QA cập nhật estimate theo build/test data thực tế.

**Kịch bản có Codex hỗ trợ tích cực:** ước lượng **9–12 ngày công QA (72–96 giờ)** cho cùng phạm vi T01–T09, giảm khoảng **3–4 ngày công (24–32 giờ)** so với baseline 12–16 ngày. Mức giảm là ước lượng, dựa trên việc Codex soạn fixture/test case, viết script tính expected độc lập, đối chiếu CH/Solr/log theo PI–ngày–kỳ và hỗ trợ tổng hợp evidence/bug. QA vẫn trực tiếp kiểm môi trường, chạy job, xác nhận kết quả và sign-off. Điều kiện là BA/Dev đã chốt các NC còn mở tại mục 3.2, dữ liệu và quyền đã sẵn sàng; phần seed dữ liệu thiếu vẫn có thể cộng 2–3 ngày công, thời gian chờ bên ngoài không nằm trong ước lượng.

## 4. MÔI TRƯỜNG KIỂM THỬ (Test Environment)

| Thành phần | Điều kiện cần có / quan sát |
|---|---|
| Môi trường | Testing hoặc staging có DAG `automate_calculation_pi`, image job Mobile Price Override, DetectInvalid và WS/MS cùng phiên bản đã bàn giao. VN dùng ClickHouse `eci`; MySQL danh sách `eca_crawler.product_item_vouchers`; MySQL tiến độ `eca_reports.jobs` theo Dev mục 3/5/8. Tên deployment, image tag, cluster và connection string thực tế **Need Confirm với Dev**. |
| Dữ liệu | CH `variant_item_histories` có giá sau voucher và `product_item_histories` có history số bán cùng PI/ngày; migration cột `price_source`, `*_old` đã chạy. Dev mục 10 ghi dry run testing 29/10 có 300 PI nhưng hai history trả 0 dòng: **không bắt đầu nhóm tính giá chỉ với danh sách PI**. |
| Cấu hình | Airflow variables `mobile_price_override_image`, `mobile_price_override_enable`, `mobile_price_override_dry_run`, `mobile_price_override_batch_size` (mặc định 500), `mobile_price_override_pi_list_table` (mặc định `eca_crawler.product_item_vouchers`), timeout mặc định 60 phút; env lookback 90 ngày, tối đa 7 ngày giá. Các nước khác có prefix country và phải giữ tắt cho regression ngoài VN theo BA. |
| Notify configuration | `CALCULATE_REPORT_MOBILE_PRICE_NOTIFY_ENABLE=false` mặc định, chỉVN; `_PI_LIST_TABLE` theo Dev §7.1b. `SLACK_MOBILE_PRICE_TEAM/SERVICE/TOKEN` do DevOps cấp cho sink test; không ghi secret vào artifact, không gửi Slack thật khi tạo data. Cần hook Solr lookup/transport để chạy fixture component. |
| Quyền & quan sát | Quyền đọc/ghi có kiểm soát trên dữ liệu test; xem Airflow run/log, MySQL list/`jobs`, CH mọi version, Solr PIW/PIM và Slack test sink/channel `#ws-ms-pi-mobile-price` hoặc cách capture tương đương. QA cần quyền chạy job theo `dateRun` test và khôi phục cấu hình. |
| Timezone | Ngày nghiệp vụ Asia/Ho_Chi_Minh; CH lưu UTC, 00:00 VN = 17:00 UTC ngày trước (Dev mục 8). Có dữ liệu sát hai phía mốc ngày để phát hiện lệch ngày. |

## 5. TIÊU CHÍ ĐÁNH GIÁ (Entry & Exit Criteria)

### 5.1 Entry Criteria

1. BA/Dev đã chốt bằng văn bản các NC còn mở tại mục 3.2 và cung cấp phiên bản spec/code tương ứng; NC-06–10 có owner, thời hạn và phân loại case nào còn Blocked. Nếu chưa chốt, QA chỉ chạy exploratory và ghi observation.
2. Build/image của ba job và DAG đã deploy đúng môi trường; migration CH xong; unit/integration checks liên quan đã được Dev chia sẻ; Airflow task Mobile đứng trước Detect và Calculate.
3. Có tối thiểu một PI có **cả** variant history và PI history cho mỗi sàn, cùng PI control ngoài danh sách; có seed cho các boundary 7/90 ngày, first valid, all miss. Snapshot và phương án khôi phục dữ liệu/cấu hình test sẵn sàng.
4. QA truy cập được Airflow, MySQL, ClickHouse, Solr, log và kênh capture cảnh báo; xác định được `dateRun`, job id, timezone, các biến enable/dry run và cách chạy lại an toàn.

### 5.2 Exit Criteria đề xuất cho QA sign-off

1. Toàn bộ case mức ưu tiên cao trong ma trận T01–T09 của 3 sàn và control regression đã được thực thi; case Blocked có quyết định/waiver rõ người duyệt. Không tuyên bố bao phủ 100% nếu chưa có traceability tới test cases.
2. Không còn defect Critical/High mở về giá ngày, GMV/sold, mất PIW/PIM, sai nước, sai kỳ, ghi đè giá gốc hoặc job thất bại im lặng. Defect còn lại được BA/PM chấp nhận theo mức ảnh hưởng.
3. Kết quả CH latest version, PIW/PIM, Solr và notification khớp oracle đã chốt; dry run/idempotency/retry và regression PI ngoài list/Thái Lan có evidence.
4. Test Summary ghi build, `dateRun`, số PI/kỳ, case pass/fail/blocked, defect, quyết định NC và sign-off của QA + BA/Dev owner cho các xung đột nghiệp vụ.

## 6. RỦI RO & HƯỚNG GIẢI QUYẾT (Risks & Mitigations)

| Rủi ro | Mức / dấu hiệu | Hướng xử lý / owner |
|---|---|---|
| Đọc nhầm version hoặc bỏ crawl độc lập | **Cao**: GMV/discount sai dù pipeline chạy xanh; fixture 80/100/200 cho kết quả khác | Công thức đã khớp tài liệu11/11; QA kiểm min/max và identity version/crawl trên build; giữ NC-11 riêng. |
| Danh sách không có lịch sử hiệu lực; first_date cũ kích hoạt re-add | **Cao**: mất `sold`/GMV trước first valid hoặc kỳ cũ tính sai | BA/Dev chốt schema và quy tắc ngày bắt đầu/kết thúc; test add/remove/re-add bằng nhiều kỳ (NC-02/09). |
| Không đủ dữ liệu variant sau voucher, nhất là TikTok | **Cao**: giá trung bình/min-max phản ánh thiếu SKU; chạy đủ 3 sàn vẫn sai | Dev Ecom Operation xác nhận mapping `sell_price_1` và mọi SKU; QA lấy mẫu raw → transformed → variant history trước khi test WS/MS (NC-07). |
| Ghi version đè giá hiện tại, dữ liệu về muộn/CH merge | **Cao**: rerun đổi số tuần đã chốt, `*_old` mất giá web gốc, query đọc nhầm version | Dev xác nhận chính sách snapshot/late data; QA so mọi version và latest, chạy rerun/buff/late variant (NC-04). |
| Lỗi đọc PI list/giá bị hiểu thành không có data | **Cao**: hàng nghìn PI âm thầm dùng giá cũ hoặc mất số | Inject failure; kiểm fail/alert và partial success theo BA EC-01/02; Dev cung cấp log và test hook (NC-06). |
| Data testing hiện không có cặp history tương ứng | **Trung bình–cao**: dry run 0 insert nhưng task xanh, không xác minh được logic | Dev/Data seed PI đủ web + variant ở staging/testing; QA chặn execution nhóm B/C/D cho tới khi data đủ (Dev mục 10). |
| Batch lớn và khoảng monthly dài | **Trung bình–cao**: timeout/retry, trễ WS/MS hoặc bỏ sót offset | Chạy trên quy mô gần 6.000 PI và monthly 33 ngày; theo dõi thời gian, `piOffset`, inserted/skipped, timeout 60 phút; Dev tuning theo kết quả. |

## 7. TÀI LIỆU BÀN GIAO (Deliverables)

1. Test Plan này cùng bảng quyết định NC-01–11 có người chốt/ngày chốt.
2. Bộ test cases chi tiết theo T01–T09 và test data/expected theo PI–ngày–kỳ; script/SQL đối soát nếu dùng.
3. Evidence: snapshot dữ liệu nguồn, log Airflow/job, trạng thái `jobs`, CH versions/latest, kết quả PIW/PIM/Solr, notification, thời gian chạy.
4. Bug reports gắn input, `dateRun`, build, expected BA đã chốt, actual ở từng lớp và owner; Test Summary/QA sign-off có phạm vi và hạn chế rõ ràng.

---

**Ghi chú áp dụng:** Dev spec mục 9 là danh sách test case gợi ý, không thay thế oracle BA. Hai vấn đề BA đang mở trước Gate 3 là giá niêm yết ngày suy ra và giá variant bất thường; review BA còn theo dõi khả năng TikTok thiếu giá sau voucher ở một số SKU. Plan này chưa xác nhận implementation đã đạt bất kỳ case nào.

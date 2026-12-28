# ECI ClickHouse Pusher — full context và evidence TC_CHSOLD_001–039

> Cập nhật 18/12/2026. Báo cáo này tổng hợp **task chọn số bán tích lũy hợp lệ** trong Pusher. Trạng thái lấy từ Google Sheet `CH - Valid Sold Cases` tại thời điểm tổng hợp. Không dùng kết luận của report cũ thay cho retest hoặc quyết định Dev mới.

## 1. Task làm gì?

Pusher nhận message Product Item History từ RabbitMQ, xác định số bán tích lũy (`total_sold`) nên ghi, nối với lịch sử trước đó, lưu history vào ClickHouse và cập nhật Redis cache. Nếu chọn sai, `last_total_sold`, `delta_sold` và những bước tính số bán sau này sẽ sai.

Luồng: `cl.eca.product_item_histories` → map `sold/total_sold/local_sold` → phân nhóm Invalid, ZeroSold, Abnormal hoặc Normal → đọc history từ Redis; nếu cache miss thì đọc ClickHouse → chọn số bán/nối `last_*` → ghi ClickHouse → cập nhật Redis cho nhánh phù hợp. Hai nhánh **Redis hit và ClickHouse hit là độc lập**. Task bắt đầu ở input Pusher, không cần chạy crawler, loader, Mobile Override hay WS/MS CronJob.

Môi trường đã chạy: namespace `crawler-testing`, deployment `cl-team-clickhouse-ynm-cl-eca-data-pusher-service-testing`, ClickHouse `eci_testing.product_item_histories_distributed`, Redis DB 1. Các lượt đầu chủ yếu build `1.14.0-a.18`; TC035 được retest trên a.19; TC008/039 được retest trên a.20. Trạng thái PASS của các case khác không tự chứng minh lại trên a.20.

## 2. Quy tắc đã dùng để chấm

1. `sold` hợp lệ trong message được ưu tiên; nếu thiếu/null mới dùng `total_sold` của message. **Sold trong message khác sold lịch sử trong Redis/ClickHouse.**
2. `local_sold` là giá trị dùng cho rule mới; `global_sold` không thay thế local khi local thiếu (xác nhận Dev cho TC003). Khi thiếu local, giữ sold message theo rule cũ.
3. Với history Redis/ClickHouse: khi `local_sold > 1000` và history `total_sold <= local_sold`, dùng local. Khi history lớn hơn local, chỉ đưa vào nhánh kiểm tra Abnormal nếu sold message có **dạng tròn `a×10^n`**, `a` là một chữ số 1–9, `n>2`. Sold không có dạng này giữ sold message và nối history bình thường. `12000` có thể chia hết cho 1000 nhưng **không** phải dạng tròn vừa nêu.
4. Shopee sold dạng tròn và local null → Abnormal; có local hợp lệ thì xét rule local/history. `PI_VOUCHER` có ngoại lệ Abnormal như TC015. Sold 0 và sold invalid được phân nhóm trước Normal.
5. Message cũ hơn hoặc bằng timestamp history bị bỏ. Với message được nối, kiểm `total_sold`, `last_total_sold`, `delta_sold`, `is_abnormal` ở ClickHouse và giá trị cache Redis. Abnormal không tham gia nối history từ nguồn cũ.
6. Status `PASSED` dưới đây phản ánh Sheet và xác nhận Dev/QA hiện có. Case `Need Confirm` còn câu hỏi business; `IGNORE` không tính là đã kiểm tích hợp.

**Nguồn:** [Wiki Dev bản hiện hành](https://wiki.younetco.com/pages/viewpage.action?pageId=330399843) (v10), [Google Sheet testcase](https://docs.google.com/spreadsheets/d/1YAyQnNkY5FlfhlLH8P9sWfw0LAWeygEjqhzzvbYqggk/edit?gid=1704880699), [test plan](../../../qa/test_plans/local/eci_ch_valid_sold_selection/TestPlan_ECI_CH_Valid_Sold_Selection.md). Test plan là bản lập theo Wiki v7/a.17 nên các đoạn còn nói về global/ngưỡng cũ là **lịch sử tài liệu**, không phải oracle hiện hành.

## 3. Kết quả tổng hợp

| Trạng thái Sheet | Số case | Ý nghĩa |
|---|---:|---|
| PASSED | 31 | Kết quả theo oracle đã được xác nhận. TC007 chỉ kiểm hàm; TC026 chưa kiểm event downstream. |
| Need Confirm | 2 | TC018, TC021: có actual nhưng chưa đủ quyết định business. |
| IGNORE | 6 | TC012, 023, 024, 028, 029, 033; mock-only hoặc cần môi trường cô lập. |

Không ghi `FAIL` hiện hành cho TC008/035/039: các report/fixture ban đầu mang oracle cũ. Với TC035, file report retest a.19 vẫn in `FAIL` vì so với expected **đã lỗi thời**; kết quả actual đã được Dev/QA chấp nhận theo định nghĩa `a×10^n`. Với TC008/039, dùng report a.20 bên dưới thay report a.18/a.19.

## 4. Evidence từng case

Mỗi link dẫn tới report trong workspace; các thư mục execution còn có input, precheck/after, log và cleanup tương ứng khi case chạy tích hợp. ID QA của từng case độc lập. Xem status cùng mức độ evidence, đừng chỉ xem dòng `PASS` trong report helper.

| TC | Mục đích | Evidence và kết quả chính | Trạng thái | File |
|---|---|---|---|---|
| 001 | [Positive] Ưu tiên sold khi input có cả hai số bán | Message `sold=1201`, `total_sold=2201`, lịch sử 999 → ghi 1201, last 999, delta 202; input `sold` được ưu tiên. | PASSED | [report](/Users/tranthanhlam/Documents/Codex/2026-11-10/l-1-ba-v-1-tester/outputs/CHSOLD-v9/executions/TC_CHSOLD_001_20261217/report.md) |
| 002 | [Edge] Dùng total_sold khi sold bị thiếu hoặc null | `sold` thiếu/null, `total_sold=1201`, Redis cũ 999 → hai PI đều dùng 1201; đã kiểm ClickHouse và Redis. | PASSED | [report](/Users/tranthanhlam/Documents/Codex/2026-11-10/l-1-ba-v-1-tester/outputs/CHSOLD-v9/executions/TC_CHSOLD_002_20261217/report.md) |
| 003 | [Edge] Phân biệt local_sold với global_sold | Redis cũ 5123: PI A `local=6789` → 6789; PI B thiếu local → giữ sold message 1201. `global_sold` không thay local. | PASSED | [report](/Users/tranthanhlam/Documents/Codex/2026-11-10/l-1-ba-v-1-tester/outputs/CHSOLD-v9/executions/TC_CHSOLD_003_20261217/report.md) |
| 004 | [Positive] Local lớn hơn lịch sử — cache hit | Redis cũ 5123 và DB cũ 900: chọn nhánh cache, total 6789, last 5123; không lấy nhầm DB. | PASSED | [report](/Users/tranthanhlam/Documents/Codex/2026-11-10/l-1-ba-v-1-tester/outputs/CHSOLD-v9/executions/TC_CHSOLD_004_20261217/report.md) |
| 005 | [Positive] Local lớn hơn lịch sử — DB hit | Redis miss, ClickHouse có lịch sử: chọn local 6789, nối last 5123; dữ liệu và cleanup khớp. | PASSED | [report](/Users/tranthanhlam/Documents/Codex/2026-11-10/l-1-ba-v-1-tester/outputs/CHSOLD-v9/executions/TC_CHSOLD_005_20261217/report.md) |
| 006 | [Edge] Local dưới 1000 khi có lịch sử | Biên local 1000/1001 đã quan sát và Dev xác nhận; case có 2 message và kiểm ClickHouse/Redis. | PASSED | [report](/Users/tranthanhlam/Documents/Codex/2026-11-10/l-1-ba-v-1-tester/outputs/CHSOLD-v9/executions/TC_CHSOLD_006_20261217/report.md) |
| 007 | [Edge] Phân biệt local 1000 và 1001 | Chỉ gọi hàm: old 1000, sold 1201; local 1000/1001 lần lượt cho 1000/1001. Không phải bằng chứng tích hợp. | PASSED | [report](/Users/tranthanhlam/Documents/Codex/2026-11-10/l-1-ba-v-1-tester/outputs/CHSOLD-v9/executions/TC_CHSOLD_007_20261217/report.md) |
| 008 | [Edge] Local trên 1000 khi sold cũ là 999 hoặc 1000 | Retest a.20: 4 PI old 999/1000 đều chọn local 1501; delta 502/501; ClickHouse và Redis khớp. Kết luận a.18 cũ đã lỗi thời. | PASSED | [report](/Users/tranthanhlam/Documents/Codex/2026-11-10/l-1-ba-v-1-tester/outputs/CHSOLD-v9/executions/TC_CHSOLD_008_20261218_a20_retest/report.md) |
| 009 | [Edge] Local thấp hơn, bằng hoặc cao hơn lịch sử | Local giảm/bằng/tăng so với old 5123; nhánh làm tròn đi Abnormal theo phân nhóm, các nhánh còn lại theo rule local; Dev đã xác nhận. | PASSED | [report](/Users/tranthanhlam/Documents/Codex/2026-11-10/l-1-ba-v-1-tester/outputs/CHSOLD-v9/executions/TC_CHSOLD_009_20261217/report.md) |
| 010 | [Negative] Local thiếu hoặc không phải số hợp lệ | Thiếu local hoặc local không dùng được → giữ sold message 1201, last 5123, delta -3922; Redis cập nhật 1201. | PASSED | [report](/Users/tranthanhlam/Documents/Codex/2026-11-10/l-1-ba-v-1-tester/outputs/CHSOLD-v9/executions/TC_CHSOLD_010_20261217/report.md) |
| 011 | [Edge] Local bằng 0, giảm, bằng và tăng | Old 5123, sold 1201, local 0/4001: actual Normal, dùng 1201; Dev/Wiki bổ sung điều kiện sold dạng tròn trước khi Abnormal. | PASSED | [report](/Users/tranthanhlam/Documents/Codex/2026-11-10/l-1-ba-v-1-tester/outputs/CHSOLD-v9/executions/TC_CHSOLD_011_20261217/report.md) |
| 012 | [Edge] Local là chuỗi số và số không hữu hạn | Kiểm hàm trực tiếp với local dạng chuỗi, NaN, Infinity; không push queue/ghi DB; case được loại khỏi phạm vi thực thi. | IGNORE | [report](/Users/tranthanhlam/Documents/Codex/2026-11-10/l-1-ba-v-1-tester/outputs/CHSOLD-v9/executions/TC_CHSOLD_012_20261217/report.md) |
| 013 | [Positive] Chưa có lịch sử thì ưu tiên local_sold | Chưa có history → hai PI chọn local và tạo history/cache mới; cleanup đã xác minh. | PASSED | [report](/Users/tranthanhlam/Documents/Codex/2026-11-10/l-1-ba-v-1-tester/outputs/CHSOLD-v9/executions/TC_CHSOLD_013_20261217/report.md) |
| 014 | [Edge] Đối chiếu rule với platform ngoài Shopee | Lazada old 5123, local 6789 → total 6789, last 5123; không phân biệt platform ở nhánh này theo xác nhận. | PASSED | [report](/Users/tranthanhlam/Documents/Codex/2026-11-10/l-1-ba-v-1-tester/outputs/CHSOLD-v9/executions/TC_CHSOLD_014_20261217/report.md) |
| 015 | [Edge] Kiểm tra ngoại lệ PI_VOUCHER khi có local_sold | `PI_VOUCHER` sold 1201, local 6789 vẫn Abnormal, total 1201, không nối history; Redis cũ không đổi. | PASSED | [report](/Users/tranthanhlam/Documents/Codex/2026-11-10/l-1-ba-v-1-tester/outputs/CHSOLD-v9/executions/TC_CHSOLD_015_20261217/report.md) |
| 016 | [Edge] Shopee sold tròn đi Abnormal | Shopee sold dạng tròn 1000/2000/10000 → Abnormal, giữ sold message, không nối last; Redis không đổi. | PASSED | [report](/Users/tranthanhlam/Documents/Codex/2026-11-10/l-1-ba-v-1-tester/outputs/CHSOLD-v9/executions/TC_CHSOLD_016_20261217/report.md) |
| 017 | [Negative] Sold không hợp lệ không tạo history mới | 3 message sold không hợp lệ không tạo history mới; Redis giữ nguyên. | PASSED | [report](/Users/tranthanhlam/Documents/Codex/2026-11-10/l-1-ba-v-1-tester/outputs/CHSOLD-v9/executions/TC_CHSOLD_017_20261217/report.md) |
| 018 | [Edge] Sold bằng 0 không bị thay bằng local_sold | Sold 0 và local 6789 trên `PI_BY_SHOP`/`PI_VOUCHER`: ClickHouse ghi zero, last null, Redis giữ 5123. Cần chốt ý nghĩa bước `End` trong Wiki. | Need Confirm | [report](/Users/tranthanhlam/Documents/Codex/2026-11-10/l-1-ba-v-1-tester/outputs/CHSOLD-v9/executions/TC_CHSOLD_018_20261217/report.md) |
| 019 | [Negative] Bỏ record có thời gian bằng hoặc cũ hơn lịch sử | Message timestamp bằng hoặc cũ hơn history không tạo row mới và không sửa Redis. | PASSED | [report](/Users/tranthanhlam/Documents/Codex/2026-11-10/l-1-ba-v-1-tester/outputs/CHSOLD-v9/executions/TC_CHSOLD_019_20261217/report.md) |
| 020 | [Positive] Nối hai record cùng PI theo thời gian crawl | Trong cùng batch, gửi t2 trước t1; history nối theo crawled_date: t1 6789←5123, t2 7001←6789; Redis cuối 7001. | PASSED | [report](/Users/tranthanhlam/Documents/Codex/2026-11-10/l-1-ba-v-1-tester/outputs/CHSOLD-v9/executions/TC_CHSOLD_020_20261217/report.md) |
| 021 | [Edge] So kết quả khi cùng dữ liệu được gộp và tách batch | Cùng dữ liệu t1/t2 nhưng gộp batch A cho t2 Normal 5501, tách batch B cho t2 Abnormal 6000; cần chốt tính nhất quán theo ranh giới batch. | Need Confirm | [report](/Users/tranthanhlam/Documents/Codex/2026-11-10/l-1-ba-v-1-tester/outputs/CHSOLD-v9/executions/TC_CHSOLD_021_20261217/report.md) |
| 022 | [Positive] Hai PI trong cùng batch không dùng nhầm lịch sử | Hai PI độc lập cho total/last/delta 6789/5123/1666 và 1903/1901/2; không lẫn history. Chưa chứng minh chắc cùng internal batch. | PASSED | [report](/Users/tranthanhlam/Documents/Codex/2026-11-10/l-1-ba-v-1-tester/outputs/CHSOLD-v9/executions/TC_CHSOLD_022_20261217/report.md) |
| 023 | [Edge] Kiểm liên kết tại giới hạn lookback | Mock hàm biên lookback 90 ngày; không chạy queue/DB/Redis, được loại khỏi phạm vi thực thi. | IGNORE | [report](/Users/tranthanhlam/Documents/Codex/2026-11-10/l-1-ba-v-1-tester/outputs/CHSOLD-v9/executions/TC_CHSOLD_023_20261217/report.md) |
| 024 | [Negative] Lịch sử thiếu sold hoặc thiếu thời gian | Mock history thiếu sold/timestamp; không chạy service, được loại khỏi phạm vi thực thi. | IGNORE | [report](/Users/tranthanhlam/Documents/Codex/2026-11-10/l-1-ba-v-1-tester/outputs/CHSOLD-v9/executions/TC_CHSOLD_024_20261217/report.md) |
| 025 | [Positive] Giữ đúng giá và identity khi đổi sold sang local_sold | Đổi sold sang local vẫn giữ shop/source/type và field giá; ClickHouse, Redis khớp. | PASSED | [report](/Users/tranthanhlam/Documents/Codex/2026-11-10/l-1-ba-v-1-tester/outputs/CHSOLD-v9/executions/TC_CHSOLD_025_20261217/report.md) |
| 026 | [Positive] Thay title vẫn phát đúng nhánh khi có đổi sold | Sold và title_hash mới đúng trong Redis; chưa kiểm trực tiếp event downstream `title_changed`/`title_miss`. | PASSED | [report](/Users/tranthanhlam/Documents/Codex/2026-11-10/l-1-ba-v-1-tester/outputs/CHSOLD-v9/executions/TC_CHSOLD_026_20261217/report.md) |
| 027 | [Edge] Gửi lại cùng record không làm sai số bán hoặc cache | Replay cùng record: ClickHouse vẫn một logical history, Redis giữ total 6789. | PASSED | [report](/Users/tranthanhlam/Documents/Codex/2026-11-10/l-1-ba-v-1-tester/outputs/CHSOLD-v9/executions/TC_CHSOLD_027_20261217/report.md) |
| 028 | [Negative] Phục hồi sau lỗi ghi ClickHouse | Chưa chạy vì cần stack cô lập để gây lỗi ghi ClickHouse, kiểm retry/ACK. | IGNORE | [report](/Users/tranthanhlam/Documents/Codex/2026-11-10/l-1-ba-v-1-tester/outputs/CHSOLD-v9/executions/TC_CHSOLD_028_20261217/report.md) |
| 029 | [Negative] Phục hồi sau lỗi cập nhật Redis | Chưa chạy vì cần stack cô lập để gây lỗi Redis, kiểm retry/ACK. | IGNORE | [report](/Users/tranthanhlam/Documents/Codex/2026-11-10/l-1-ba-v-1-tester/outputs/CHSOLD-v9/executions/TC_CHSOLD_029_20261217/report.md) |
| 030 | [Edge] Cache hết hạn thì lấy lịch sử từ ClickHouse | TTL Redis hết hạn → lấy history ClickHouse 5123, output 6789/5123/1666, tạo cache mới. | PASSED | [report](/Users/tranthanhlam/Documents/Codex/2026-11-10/l-1-ba-v-1-tester/outputs/CHSOLD-v9/executions/TC_CHSOLD_030_20261217/report.md) |
| 031 | [Positive] Chọn lần crawl gần nhất khi có nhiều lịch sử | ClickHouse có 2 history: chọn lần crawl gần nhất 5123 làm last, không chọn row cũ 900. | PASSED | [report](/Users/tranthanhlam/Documents/Codex/2026-11-10/l-1-ba-v-1-tester/outputs/CHSOLD-v9/executions/TC_CHSOLD_031_20261217/report.md) |
| 032 | [Edge] Cùng giờ crawl, chọn bản cập nhật mới nhất | Hai version cùng crawled_date, `updated_date` khác: chọn bản mới sold 5123; last 5123, total 6789. | PASSED | [report](/Users/tranthanhlam/Documents/Codex/2026-11-10/l-1-ba-v-1-tester/outputs/CHSOLD-v9/executions/TC_CHSOLD_032_20261217/report.md) |
| 033 | [Edge] Kiểm tra giới hạn Int32 của local_sold | Chưa chạy do dữ liệu tràn Int32 và retry/ACK cần stack cô lập. | IGNORE | [report](/Users/tranthanhlam/Documents/Codex/2026-11-10/l-1-ba-v-1-tester/outputs/CHSOLD-v9/executions/TC_CHSOLD_033_20261217/report.md) |
| 034 | [Positive] PI_DETAIL có local cao hơn lịch sử | `PI_DETAIL` old 5123, local 6789 → total 6789, delta 1666. | PASSED | [report](/Users/tranthanhlam/Documents/Codex/2026-11-10/l-1-ba-v-1-tester/outputs/CHSOLD-v9/executions/TC_CHSOLD_034_20261217/report.md) |
| 035 | [Edge] Phân biệt sold tròn nghìn với sold tròn trăm | Retest a.19: sold 1100/1200/12000/15000 đều Normal. Theo định nghĩa đã chốt `a×10^n` với a một chữ số, không case nào thuộc dạng tròn. Fixture expected cũ cho 12000/15000 không còn hiệu lực. | PASSED | [report](/Users/tranthanhlam/Documents/Codex/2026-11-10/l-1-ba-v-1-tester/outputs/CHSOLD-v9/executions/TC_CHSOLD_035_20261218_retest/report.md) |
| 036 | [Edge] Sold tròn có local hợp lệ | Sold tròn 2000 có local hợp lệ 6789: hai nhánh Redis/ClickHouse đều chọn local 6789, last 5123. | PASSED | [report](/Users/tranthanhlam/Documents/Codex/2026-11-10/l-1-ba-v-1-tester/outputs/CHSOLD-v9/executions/TC_CHSOLD_036_20261217/report.md) |
| 037 | [Edge] Local giảm khi sold tròn | Sold tròn 2000, local giảm 4001 < old 5123: hai nhánh Abnormal, total 2000, không nối last; Redis không cập nhật. | PASSED | [report](/Users/tranthanhlam/Documents/Codex/2026-11-10/l-1-ba-v-1-tester/outputs/CHSOLD-v9/executions/TC_CHSOLD_037_20261217/report.md) |
| 038 | [Edge] Local giảm khi sold không tròn | Sold không tròn 1201, local 4001 < old 5123: hai nhánh Normal, giữ sold message 1201, nối last 5123; phù hợp điều kiện bổ sung về sold tròn. | PASSED | [report](/Users/tranthanhlam/Documents/Codex/2026-11-10/l-1-ba-v-1-tester/outputs/CHSOLD-v9/executions/TC_CHSOLD_038_20261217/report.md) |
| 039 | [Edge] Sold tròn chỉ có global_sold | Retest a.20: sold tròn 2000, local null, global 6789; cả Redis hit/ClickHouse hit đều Abnormal, total 2000, last null, Redis cũ giữ nguyên/không tạo key. | PASSED | [report](/Users/tranthanhlam/Documents/Codex/2026-11-10/l-1-ba-v-1-tester/outputs/CHSOLD-v9/executions/TC_CHSOLD_039_20261218_a20_retest/report.md) |

## 5. Các điểm cần theo dõi

- **TC018:** cần Dev/BA xác nhận ZeroSold `sold=0` có ghi history ClickHouse nhưng không update Redis như actual, dù sơ đồ có chữ `End`.
- **TC021:** cần xác nhận business có chấp nhận cùng chuỗi input cho kết quả khác nhau khi gộp/tách batch hay không; trước khi kết luận thêm cần chứng minh ranh giới internal batch trong log.
- **TC007, TC023, TC024:** evidence là gọi hàm/mock, không phải queue → Pusher → DB/Redis. TC007 được Sheet chấm PASSED ở phạm vi hàm.
- **TC022:** đã chứng minh không lẫn history giữa hai PI; chưa có bằng chứng chắc chắn rằng Pusher đặt hai PI trong cùng internal batch.
- **TC026:** đã kiểm title hash và sold/cache; chưa kiểm trực tiếp event title downstream.
- **TC028/029/033:** không chạy fault injection/overflow trên testing dùng chung. Muốn mở lại cần profile Pusher, queue, Redis và ClickHouse cô lập cùng contract retry/ACK.
- **Build candidate:** retest a.20 mới có TC008 và TC039. Nếu release yêu cầu regression đầy đủ trên a.20 thì cần chạy lại các case trọng yếu trên build đó.

## 6. Cách đọc và tái hiện evidence

1. Mở testcase trên Sheet để đọc Test Data/Expected/Actual mới nhất.
2. Mở `report.md` trong hàng case; đối chiếu `before/after`, `pusher_log_filtered.txt`, `cleanup_after.json` cùng thư mục khi có. Với TC008/039 dùng thư mục `a20_retest`; TC035 dùng `retest` và áp dụng oracle `a×10^n`.
3. So PI ID và `crawled_date` trong message với ClickHouse. So `total_sold` output với sold **message**, `local_sold`, và `total_sold` **lịch sử** theo đúng nhánh Redis/ClickHouse.
4. Kiểm Redis sau xử lý: Normal cập nhật cache; Abnormal/ZeroSold trong các case này giữ cache cũ hoặc không tạo key. Đọc cleanup để chắc case không ảnh hưởng lần sau.
5. Nếu rerun, dùng fixture ID riêng và xác nhận precheck trống; không suy từ một report cũ rằng build mới cũng đã pass.

Báo cáo này là snapshot kỹ thuật và quyết định đã ghi trên Sheet, không thay thế sign-off release cho toàn bộ ECI hoặc WS/MS.

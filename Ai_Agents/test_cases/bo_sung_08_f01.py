import csv
import json
from pathlib import Path

ROOT = Path('/Users/tranthanhlam/YNM-testing/Ai_Agents/test_cases')
SOURCE = ROOT / 'TestCases_08-F01_Mobile_Price_WS_MS.json'
OUT = ROOT / 'TestCases_08-F01_Mobile_Price_WS_MS_BoSung_056-078.csv'
COMBINED = ROOT / 'TestCases_08-F01_Mobile_Price_WS_MS_DayDu_78.csv'
HEADERS = ['TEST CASE ID', 'MODULE/FEATURE', 'TEST NAME', 'PRE-CONDITION', 'TEST STEPS', 'TEST DATA', 'EXPECTED RESULT']

def case(n, module, name, pre, steps, data, expected):
    return [f'TC_MOBILE_{n:03d}', module, name, pre, steps, data, expected]

extra = [
    case(56, 'Danh sách PI và hiệu lực', '[High] [Edge] Giá mobile trước ngày bắt đầu không kích hoạt chế độ mobile',
         'PI có record mobile hợp lệ trước ngày bắt đầu áp dụng; sau ngày bắt đầu chưa có record hợp lệ.',
         '1. Seed ngày bắt đầu và các record mobile trước/sau mốc.\n2. Chạy kỳ chứa ba ngày test.\n3. Đối chiếu giá ngày và nguồn giá.',
         'start=08/10; mobile 07/10=80.000; mobile 10/10=100.000; web 08–09/10=150.000',
         '08–09/10 vẫn dùng giá web 150.000; chỉ từ 10/10 mới dùng mobile 100.000. Record 07/10 không kích hoạt hoặc làm nguồn suy giá. (Need Confirm: Dev list hiện tại không lưu start date.)'),
    case(57, 'Danh sách PI và hiệu lực', '[High] [Negative] Đổi danh sách PI không tự tính lại kỳ đã chốt',
         'PIW tuần cũ đã tính xong trước khi PI được thêm hoặc bớt khỏi danh sách.',
         '1. Chụp PIW và history của kỳ đã chốt.\n2. Thêm hoặc bớt PI khỏi list tại ngày hiện tại.\n3. Chạy kỳ mới; so lại kỳ cũ và kỳ mới.',
         'PIW cũ=tuần 04–10/10; đổi list=12/10; mobile và web có giá khác nhau',
         'PIW kỳ cũ và history đã chốt không tự đổi chỉ vì thao tác list; kỳ mới áp đúng ngày hiệu lực. (Need Confirm: Dev cần có lịch sử start/end.)'),
    case(58, 'Giá mobile thực tế', '[High] [Edge] Gộp giá variant từ hai loại record mobile trong cùng ngày',
         'Một PI có record từ hai nhánh details mobile trong cùng ngày, mỗi nhánh chứa giá hợp lệ khác nhau.',
         '1. Seed hai loại record vào variant history cùng PI/ngày.\n2. Chạy Mobile Override.\n3. So tập giá đầu vào và giá ngày.',
         'record nhánh variant: 80.000, 100.000; record nhánh voucher: 200.000; sold=10',
         'Giá ngày theo BA=(80.000+200.000)/2=140.000; GMV=1.400.000. Không bỏ một nhánh hoặc trung bình ba giá. (Need Confirm: Dev đang average mọi variant.)'),
    case(59, 'Giá suy ra và ngày miss', '[High] [Edge] Ngày suy giá lấy giá niêm yết từ crawl thường',
         'PI đã dùng mobile; ngày test không có giá mobile; crawl thường có giá niêm yết ngày test.',
         '1. Seed giá mobile thật ngày trước và giá gốc crawl thường ngày test.\n2. Chạy kỳ.\n3. So giá bán suy ra, giá niêm yết ngày, avg_price và avg_discount.',
         '07/10 mobile sell=100.000/original=120.000; 08/10 không mobile; web original=150.000',
         'Giá bán suy ra 08/10=100.000. Giá niêm yết 08/10, avg_price và avg_discount theo rule BA sau khi chốt BR-10. (Need Confirm: BA còn TBD; Dev hiện suy cả giá niêm yết từ ngày mobile trước.)'),
    case(60, 'Tính WS/MS và abnormal', '[High] [Edge] Làm sạch số bán không đổi khi bật giá mobile',
         'Có PI trong list và PI đối chứng ngoài list với cùng chuỗi lũy kế; chuỗi có số 0, số tròn Shopee và số buff.',
         '1. Seed cùng lịch sử lũy kế cho hai PI, chỉ khác giá/list.\n2. Chạy Detect và WS.\n3. So số bán ngày đã làm sạch và cờ invalid.',
         'Shopee: 950 → 0 → 1.000 → 970 → 980; giá mobile=100.000',
         'Quy tắc loại số 0, số tròn và buff cho PI trong list giống PI đối chứng; chỉ giá dùng tính GMV thay đổi. Ngày miss vẫn bị loại theo BR-07.'),
    case(61, 'Tính WS/MS và abnormal', '[High] [Edge] Kỳ toàn ngày miss không chạy rule abnormal theo giá',
         'PI đã kích hoạt mobile từ trước; cả kỳ không có giá thật hoặc giá suy ra; web history có giá cực trị.',
         '1. Seed history đủ ngày nhưng không có mobile trong 90 ngày.\n2. Chạy kỳ.\n3. Xem cờ abnormal và log rule giá.',
         '7 ngày miss; web sell=100.000 ở 6 ngày, 20.000.000 ở 1 ngày',
         'Không đánh abnormal theo giá từ các giá web của ngày miss; kỳ không có ngày giá hợp lệ nên rule giá không được xét. Kết quả PIW toàn miss theo quyết định NC-03.'),
    case(62, 'Tính WS/MS và abnormal', '[High] [Positive] Giá mobile vượt ngưỡng làm bật abnormal dù giá web ổn định',
         'PI có đủ ngày hợp lệ để chạy rule giá; giá web các ngày không vượt ngưỡng; giá mobile có một ngày cực trị.',
         '1. Seed 7 ngày web ổn định và 7 giá ngày mobile.\n2. Chạy WS.\n3. So abnormal_count và abnormal với tỷ lệ giá mobile.',
         'web=100.000/ngày; mobile=100.000 ở 6 ngày, 1.100.000 ở 1 ngày; ratio=11',
         'Rule giá dùng giá mobile; ratio 11 > 10 nên PIW abnormal=1 và abnormal_count tăng theo rule hiện hành. Không dùng web ổn định để bỏ cờ.'),
    case(63, 'Lịch chạy và khóa tháng', '[High] [Edge] Tuần vắt tháng có đa số ngày tháng mới vẫn được chỉnh',
         'Tháng cũ đã khóa; tuần trước vắt tháng, ít nhất 4/7 ngày thuộc tháng mới.',
         '1. Seed tuần vắt tháng và lỗi số buff sau ngày 01.\n2. Chạy Detect ở dateRun phù hợp.\n3. So history trước/sau mốc và Solr tuần trước.',
         'prevWeek=29/11–05/12/2026; buffFrom=01/12; 5/7 ngày thuộc tháng mới; readjustable=true',
         '29–30/11 chỉ đọc làm mốc, không bị sửa; các ngày 01–05/12 được chỉnh theo rule; Solr tuần trước được cập nhật vì readjustable=true.'),
    case(64, 'Lịch chạy và khóa tháng', '[High] [Negative] Tuần trước nằm trọn tháng đã khóa không bị Detect sửa',
         'MS tháng trước đã chốt; toàn bộ tuần trước thuộc tháng đó và có dữ liệu có thể kích hoạt buff.',
         '1. Chụp history và PIW của tuần đã khóa.\n2. Chạy DAG đầu tháng.\n3. So history, cờ abnormal và Solr tuần trước.',
         'dateRun=09/11/2026; prevWeek=25–31/10; tháng 10 đã chốt',
         'Detect không sửa last_total_sold/is_abnormal và không ghi/xóa Solr của tuần 25–31/10; tuần vừa qua vẫn xử lý.'),
    case(65, 'Lịch chạy và khóa tháng', '[High] [Edge] Ngày 03 chốt tháng vẫn xử lý tuần cuối tháng',
         'Ngày 03 chưa có job DONE; tuần cuối tháng có số buff cần Detect sửa trước khi MS chốt.',
         '1. Seed buff ở tuần cuối tháng.\n2. Chạy DAG ngày 03.\n3. So tuần cuối, PIM tháng và thứ tự job.',
         'dateRun=03/11/2026; tháng chốt=10/2026; tuần cuối tháng có last_total_sold cần sửa',
         'Detect xử lý tuần cuối tháng với readjustable=true/buffFrom đầu tuần; PIM tháng 10 dùng số sau sửa; Mobile đã hoàn tất trước Detect.'),
    case(66, 'Lịch chạy và khóa tháng', '[Medium] [Edge] Ngày 01 là thứ Hai chỉ chạy tuần và tháng 2 đủ ngày',
         'Có thể chạy dateRun giả lập; không có job DONE cùng dateRun.',
         '1. Chạy dateRun 01/02/2027.\n2. Chạy dateRun 03/03/2027 trên fixture tháng 2.\n3. So khoảng Mobile và kỳ PIW/PIM.',
         '01/02/2027=thứ Hai; 03/03/2027=ngày chốt tháng 02, 28 ngày',
         '01/02 chỉ chạy weekly, không tạo PIM tháng 1; 03/03 chạy monthly tháng 2 đúng 01–28/02, Mobile xử lý đến 02/03.'),
    case(67, 'ClickHouse và chạy lại', '[High] [Edge] Dùng version mới nhất khi ClickHouse chưa merge',
         'Cùng PI/crawled_date có nhiều version product_item_histories với updated_date khác nhau; CH chưa merge.',
         '1. Seed hai version có giá/số bán khác nhau.\n2. Chạy Override và Calculate.\n3. So latest history và PIW với version mới.',
         'crawled_date=08/10; version cũ updated=09:00, sell=150.000; version mới updated=10:00, sell=120.000',
         'Mỗi PI/ngày chỉ dùng version updated_date mới nhất trước khi override; không đếm hai version thành hai ngày hoặc nhân đôi sold/GMV.'),
    case(68, 'ClickHouse và chạy lại', '[High] [Positive] Override giữ đủ cột giá gốc và xóa giá variant web',
         'History web của PI có đủ sáu cột giá và các cột số bán/cờ trước override.',
         '1. Chụp toàn bộ cột history trước chạy.\n2. Chạy Override lần đầu.\n3. So latest version từng cột.',
         'price/price_1/price_2=180/170/160 nghìn; sell_price/sell_price_1/sell_price_2=150/140/130 nghìn; mobile=100 nghìn',
         'Sáu trường *_old bằng giá web tương ứng; latest sell_price/price theo mobile; price_1/2 và sell_price_1/2 NULL theo Dev; total_sold, last_total_sold, is_abnormal và cột không liên quan giữ nguyên. (Need Confirm: BA muốn lưu Derived Mobile Price riêng.)'),
    case(69, 'ClickHouse và chạy lại', '[Medium] [Edge] Giá web gốc NULL không bị thay bằng giá mobile trong *_old',
         'History web ban đầu có giá bán NULL; override và force rerun đều có thể chạy.',
         '1. Seed web sell_price=NULL và mobile sell hợp lệ.\n2. Chạy Override.\n3. Thêm version mobile mới rồi force rerun, so sell_price_old.',
         'web sell_price=NULL; mobile lượt 1=100.000; mobile lượt 2=120.000',
         'sell_price_old vẫn NULL sau cả hai lượt; không copy giá mobile 100.000/120.000 thành web gốc.'),
    case(70, 'ClickHouse và chạy lại', '[High] [Edge] Job DONE chặn lần chạy lại nhưng force rerun xử lý dữ liệu mới',
         'Job dateRun đã DONE; sau đó có variant history mới làm giá ngày thay đổi.',
         '1. Chạy lại cùng dateRun bình thường.\n2. So job/log và history.\n3. Chạy với START_FROM_SCRATCH trong môi trường test; so history.',
         'dateRun=12/10; giá cũ=100.000; variant mới khiến giá=120.000',
         'Lần chạy thường thoát do DONE, không ghi version; force rerun xét lại ngày và ghi version khi giá đổi, giữ *_old từ lần đầu. (Need Confirm: BA BR-12 yêu cầu giữ giá đã chốt khi tính lại tuần.)'),
    case(71, 'ClickHouse và chạy lại', '[High] [Edge] Crawler ghi version web sau override được xử lý ở lượt Mobile kế tiếp',
         'Một ngày đã có version MOBILE_ACTUAL; crawler sau đó ghi version mới hơn với price_source=NULL.',
         '1. Chạy Override và chụp latest.\n2. Seed version web mới hơn từ crawler.\n3. Chạy Mobile cho cùng ngày ở lượt kế; so latest và *_old.',
         'ngày=08/10; mobile=100.000; web mới=160.000; updated_date web > mobile cũ',
         'Trước lượt Mobile kế, latest là web; sau lượt Mobile kế, latest lại dùng 100.000/MOBILE_ACTUAL. Giá web gốc trong *_old phản ánh version web mới theo Dev; đối soát kỳ tính trong khoảng giữa hai lượt. (Need Confirm: BA cần chốt cách lưu không ghi đè.)'),
    case(72, 'Vận hành và lỗi', '[High] [Edge] Hết timeout Airflow retry từ offset đã lưu',
         'Job có nhiều batch; execution timeout và retry cấu hình ở môi trường test.',
         '1. Đặt timeout ngắn để mô phỏng kill sau batch đầu.\n2. Quan sát jobs/Airflow và trạng thái downstream.\n3. Cho retry hoàn tất rồi so output.',
         'batch_size=2; 5 PI; timeout test=1 phút; dateRun chưa DONE',
         'Khi timeout, Mobile task fail và Detect/Calculate chưa chạy; retry tiếp tục từ dateIndex/piOffset đã lưu; cuối cùng đủ PI/ngày đúng một lần.'),
    case(73, 'Vận hành và lỗi', '[Medium] [Edge] Quy mô 6.000 PI hoàn tất trước timeout vận hành',
         'Môi trường gần production có dữ liệu history thực tế cho khoảng 2.000 PI mỗi sàn và cấu hình batch/timeout mục tiêu.',
         '1. Chạy dry run rồi chạy thật kỳ monthly đủ dữ liệu.\n2. Ghi thời gian, số batch, inserted/skipped và lỗi.\n3. So mốc deadline WS và timeout.',
         'Shopee/Lazada/TikTok ~2.000 PI/sàn; batch_size=500; timeout=60 phút; kỳ monthly có thể tới 33 ngày',
         'Job xử lý đủ PI/ngày, không timeout quá 60 phút và không bỏ sót batch; WS sẵn sàng trước mốc 10:00 thứ Hai theo BA. Ghi số đo thực tế, không suy từ dry run.'),
    case(74, 'Tích hợp 3 sàn và regression', '[Medium] [Positive] Market Insight, Product Management và export dùng kết quả PIW/PIM mới',
         'Một PI trong list có PIW/PIM mới đã lên Solr; người test có quyền xem hai màn hình và Data Export.',
         '1. Chụp PIW/PIM trong Solr.\n2. Xem PI trên Market Insight và Product Management.\n3. Export cùng kỳ và so sold/GMV/giá.',
         'PI test có mobile=100.000 khác web=150.000; kỳ có sold=10',
         'Các bề mặt dùng PIW/PIM hiển thị/export cùng sold, GMV và giá với Solr đã chốt; không lấy giá web 150.000 cho kỳ mobile.'),
    case(75, 'Tích hợp 3 sàn và regression', '[Medium] [Negative] Cờ gift và Restricted Industries không đổi vì Mobile Override',
         'Có PI gift và PI thuộc ngành bị khóa trong kỳ; snapshot trạng thái trước khi bật override.',
         '1. Chụp gift và trạng thái ngành của PIW/PIM trước chạy.\n2. Bật override cho PI và chạy cùng dữ liệu.\n3. So cờ/trạng thái và khả năng sync.',
         'gift PI có title chứa từ khóa gift; PI ngành bị khóa có mobile/web khác giá',
         'Logic giá mobile không tự đổi cờ gift hoặc mở khóa sync của Restricted Industries; các rule cũ vẫn áp riêng cho hai PI.'),
    case(76, 'Vận hành và lỗi', '[High] [Positive] Tính lại ad hoc PI lỗi đọc giá sau khi sửa nguồn',
         'Lượt tính kỳ trước có PI-A lỗi đọc giá và không có PIW/PIM; PI-B thành công; member đã khắc phục nguồn giá PI-A.',
         '1. Chụp cảnh báo Slack và trạng thái PI-A/PI-B.\n2. Chạy ad hoc đúng PI-A và kỳ.\n3. So PIW/PIM, cảnh báo và dữ liệu PI-B.',
         'PI-A lỗi đọc ở lượt đầu; kỳ tuần YYYYWW hoặc tháng YYYYMM; PI-B đã có doc',
         'PI-A có PIW/PIM đúng sau ad hoc; PI-B không bị tính sai/nhân bản; bằng chứng lỗi đầu được giữ để truy vết. (Need Confirm: Dev cần cung cấp lệnh ad hoc và xử lý cảnh báo.)'),
    case(77, 'Giá mobile thực tế', '[High] [Edge] Cùng variant có hai version giá trong một ngày',
         'Một variant có hai row cùng ngày, giá và updated_date khác nhau; một variant khác có giá cố định.',
         '1. Seed hai version của variant A và một row variant B.\n2. Chạy Mobile Override.\n3. So tập giá ngày và output.',
         'A 09:00=80.000, A 10:00=120.000; B=200.000; cùng ngày VN',
         'Theo BA gộp mọi record: giá ngày=(80.000+200.000)/2=140.000. Nếu Dev chỉ dùng latest A thì ra 160.000; đánh Need Confirm theo NC-01, chưa PASS khi chưa chốt cách dùng version.'),
    case(78, 'Tính WS/MS và abnormal', '[High] [Positive] PIM tính đủ sold GMV và giá trung bình từ ngày có giá',
         'PI có hai ngày giá mobile hợp lệ trong tháng, một ngày miss và các ngày khác không có history.',
         '1. Seed số bán/giá cho hai ngày hợp lệ và ngày miss.\n2. Chạy monthly ngày 03.\n3. So từng field PIM với bảng tính tay.',
         'D1 sold=10, sell=100.000, original=125.000; D2 sold=1, sell=200.000, original=250.000; D3 miss sold=50',
         'PIM sold=11, gmv=1.200.000, sell_price≈109.090,91, avg_sell_price=150.000, avg_price=187.500, avg_discount=20%; D3 không tham gia. (Need Confirm: bước làm tròn NC-10.)'),
]

assert len(extra) == 23
assert [r[0] for r in extra] == [f'TC_MOBILE_{n:03d}' for n in range(56, 79)]
base = json.loads(SOURCE.read_text())['rows']
assert len(base) == 55
assert set(r[0] for r in base).isdisjoint(r[0] for r in extra)
for path, rows in [(OUT, extra), (COMBINED, base + extra)]:
    with path.open('w', newline='', encoding='utf-8-sig') as f:
        writer = csv.writer(f)
        writer.writerow(HEADERS)
        writer.writerows(rows)
print(f'extra={len(extra)} combined={len(base)+len(extra)}')
print(OUT)
print(COMBINED)

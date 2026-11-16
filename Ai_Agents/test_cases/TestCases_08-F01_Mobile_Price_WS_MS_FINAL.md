# Test cases 08-F01 — bản chốt thiết kế 09/11/2026

82 case. OPEN nghĩa là chưa chạy. Các mục Need Confirm chưa đủ cơ sở ký PASS/FAIL cuối cùng.

PI = sản phẩm; variant/SKU = phân loại hàng; WS/PIW = kết quả tuần; MS/PIM = kết quả tháng; ACTUAL = giá từ mobile thật; INFERRED = giá suy từ các ngày crawl thật; miss = đã kích hoạt mobile nhưng không có giá ngày và không có giá thật trong 90 ngày trước.

Dữ liệu đều là fixture kiểm soát. Các ngày không nêu riêng phải được cô lập để không ảnh hưởng giá/kỳ. Chuẩn bị lũy kế nền đã làm sạch khi fixture ghi sold ngày. Với giá đồng, dấu chấm tách nghìn và dấu phẩy thập phân. Timestamp không ghi UTC là giờ VN.

Giữ ID cũ; 027→008,030→036,056→002,058→009,068→039. Thêm079–087 cho các hành vi tách riêng và coverage còn thiếu.

## TC_MOBILE_001 — [High] [Negative] PI Việt Nam ngoài danh sách giữ cách tính giá cũ

**Module:** Danh sách PI và hiệu lực

**Trạng thái:** OPEN · High · Functional · LAMTT

**Điều kiện:** Có PI Việt Nam không nằm trong Mobile Price PI List; cùng ngày có giá web và giá variant mobile để phân biệt hai cách tính.

**Các bước:**

1. Chụp danh sách PI và hai nguồn giá của ngày test.
2. Chạy kỳ WS chứa ngày test.
3. Đọc giá ngày và PIW của PI đó.

**Test Data:**

- dateRun=2026-10-12
- ngày=2026-10-08
- giá web=220.000
- giá mobile=80.000/200.000
- số bán=10

**Expected Result:**

- PI dùng giá ngày 220.000 và GMV ngày 2.200.000 theo logic cũ
- job không đổi history của PI này, price_source vẫn NULL.

## TC_MOBILE_002 — [High] [Edge] PI vừa thêm nhưng chưa có giá mobile hợp lệ vẫn dùng giá cũ

**Module:** Danh sách PI và hiệu lực

**Trạng thái:** OPEN · High · Functional · LAMTT

**Điều kiện:** PI bắt đầu áp dụng ngày 08/10; giá mobile hợp lệ đầu tiên sau mốc này là ngày 10/10. Chạy từng biến thể trên PI riêng.

**Các bước:**

1. Chuẩn bị biến thể A: không có giá mobile trước start, 08–09/10 chỉ có giá 0/NULL.
2. Chuẩn bị biến thể B: có giá mobile ngày 07/10, không có giá mobile 08–09/10.
3. Chạy WS ngày 12/10 cho hai PI.
4. Đối chiếu giá ngày 08–10/10 của từng PI.

**Test Data:**

- start=2026-10-08
- A: 08–09/10 mobile=0/NULL
- B: mobile 07/10=80.000, 08–09/10 không có record
- Cả hai: mobile 10/10=100.000
- web 08/10=120.000, 09/10=130.000
- sold=10/ngày

**Expected Result:**

- Cả A và B: 08/10 dùng 120.000, 09/10 dùng 130.000, vẫn cộng sold/GMV
- 10/10 bắt đầu dùng mobile 100.000
- Record trước start không kích hoạt chế độ mobile
- Need Confirm: Dev chưa mô tả start date và hiện dùng NONE khi không có mobile.

## TC_MOBILE_003 — [High] [Positive] Ngày có giá mobile hợp lệ đầu tiên chuyển sang giá mobile

**Module:** Danh sách PI và hiệu lực

**Trạng thái:** OPEN · High · Functional · LAMTT

**Điều kiện:** PI đã vào danh sách ngày 08/10; ngày 10/10 là record mobile hợp lệ đầu tiên kể từ khi thêm.

**Các bước:**

1. Ghi giá web và hai giá variant của 10/10.
2. Chạy WS ngày 12/10.
3. Đối chiếu giá ngày và GMV 10/10.

**Test Data:**

- start=2026-10-08
- ngày=2026-10-10
- mobile=80.000/200.000
- web=220.000
- sold=10

**Expected Result:**

- Từ 10/10 giá ngày=140.000
- GMV ngày=1.400.000
- Không lấy giá web 220.000
- Need Confirm: cần cơ chế xác định ngày bắt đầu dùng mobile theo hiệu lực list.

## TC_MOBILE_004 — [High] [Edge] Ngày kết thúc còn dùng mobile, ngày kế tiếp quay về giá cũ

**Module:** Danh sách PI và hiệu lực

**Trạng thái:** OPEN · High · Functional · LAMTT

**Điều kiện:** PI từng có mobile hợp lệ, thuộc danh sách đến hết 08/10 và đã bị bớt khỏi danh sách sau ngày này.

**Các bước:**

1. Chuẩn bị hai ngày 08 và 09/10 với giá web/mobile khác nhau.
2. Chạy WS ngày 12/10.
3. Đối chiếu giá của từng ngày trong PIW.

**Test Data:**

- end=2026-10-08
- 08/10 mobile=100.000, web=150.000
- 09/10 mobile=90.000, web=160.000
- sold=10/ngày

**Expected Result:**

- 08/10 dùng 100.000
- 09/10 dùng 160.000
- kỳ cộng cả hai ngày theo đúng giá riêng.
- Need Confirm: Dev list hiện tại chưa lưu end date.

## TC_MOBILE_005 — [High] [Edge] Bớt rồi thêm lại PI không tái dùng record mobile cũ để kích hoạt

**Module:** Danh sách PI và hiệu lực

**Trạng thái:** OPEN · High · Functional · LAMTT

**Điều kiện:** PI đã từng có mobile hợp lệ, bị bớt, rồi có ngày bắt đầu áp dụng mới; chưa có giá mobile kể từ lần thêm lại.

**Các bước:**

1. Chuẩn bị các khoảng hiệu lực và record mobile cũ trước lần thêm lại.
2. Chạy kỳ chứa ngày thêm lại.
3. Đối chiếu giá ngày trước record mới đầu tiên.

**Test Data:**

- lần 1 end=2026-10-05
- lần 2 start=2026-10-08
- mobile cũ=2026-10-04
- mobile mới=2026-10-10
- web 08/10=120.000

**Expected Result:**

- 08–09/10 dùng logic giá web
- từ 10/10 mới dùng mobile.
- Need Confirm: BR-01/Dev cần chốt lịch sử hiệu lực khi re-add.

## TC_MOBILE_006 — [High] [Negative] PI Thái Lan không áp giá mobile của feature Việt Nam

**Module:** Danh sách PI và hiệu lực

**Trạng thái:** OPEN · High · Functional · LAMTT

**Điều kiện:** Có PI Thái Lan với history và PIW baseline; chỉ bật feature cho VN, giữ nguyên cấu hình TH.

**Các bước:**

1. Chụp history/PIW của PI TH và cấu hình quốc gia.
2. Chạy DAG VN có Mobile Override.
3. So dữ liệu TH sau lượt VN.

**Test Data:**

- domain=th
- web=150.000
- mobile=100.000
- dateRun=2026-10-12

**Expected Result:**

- History và PIW của TH không thay đổi do lượt chạy VN
- Dữ liệu VN được xử lý trong DB VN, không ghi chéo sang DB TH.

## TC_MOBILE_007 — [High] [Positive] Một variant hợp lệ quyết định giá ngày

**Module:** Giá mobile thực tế

**Trạng thái:** OPEN · High · Functional · LAMTT

**Điều kiện:** PI đã bắt đầu dùng mobile; trong ngày chỉ có một variant có giá sau voucher hợp lệ.

**Các bước:**

1. Chuẩn bị variant history và giá web khác giá mobile.
2. Chạy WS chứa ngày đó.
3. Đọc giá ngày và GMV.

**Test Data:**

- ngày=2026-10-08
- mobile=95.000
- giá gốc=120.000
- web=150.000
- sold=10

**Expected Result:**

- Giá ngày=95.000
- giá niêm yết ngày=120.000
- GMV ngày=950.000
- không trừ voucher thêm lần nữa.

## TC_MOBILE_008 — [High] [Edge] Nhiều variant lấy trung điểm min/max thay vì trung bình tất cả

**Module:** Giá mobile thực tế

**Trạng thái:** OPEN · High · Functional · LAMTT

**Điều kiện:** PI đã bắt đầu dùng mobile. Trong kỳ test chỉ có ngày 08/10 có history đủ điều kiện tính giá; có lũy kế nền để xác định sold=40.

**Các bước:**

1. Chuẩn bị ba variant và giá gốc tương ứng.
2. Chạy WS chứa ngày test.
3. Đối chiếu giá ngày, giá niêm yết ngày và GMV.

**Test Data:**

- ngày=2026-10-08
- sell=80.000/100.000/200.000
- original=100.000/130.000/250.000
- sold=40

**Expected Result:**

- Giá ngày=(80.000+200.000)/2=140.000
- Giá niêm yết ngày=(100.000+250.000)/2=175.000
- PIW: sold=40, gmv=5.600.000
- PIW: avg_price=175.000, avg_sell_price=140.000, avg_discount=20%
- Need Confirm: Dev hiện average mọi variant, cho giá bán 126.666,67 và giá gốc 160.000.

## TC_MOBILE_009 — [High] [Edge] Min/max lấy từ nhiều lần crawl mobile trong cùng ngày

**Module:** Giá mobile thực tế

**Trạng thái:** OPEN · High · Functional · LAMTT

**Điều kiện:** PI đã dùng mobile; hai lần crawl có crawled_date khác nhau trong cùng ngày VN. Chạy biến thể cùng nguồn và khác nguồn mobile nếu pipeline có hai nguồn cho cùng PI.

**Các bước:**

1. Chuẩn bị các row với variant_id, crawled_date và nguồn đã ghi nhận.
2. Chạy Mobile/WS chứa ngày 08/10.
3. So giá ngày với tập giá của cả hai lần crawl.
4. Lặp lại với hai nguồn mobile khác nhau nếu có, lưu kết quả riêng.

**Test Data:**

- Ngày=2026-10-08
- Lần 1 lúc 09:00 VN: A=90.000, B=110.000
- Lần 2 lúc 15:00 VN: A=85.000, B=105.000
- Mỗi row chỉ có một version
- sold=40

**Expected Result:**

- Giá ngày=(85.000+110.000)/2=97.500
- GMV=3.900.000
- Không ưu tiên một lần crawl hoặc một nguồn mobile
- Need Confirm: Dev mô tả latest theo ngày nhưng SQL deduplicate theo variant_id+crawled_date
- cần xác nhận cách giữ nhiều lần crawl
- Công thức average của Dev cũng khác BA.

## TC_MOBILE_010 — [High] [Edge] Một lần crawl thiếu variant vẫn dùng các giá đã crawl được

**Module:** Giá mobile thực tế

**Trạng thái:** OPEN · High · Functional · LAMTT

**Điều kiện:** PI có ba variant; lần crawl hiện tại chỉ trả giá hợp lệ của hai variant và không có record giá thứ ba trong ngày.

**Các bước:**

1. Chuẩn bị record mobile thiếu một variant.
2. Chạy WS chứa ngày test.
3. Kiểm số dòng variant nguồn và giá ngày.

**Test Data:**

- ngày=2026-10-08
- giá nhận=90.000/110.000
- variant C không có row
- sold=10

**Expected Result:**

- Giá ngày=100.000
- GMV=1.000.000
- không tự bù giá của variant C từ ngày khác.

## TC_MOBILE_011 — [High] [Negative] Giá variant bằng 0 hoặc trống bị loại khỏi min/max

**Module:** Giá mobile thực tế

**Trạng thái:** OPEN · High · Functional · LAMTT

**Điều kiện:** PI đã dùng mobile; trong cùng ngày có một giá 0, một giá NULL và hai giá hợp lệ.

**Các bước:**

1. Chuẩn bị bốn dòng giá variant.
2. Chạy WS chứa ngày test.
3. Đọc giá ngày và các giá được tính.

**Test Data:**

- ngày=2026-10-08
- sell=0/NULL/80.000/120.000
- sold=10

**Expected Result:**

- Chỉ dùng 80.000 và 120.000
- giá ngày=100.000, GMV=1.000.000
- 0/NULL không kéo min xuống 0.

## TC_MOBILE_012 — [High] [Negative] Ngày chỉ có giá 0 hoặc trống không được xem là ACTUAL

**Module:** Giá mobile thực tế

**Trạng thái:** OPEN · High · Functional · LAMTT

**Điều kiện:** PI đã có giá mobile hợp lệ trước ngày test; ngày test có record mobile nhưng mọi variant đều giá 0 hoặc NULL.

**Các bước:**

1. Chuẩn bị giá hợp lệ ngày trước và giá 0/NULL ngày test.
2. Chạy WS chứa ngày test.
3. Đọc nguồn giá ngày test.

**Test Data:**

- ngày=2026-10-08
- sell ngày test=0/NULL
- 07/10 có giá thật=100.000

**Expected Result:**

- 08/10 được xử lý như ngày không có record mobile hợp lệ và dùng giá suy ra 100.000
- không ghi MOBILE_ACTUAL.

## TC_MOBILE_013 — [Medium] [Edge] Giá gốc của variant cực trị trống hoặc 0 được thay bằng giá bán

**Module:** Giá mobile thực tế

**Trạng thái:** OPEN · Medium · Functional · LAMTT

**Điều kiện:** PI đã dùng mobile; giá gốc của dòng tạo min hoặc max không hợp lệ.

**Các bước:**

1. Chuẩn bị các dòng variant và giá gốc.
2. Chạy WS chứa ngày test.
3. Đối chiếu giá niêm yết ngày và % giảm.

**Test Data:**

- Chạy hai lượt riêng
- Min: sell=90.000, original=100.000
- Giữa: sell=120.000, original=150.000
- Max: sell=200.000, original=NULL ở lượt A, original=0 ở lượt B
- Kỳ chỉ có ngày test đủ giá

**Expected Result:**

- Giá ngày=145.000
- giá gốc max thay bằng 200.000 nên giá niêm yết=(100.000+200.000)/2=150.000
- discount≈3,33%.
- Need Confirm: Dev đang lấy trung bình mọi giá gốc.

## TC_MOBILE_014 — [Medium] [Edge] Nhiều dòng đồng giá cực trị không làm đổi giá ngày

**Module:** Giá mobile thực tế

**Trạng thái:** OPEN · Medium · Functional · LAMTT

**Điều kiện:** PI có hai dòng cùng giá thấp nhất nhưng giá gốc khác nhau; có một dòng giá cao nhất.

**Các bước:**

1. Chuẩn bị ba row có giá cực trị đồng nhau.
2. Chạy WS, lưu row được chọn và giá niêm yết ngày.
3. Tạo điều kiện buff để Detect tính lại tuần, giữ nguyên dữ liệu giá nguồn.
4. So giá ngày và giá niêm yết trước/sau.

**Test Data:**

- ngày=2026-10-08
- min A=80.000/original100.000
- min B=80.000/original110.000
- max=200.000/original250.000

**Expected Result:**

- Giá ngày luôn=140.000
- giá niêm yết được lấy từ một trong hai dòng min và dòng max, tức 175.000 hoặc 180.000
- giá đã chọn phải được giữ khi tính lại tuần.
- Need Confirm: Dev average toàn bộ.

## TC_MOBILE_015 — [High] [Positive] Thiếu giá hôm nay thì lấy trung bình các ngày crawl thật đang có

**Module:** Giá suy ra và ngày miss

**Trạng thái:** OPEN · High · Functional · LAMTT

**Điều kiện:** PI đã bắt đầu dùng mobile; ngày test không có giá hợp lệ, 90 ngày trước có ít hơn 7 ngày giá thật.

**Các bước:**

1. Chuẩn bị các ngày giá thật và để ngày test không có giá.
2. Chạy WS chứa ngày test.
3. Đọc giá suy ra và PIW.

**Test Data:**

- ngày=2026-10-08
- giá thật 06/10=100.000, 07/10=120.000
- sold 08/10=10

**Expected Result:**

- Giá suy ra 08/10=110.000
- GMV ngày=1.100.000
- ngày này vẫn cộng sold
- Giá suy ra không ghi đè các giá crawl thật.

## TC_MOBILE_016 — [High] [Edge] Đúng 7 ngày có giá thật thì dùng đủ 7 ngày

**Module:** Giá suy ra và ngày miss

**Trạng thái:** OPEN · High · Functional · LAMTT

**Điều kiện:** PI đã dùng mobile; ngày test thiếu giá và có đúng bảy ngày có giá mobile thật trong 90 ngày trước.

**Các bước:**

1. Chuẩn bị bảy ngày có giá và ngày test trống.
2. Chạy WS chứa ngày test.
3. Đối chiếu tập ngày đầu vào và giá suy ra.

**Test Data:**

- Ngày test=2026-10-08, không có mobile
- Bảy ngày thật 01–07/10 lần lượt: 70.000, 83.000, 91.000, 107.000, 118.000, 126.000, 161.000

**Expected Result:**

- Dùng đủ bảy ngày 01–07/10
- Giá suy ra=756.000/7=108.000
- Mỗi ngày có một trọng số.

## TC_MOBILE_017 — [High] [Edge] Có hơn 7 ngày giá thật thì chỉ lấy 7 ngày gần nhất

**Module:** Giá suy ra và ngày miss

**Trạng thái:** OPEN · High · Functional · LAMTT

**Điều kiện:** PI đã dùng mobile; ngày test thiếu giá và có tám ngày giá thật trong 90 ngày trước.

**Các bước:**

1. Chuẩn bị tám ngày theo thứ tự và để ngày test trống.
2. Chạy WS chứa ngày test.
3. Đối chiếu ngày bị loại và giá suy ra.

**Test Data:**

- Ngày test=2026-10-08, không có mobile
- Ngày 30/09=1.000.000
- Ngày 01–07/10 lần lượt=70.000,83.000,91.000,107.000,118.000,126.000,161.000

**Expected Result:**

- Chỉ dùng bảy ngày gần nhất 01–07/10
- Loại ngày 30/09
- Giá suy ra=108.000.

## TC_MOBILE_018 — [High] [Edge] Một ngày nhiều variant chỉ có một trọng số khi suy giá

**Module:** Giá suy ra và ngày miss

**Trạng thái:** OPEN · High · Functional · LAMTT

**Điều kiện:** Ngày test thiếu giá; hai ngày gần nhất có giá thật, một ngày có nhiều variant.

**Các bước:**

1. Chuẩn bị giá variant của từng ngày.
2. Chạy WS chứa ngày test.
3. So giá suy ra với trung bình hai giá ngày.

**Test Data:**

- ngày test=2026-10-08
- 06/10 sell=80.000/200.000 (giá ngày=140.000)
- 07/10 sell=100.000

**Expected Result:**

- Giá suy ra=(140.000+100.000)/2=120.000
- không trung bình trực tiếp ba dòng variant thành 126.666,67.

## TC_MOBILE_019 — [High] [Edge] Giá thật ở đúng mốc D−90 được dùng để suy giá

**Module:** Giá suy ra và ngày miss

**Trạng thái:** OPEN · High · Functional · LAMTT

**Điều kiện:** PI đã dùng mobile; ngày test thiếu giá, chỉ có một ngày giá thật trong cửa sổ 90 ngày.

**Các bước:**

1. Chuẩn bị một giá thật đúng D−90.
2. Chạy WS chứa ngày test.
3. Đối chiếu nguồn và giá ngày.

**Test Data:**

- D=2026-10-10
- ngày giá thật=2026-07-12
- giá=90.000
- sold D=10

**Expected Result:**

- D dùng giá suy ra 90.000 và cộng sold/GMV
- mốc D−90 được tính trong cửa sổ.

## TC_MOBILE_020 — [High] [Edge] Giá thật chỉ ở D−91 không còn được dùng

**Module:** Giá suy ra và ngày miss

**Trạng thái:** OPEN · High · Functional · LAMTT

**Điều kiện:** PI đã bắt đầu dùng mobile từ trước; ngày test không có giá và 90 ngày gần nhất hoàn toàn trống.

**Các bước:**

1. Chuẩn bị một giá thật tại D−91.
2. Chạy WS chứa ngày test.
3. Đối chiếu ngày miss và sold/GMV.

**Test Data:**

- D=2026-10-10
- giá thật gần nhất=2026-07-11, giá=90.000
- sold D=10

**Expected Result:**

- D là ngày miss
- 10 sản phẩm và GMV của ngày đó không cộng vào kỳ
- không lấy giá D−91.

## TC_MOBILE_021 — [High] [Negative] Giá suy ra của hôm trước không được dùng tiếp làm đầu vào

**Module:** Giá suy ra và ngày miss

**Trạng thái:** OPEN · High · Functional · LAMTT

**Điều kiện:** PI đã dùng mobile từ trước tháng 7; ngày 09–10/10 không có mobile. Chỉ có hai ngày giá thật trong khoảng cần xét.

**Các bước:**

1. Chuẩn bị ngày giá thật và hai ngày thiếu giá liên tiếp.
2. Chạy WS chứa hai ngày thiếu giá.
3. Kiểm nguồn ngày dùng để tính từng giá suy ra.

**Test Data:**

- D=2026-10-10
- Giá thật 11/07=100.000
- Giá thật 08/10=200.000
- 09–10/10 không có giá thật

**Expected Result:**

- 09/10: 11/07 còn trong cửa sổ 90 ngày, giá suy ra=150.000
- 10/10: 11/07 đã ở D−91, chỉ dùng giá thật 08/10 nên suy ra=200.000
- Không dùng giá suy ra 09/10 làm đầu vào ngày 10/10.

## TC_MOBILE_022 — [High] [Negative] Ngày miss không cộng sold và GMV nhưng ngày có giá sau đó vẫn tính

**Module:** Giá suy ra và ngày miss

**Trạng thái:** OPEN · High · Functional · LAMTT

**Điều kiện:** PI đã dùng mobile từ trước; ngày 08/10 không có giá trong 90 ngày, ngày 09/10 có giá thật trở lại.

**Các bước:**

1. Chuẩn bị history sold và giá cho hai ngày.
2. Chạy WS ngày 12/10.
3. Đối chiếu sold/GMV từng ngày và PIW.

**Test Data:**

- 08/10 sold=20, không giá trong 90 ngày
- 09/10 sold=10, mobile=100.000

**Expected Result:**

- 08/10 đóng góp sold=0/GMV=0 vào kỳ
- 09/10 đóng góp sold=10/GMV=1.000.000
- Ngày có giá lại không bị kẹt trạng thái miss.

## TC_MOBILE_023 — [High] [Edge] Kỳ toàn ngày miss vẫn có kết quả zero theo BA

**Module:** Giá suy ra và ngày miss

**Trạng thái:** OPEN · High · Functional · LAMTT

**Điều kiện:** PI đã bắt đầu dùng mobile từ kỳ trước; mọi ngày trong kỳ đang xét không có giá trong 90 ngày, nhưng có lịch sử số bán.

**Các bước:**

1. Chuẩn bị cả tuần toàn ngày miss và số bán từ crawl thường.
2. Chạy WS ngày 12/10.
3. Kiểm PIW và thông báo PI thiếu số.

**Test Data:**

- tuần=2026-10-04..10
- sold thường=10/ngày
- không có giá mobile từ trước 2026-07-06

**Expected Result:**

- Theo BA: PIW có sold=0, gmv=0
- sell_price/avg_sell_price/avg_price/avg_discount trống.
- Need Confirm: Dev spec nói không tạo doc
- cách gửi cảnh báo phụ thuộc quyết định này.)

## TC_MOBILE_024 — [High] [Positive] Số bán ngày lấy từ crawl thường, giá lấy từ mobile

**Module:** Tính WS/MS và abnormal

**Trạng thái:** OPEN · High · Functional · LAMTT

**Điều kiện:** PI đã dùng mobile; cùng ngày có hai record crawl thường mang lũy kế khác nhau và một record mobile chỉ mang giá.

**Các bước:**

1. Chuẩn bị lũy kế hôm trước, hai record hôm nay và giá mobile.
2. Chạy WS chứa ngày test.
3. Đối chiếu số bán, giá ngày và GMV.

**Test Data:**

- Hôm trước lũy kế hợp lệ=1.011
- Hôm nay PI_BY_SHOP=1.061 giá120.000
- Hôm nay PI_BY_CATE=1.051 giá118.000
- Mobile=90.000/110.000

**Expected Result:**

- Số bán ngày=1.051−1.011=40
- Giá ngày=100.000
- GMV ngày=4.000.000
- Không tạo thêm số bán từ record mobile.

## TC_MOBILE_025 — [High] [Edge] sell_price kỳ khác avg_sell_price khi số bán hai ngày lệch nhau

**Module:** Tính WS/MS và abnormal

**Trạng thái:** OPEN · High · Functional · LAMTT

**Điều kiện:** PI trong danh sách có đúng hai ngày trong kỳ có history và giá mobile hợp lệ; số bán hai ngày khác nhau.

**Các bước:**

1. Chuẩn bị hai ngày có giá/số bán và cô lập ảnh hưởng các ngày còn lại.
2. Chạy WS chứa hai ngày.
3. Đọc sold, gmv, sell_price và avg_sell_price.

**Test Data:**

- D1 sold=10, giá ngày=100.000
- D2 sold=1, giá ngày=200.000
- các ngày khác không có history

**Expected Result:**

- sold=11
- gmv=1.200.000
- sell_price≈109.090,91
- avg_sell_price=150.000.
- Need Confirm: bước làm tròn cuối theo NC-10.

## TC_MOBILE_026 — [Medium] [Edge] Ngày có giá nhưng bán 0 vẫn tham gia avg_sell_price

**Module:** Tính WS/MS và abnormal

**Trạng thái:** OPEN · Medium · Functional · LAMTT

**Điều kiện:** PI có đúng hai ngày trong kỳ có history/giá hợp lệ; một ngày số bán bằng 0 sau rule làm sạch hiện hành.

**Các bước:**

1. Chuẩn bị hai ngày giá và sold.
2. Chạy kỳ WS chứa hai ngày.
3. So sold/gmv với avg_sell_price.

**Test Data:**

- D1 giá=100.000, sold=10
- D2 giá=200.000, sold=0
- ngày khác không có history

**Expected Result:**

- sold=10 và gmv=1.000.000
- sell_price=100.000
- avg_sell_price=150.000 vì D2 vẫn là ngày có giá.

## TC_MOBILE_028 — [Medium] [Edge] avg_discount là trung bình phần trăm từng ngày

**Module:** Tính WS/MS và abnormal

**Trạng thái:** OPEN · Medium · Functional · LAMTT

**Điều kiện:** Kỳ có đúng hai ngày đủ giá bán và giá niêm yết; các ngày còn lại không tham gia giá trung bình.

**Các bước:**

1. Chuẩn bị giá bán/gốc của hai ngày.
2. Chạy WS chứa hai ngày.
3. Tự tính từng % ngày rồi so avg_discount.

**Test Data:**

- D1 sell=50.000/original100.000 (50%)
- D2 sell=180.000/original200.000 (10%)

**Expected Result:**

- avg_discount=30%
- không dùng công thức (avg_price−avg_sell_price)/avg_price.

## TC_MOBILE_029 — [Medium] [Edge] Giá bán cao hơn giá niêm yết cho discount bằng 0

**Module:** Tính WS/MS và abnormal

**Trạng thái:** OPEN · Medium · Functional · LAMTT

**Điều kiện:** PI có ngày giá bán sau voucher lớn hơn giá niêm yết hợp lệ do dữ liệu nguồn.

**Các bước:**

1. Chuẩn bị giá bán/gốc của ngày test.
2. Chạy WS chứa ngày test.
3. Đối chiếu phần trăm giảm giá ngày và avg_discount.

**Test Data:**

- giá ngày=120.000
- giá niêm yết=100.000
- các ngày khác không tham gia avg

**Expected Result:**

- % giảm giá ngày=0 và avg_discount=0
- không ghi tỷ lệ âm.

## TC_MOBILE_031 — [High] [Edge] Rule abnormal theo giá bỏ ngày miss khỏi khung xét

**Module:** Tính WS/MS và abnormal

**Trạng thái:** OPEN · High · Functional · LAMTT

**Điều kiện:** PI đã kích hoạt mobile trước tháng 7. Không có giá mobile trong 90 ngày trước 04/10; mobile quay lại ngày 05/10.

**Các bước:**

1. Chuẩn bị giá mobile các ngày hợp lệ và một ngày miss có giá web cực cao.
2. Chạy WS.
3. Đọc abnormal và giá được đưa vào rule giá.

**Test Data:**

- Tuần=04–10/10/2026
- 04/10 miss, giá web=2.000.000
- 05–10/10 giá mobile=100.000/ngày
- Ngày liền kề của khung rule cũng miss
- Lũy kế không kích hoạt rule số bán

**Expected Result:**

- 04/10 là miss, không đưa giá web 2.000.000 vào rule giá
- Các ngày có giá hợp lệ đều 100.000 nên không bật abnormal theo giá
- Không dùng ngày thiếu crawl sau 05/10 làm ngày miss vì có thể suy giá.

## TC_MOBILE_032 — [High] [Edge] Rule abnormal theo số bán vẫn dùng ngày miss làm ngày liền trước

**Module:** Tính WS/MS và abnormal

**Trạng thái:** OPEN · High · Functional · LAMTT

**Điều kiện:** PI có ngày D là miss nhưng vẫn có lũy kế crawl thường; D+1 có giá mobile và chạy rule số bán.

**Các bước:**

1. Chuẩn bị lũy kế D và D+1 cùng trạng thái giá.
2. Chạy WS chứa D+1.
3. Đọc tỷ lệ N và cờ abnormal.

**Test Data:**

- Platform=lazada
- D−1 lũy kế=51
- D lũy kế=1.001 và là miss, không có giá thật 90 ngày trước D
- D+1 lũy kế=1.101, giá mobile=100.000

**Expected Result:**

- Không xét rule số bán cho D vì là miss
- D+1 dùng D làm ngày liền trước: N=1.101/1.001≈1,10
- Không nhảy qua D để dùng D−1 (khi đó N≈21,59 và bật abnormal sai theo ngưỡng20).

## TC_MOBILE_033 — [High] [Negative] Sau kỳ tính xong thông báo PI thuộc list nhưng thiếu PIW/PIM

**Module:** Tính WS/MS và abnormal

**Trạng thái:** OPEN · High · Functional · LAMTT

**Điều kiện:** Có ít nhất một PI thuộc danh sách trong kỳ nhưng không có doc PIW/PIM sau job; có kênh nhận cảnh báo test.

**Các bước:**

1. Chuẩn bị PI thiếu doc và một PI đã có doc.
2. Chạy WS hoặc MS xong.
3. Đọc thông báo Slack/sink và đối chiếu doc.

**Test Data:**

- PI thiếu=shopee_<ID_TEST>
- kỳ tuần=202649 hoặc tháng=202612
- PI khác có doc

**Expected Result:**

- Thông báo sau kỳ có một dòng cho PI thiếu với product_item_id và period dạng week YYYYWW/month YYYYMM
- PI có doc không bị báo
- job không bị chặn.
- Need Confirm: Dev spec chưa mô tả Slack.

## TC_MOBILE_034 — [Medium] [Negative] Ngày không phải thứ Hai hoặc ngày 03 thì không tính kỳ

**Module:** Lịch chạy và khóa tháng

**Trạng thái:** OPEN · Medium · Functional · LAMTT

**Điều kiện:** DAG đã deploy, có thể chạy theo dateRun test; không có job DONE cùng dateRun.

**Các bước:**

1. Chụp count history và PIW/PIM trước chạy.
2. Chạy DAG với ngày không có kỳ.
3. Đọc log Mobile/Detect/Calculate và count sau chạy.

**Test Data:**

- dateRun=2026-11-04 (thứ Tư, ngày 04)

**Expected Result:**

- Ba job thoát theo lịch, không tạo giá override hay PIW/PIM mới
- log nêu ngày này không phải đầu tuần hoặc ngày 03.

## TC_MOBILE_035 — [High] [Positive] Thứ Hai xử lý đúng khoảng Mobile và tính tuần CN–T7

**Module:** Lịch chạy và khóa tháng

**Trạng thái:** OPEN · High · Functional · LAMTT

**Điều kiện:** Có dữ liệu history của hai tuần gần dateRun và job chưa DONE.

**Các bước:**

1. Chuẩn bị dữ liệu vào các ngày ranh giới.
2. Chạy DAG dateRun thứ Hai.
3. Đọc khoảng Mobile/Detect trong log và shard PIW.

**Test Data:**

- dateRun=2026-10-19
- Mobile=2026-10-04..18
- WS=2026-10-11..17

**Expected Result:**

- Mobile chạy trước Detect và Calculate
- PIW chỉ cộng CN 11/10 tới T7 17/10
- ngày 18/10 không vào PIW kỳ này.

## TC_MOBILE_036 — [High] [Edge] Ngày 03 xử lý Mobile đến ngày 02 nhưng MS chỉ tính tháng trước

**Module:** Lịch chạy và khóa tháng

**Trạng thái:** OPEN · High · Functional · LAMTT

**Điều kiện:** Có history cuối tháng 10 và đầu tháng 11; chạy ngày 03 chưa có job DONE.

**Các bước:**

1. Chuẩn bị giá/số bán hai phía ranh giới tháng.
2. Chạy DAG dateRun 03/11.
3. So log khoảng Mobile và shard PIM.

**Test Data:**

- dateRun=2026-11-03
- Mobile xử lý 01/10–02/11
- PIM=01–31/10
- Chỉ có history: 31/10 sold10 giá100.000, 01/11 sold20 giá200.000, 02/11 sold30 giá300.000
- Lũy kế nền đã làm sạch

**Expected Result:**

- Mobile xử lý cả 01–02/11 để phục vụ Detect
- PIM tháng10 chỉ cộng ngày31/10: sold=10, gmv=1.000.000
- Không cộng sold/GMV ngày01–02/11 vào PIM tháng10.

## TC_MOBILE_037 — [Medium] [Edge] Ngày 03 trùng thứ Hai chạy cả weekly và monthly

**Module:** Lịch chạy và khóa tháng

**Trạng thái:** OPEN · Medium · Functional · LAMTT

**Điều kiện:** Có dữ liệu cho tuần cuối tháng 04/2027 và cả tháng 04/2027; DAG chạy dateRun chung.

**Các bước:**

1. Chuẩn bị hai kỳ và chụp job status trước chạy.
2. Chạy DAG dateRun 03/05/2027.
3. Đọc log, job id, PIW và PIM.

**Test Data:**

- dateRun=2027-05-03
- WS=2027-04-25..2027-05-01
- MS=2027-04-01..30

**Expected Result:**

- Mobile Override chạy một lần trước downstream
- cả PIW tuần và PIM tháng được tính đúng kỳ, không bỏ hoặc cộng trùng ngày do hai lịch trùng nhau.

## TC_MOBILE_038 — [High] [Edge] Detect không sửa ngày thuộc tháng đã khóa khi tuần vắt tháng

**Module:** Lịch chạy và khóa tháng

**Trạng thái:** OPEN · High · Functional · LAMTT

**Điều kiện:** Tháng trước đã chốt MS; tuần trước vắt qua ranh giới tháng; có record số buff trước và sau mốc khóa.

**Các bước:**

1. Chuẩn bị lịch sử/lũy kế hai bên mốc đầu tháng và chụp version trước.
2. Chạy dateRun có tuần vắt tháng.
3. So history, log buffFrom/readjustable và Solr tuần trước.

**Test Data:**

- dateRun=2026-10-12
- buffFrom=2026-10-01
- prevWeek=2026-09-27..10-03
- readjustable=false

**Expected Result:**

- Ngày 27–30/09 chỉ được đọc làm mốc, không bị đổi abnormal/last_total_sold
- tuần trước bị khóa không ghi/xóa doc Solr. (Theo Dev mục 6.4.)

## TC_MOBILE_039 — [High] [Positive] Override lần đầu tạo version mới và giữ giá web gốc

**Module:** ClickHouse và chạy lại

**Trạng thái:** OPEN · High · Functional · LAMTT

**Điều kiện:** PI thuộc danh sách có một dòng product_item_histories web và giá mobile hợp lệ cùng ngày; migration cột đã chạy.

**Các bước:**

1. Chụp tất cả version history trước chạy.
2. Chạy Mobile Override thật cho kỳ chứa ngày test.
3. Đọc mọi version và bản latest của PI/ngày.

**Test Data:**

- Web price/price_1/price_2=180.000/170.000/160.000
- Web sell_price/sell_price_1/sell_price_2=150.000/140.000/130.000
- Một mobile variant sell=100.000, original=125.000
- total_sold=1.051, last_total_sold=1.011

**Expected Result:**

- Theo contract Dev: tạo version mới, price_source=MOBILE_ACTUAL
- price=125.000, sell_price=100.000
- Sáu cột *_old giữ đúng sáu giá web tương ứng
- price_1/price_2/sell_price_1/sell_price_2=NULL
- total_sold, last_total_sold và các cột không liên quan giữ nguyên
- delta_sold/GMV do ClickHouse tính
- Need Confirm: BA và Dev cần chốt cách lưu giá suy ra/history trước khi kết luận đạt yêu cầu lưu trữ.

## TC_MOBILE_040 — [High] [Positive] Chạy lại khi loại giá và giá không đổi không sinh version mới

**Module:** ClickHouse và chạy lại

**Trạng thái:** OPEN · High · Functional · LAMTT

**Điều kiện:** Đã override một ngày thành công; có thể dùng START_FROM_SCRATCH để xử lý lại cùng dữ liệu, không xóa history.

**Các bước:**

1. Chụp giá và số version của logical history row.
2. Force rerun cùng dateRun với input không đổi.
3. Xác nhận log có đọc và xét row, không thoát sớm vì DONE.
4. So số version và skipped.

**Test Data:**

- dateRun=2026-10-12
- cùng variant/history và cấu hình như lượt đầu

**Expected Result:**

- Job thực sự xét lại row
- Khi loại giá và giá không đổi: skipped tăng, không thêm version
- *_old giữ nguyên
- Lượt thoát sớm vì DONE không đủ bằng chứng PASS case này.

## TC_MOBILE_041 — [High] [Edge] Variant về muộn đổi INFERRED thành ACTUAL nhưng giữ giá web gốc

**Module:** ClickHouse và chạy lại

**Trạng thái:** OPEN · High · Functional · LAMTT

**Điều kiện:** Chạy riêng Mobile Override để kiểm contract cập nhật dữ liệu về muộn; chưa dùng lượt này làm bằng chứng tính lại tuần do buff.

**Các bước:**

1. Chụp latest và *_old sau lượt đầu.
2. Thêm variant history về muộn, chạy lại theo runbook.
3. Đọc version/latest, giá và PIW sau chạy.

**Test Data:**

- ngày=2026-10-08
- lượt đầu inferred=100.000
- variant về muộn sell=120.000
- web gốc=150.000

**Expected Result:**

- Theo Dev: latest đổi MOBILE_INFERRED→MOBILE_ACTUAL, sell_price=120.000
- *_old vẫn giữ web gốc150.000
- Không copy giá inferred100.000 vào *_old
- Việc giữ giá khi Detect tính lại tuần được kiểm riêng ở TC_MOBILE_085.

## TC_MOBILE_042 — [Medium] [Negative] Ngày không có PI history không tạo dòng mới chỉ từ giá variant

**Module:** ClickHouse và chạy lại

**Trạng thái:** OPEN · Medium · Functional · LAMTT

**Điều kiện:** PI trong danh sách có variant history nhưng không có product_item_histories ở ngày test.

**Các bước:**

1. Chụp số dòng history cho PI/ngày.
2. Chạy Mobile Override thật.
3. Đọc số dòng history/latest và log batch.

**Test Data:**

- ngày=2026-10-08
- variant sell=100.000
- product_item_histories=0 dòng

**Expected Result:**

- Theo Dev không insert product_item_histories mới cho ngày này
- không tự tạo số bán/GMV từ record mobile.

## TC_MOBILE_043 — [High] [Edge] Ngày gần 00:00 Việt Nam được gán đúng ngày nghiệp vụ

**Module:** ClickHouse và chạy lại

**Trạng thái:** OPEN · High · Functional · LAMTT

**Điều kiện:** Có variant và PI history sát hai phía 00:00 giờ Việt Nam; ClickHouse lưu timestamp UTC.

**Các bước:**

1. Chuẩn bị hai record với timestamp UTC sát mốc.
2. Chạy Mobile Override cho kỳ chứa các ngày đó.
3. So ngày VN, giá ACTUAL và PIW.

**Test Data:**

- 16:59 UTC 07/10 = 23:59 VN 07/10
- 17:01 UTC 07/10 = 00:01 VN 08/10
- giá=90.000/110.000

**Expected Result:**

- 90.000 thuộc ngày 07/10, 110.000 thuộc ngày 08/10
- không gộp thành một ngày hoặc lấy nhầm trong lookback.

## TC_MOBILE_044 — [Medium] [Edge] Giá lẻ được làm tròn nhất quán trước khi tính GMV

**Module:** ClickHouse và chạy lại

**Trạng thái:** OPEN · Medium · Functional · LAMTT

**Điều kiện:** PI đã dùng mobile, ngày test không có mobile; có ba ngày giá thật khác nhau. Oracle làm tròn/ép kiểu cần BA–Dev chốt trước execute.

**Các bước:**

1. Chuẩn bị ba ngày giá thật và ngày test thiếu giá.
2. Chạy Mobile Override và WS.
3. Đối chiếu giá suy ra và GMV lưu trong CH/Solr với quy tắc đã chốt.

**Test Data:**

- Ba ngày thật: 100.000,100.000,100.001
- Ngày test sold=3
- Trung bình chưa làm tròn=100.000,333…

**Expected Result:**

- Trước làm tròn: giá suy ra=100.000,333…
- Theo Dev giá override làm tròn hai chữ số=100.000,33
- Nhân giá đã làm tròn với sold3 được300.000,99 trước ép kiểu GMV
- Need Confirm: BA/Dev chốt thứ tự làm tròn và ép kiểu
- chưa PASS/FAIL số GMV cuối khi chưa có quyết định.

## TC_MOBILE_045 — [High] [Positive] Dry run tính và ghi log nhưng không ghi ClickHouse

**Module:** Vận hành và lỗi

**Trạng thái:** OPEN · High · Functional · LAMTT

**Điều kiện:** Có PI/histories đủ để Mobile Override sẽ insert khi chạy thật; job dry run chưa chạy.

**Các bước:**

1. Chụp history và jobs.
2. Bật dry_run, chạy dateRun có dữ liệu và so log/history.
3. Tắt dry_run, chạy thật cùng dateRun.
4. Kiểm job thật có ID riêng và version CH mới.

**Test Data:**

- dateRun=2026-10-12
- mobile_price_override_dry_run=true

**Expected Result:**

- Log có wouldInsert/bySource và tối đa 10 patch mẫu
- job id có hậu tố DRY_RUN
- không có version CH mới
- Chạy thật cùng dateRun vẫn tạo job riêng được.

## TC_MOBILE_046 — [High] [Positive] Pod dừng sau checkpoint tiếp tục đúng tiến độ khi retry

**Module:** Vận hành và lỗi

**Trạng thái:** OPEN · High · Functional · LAMTT

**Điều kiện:** Có5 PI và ít nhất2 ngày; batch_size=2. Có cách tạm dừng job sau khi đã lưu checkpoint.

**Các bước:**

1. Chạy job; dừng pod sau batch đã hoàn tất và lưu checkpoint.
2. Chụp dateIndex/piOffset trong jobs.
3. Cho retry hoàn tất.
4. So từng PI/ngày với input và log tiếp tục.

**Test Data:**

- batch_size=2
- 5 PI
- dừng sau batch đầu
- dateRun=2026-10-12

**Expected Result:**

- Retry tiếp tục theo checkpoint đã lưu
- Không bỏ sót PI/ngày
- Kết quả latest đúng và không cộng trùng sold/GMV
- Không coi replay an toàn là lỗi chỉ vì một row được đọc lại.

## TC_MOBILE_047 — [Medium] [Negative] Tắt enable thì Mobile Override không ghi dữ liệu

**Module:** Vận hành và lỗi

**Trạng thái:** OPEN · Medium · Functional · LAMTT

**Điều kiện:** History của PI test chưa từng override; có dữ liệu giá mobile và web khác nhau. Cấu hình enable có thể đổi và khôi phục.

**Các bước:**

1. Chụp history/PIW trước chạy.
2. Đặt enable=false rồi chạy dateRun có kỳ.
3. Đọc task status và dữ liệu sau chạy; khôi phục config.

**Test Data:**

- mobile_price_override_enable=false
- dateRun=2026-10-12

**Expected Result:**

- Mobile task không ghi version CH mới
- Detect/Calculate chạy theo DAG hiện hành
- PI test chưa override dùng giá web baseline
- Tắt enable không có nghĩa khôi phục các row đã override từ lượt trước.

## TC_MOBILE_048 — [High] [Negative] Lỗi đọc Mobile Price PI List không bị hiểu thành danh sách rỗng

**Module:** Vận hành và lỗi

**Trạng thái:** OPEN · High · Functional · LAMTT

**Điều kiện:** Có PI cần override; môi trường test cho phép mô phỏng lỗi quyền/timeout MySQL danh sách.

**Các bước:**

1. Chụp list và history trước chạy.
2. Gây lỗi đọc list, chạy DAG.
3. Đọc trạng thái Airflow, log và PIW/CH.

**Test Data:**

- MySQL eca_crawler.product_item_vouchers: từ chối quyền SELECT trong lượt test

**Expected Result:**

- Job báo lỗi và không âm thầm tính các PI theo list rỗng/giá web
- Detect/Calculate không chạy tiếp khi upstream fail theo DAG
- Airflow có lỗi/retry quan sát được.

## TC_MOBILE_049 — [High] [Negative] Lỗi đọc giá của một PI không biến thành ngày miss

**Module:** Vận hành và lỗi

**Trạng thái:** OPEN · High · Functional · LAMTT

**Điều kiện:** Có PI-A bị lỗi truy vấn mobile và PI-B đọc được; test hook hoặc failure injection riêng cho PI-A đã được Dev cung cấp.

**Các bước:**

1. Gây lỗi đọc giá của PI-A trong cùng batch với PI-B.
2. Chạy kỳ WS.
3. Đối chiếu PIW/PIM của hai PI, retry và cảnh báo.

**Test Data:**

- PI-A=shopee_<ID_A> lỗi đọc
- PI-B=lazada_<ID_B> có giá mobile hợp lệ

**Expected Result:**

- Theo BA: không ghi PIW/PIM cho PI-A, PI-B vẫn được ghi
- có cảnh báo Slack nêu PI-A và kỳ
- không tự retry riêng PI-A.
- Need Confirm: Dev spec chưa mô tả partial success/Slack.

## TC_MOBILE_050 — [Medium] [Edge] Hơn một batch PI không bỏ sót hoặc xử lý trùng

**Module:** Vận hành và lỗi

**Trạng thái:** OPEN · Medium · Functional · LAMTT

**Điều kiện:** Có501 PI, mỗi PI có đúng1 logical history row ở ngày test và có giá mobile hợp lệ; không có history của các ngày khác trong khoảng job.

**Các bước:**

1. Chuẩn bị 501 PI và chụp tập ID.
2. Chạy Mobile Override cho một ngày.
3. Đối chiếu offset, số PI và latest rows.

**Test Data:**

- batch_size=500
- PI list=501
- ngày=2026-10-08

**Expected Result:**

- Có hai batch chứa500 và1 PI
- Tập PI được xét có đủ501 ID, không thiếu/trùng ID
- Với fixture một row/PI: inserted+skipped=501 trong ngày test
- So latest output của cả PI cuối batch1 và PI đầu batch2.

## TC_MOBILE_051 — [High] [Positive] Shopee lấy giá sau voucher từ các variant đã lưu

**Module:** Tích hợp 3 sàn và regression

**Trạng thái:** OPEN · High · Functional · LAMTT

**Điều kiện:** Có PI Shopee trong list; các message PI_VARIATION đã qua Transform/Pusher và tạo variant history cho cùng PI/ngày.

**Các bước:**

1. Chụp variant_item_histories và product_item_histories của PI.
2. Chạy Mobile/WS chứa ngày có hai variant.
3. Đối chiếu giá variant với giá ngày/PIW.

**Test Data:**

- platform=shopee
- variant A sell_price_1=90.000
- B=110.000
- giá web=150.000
- sold=10

**Expected Result:**

- Cả hai variant thuộc đúng product_item_id
- giá ngày BA=100.000, GMV=1.000.000
- không trừ voucher thêm.
- Need Confirm: sell_price_1 đúng là giá sau voucher.

## TC_MOBILE_052 — [High] [Positive] Lazada dùng đủ giá sau voucher của các SKU trong một PI

**Module:** Tích hợp 3 sàn và regression

**Trạng thái:** OPEN · High · Functional · LAMTT

**Điều kiện:** Có PI Lazada trong list và variant history chứa nhiều SKU từ luồng mobile.

**Các bước:**

1. Chụp số SKU và giá sau voucher của PI.
2. Chạy Mobile/WS chứa ngày đó.
3. Đối chiếu giá ngày/PIW với các SKU nguồn.

**Test Data:**

- platform=lazada
- SKU 101 sell=80.000
- SKU 102 sell=100.000
- SKU 103 sell=200.000
- sold=10

**Expected Result:**

- Giá ngày BA=(80.000+200.000)/2=140.000, GMV=1.400.000
- SKU giữa không làm đổi giá ngày.
- Need Confirm: Dev average mọi SKU.

## TC_MOBILE_053 — [High] [Edge] TikTok phải có giá sau voucher riêng của mọi SKU trước khi tính

**Module:** Tích hợp 3 sàn và regression

**Trạng thái:** OPEN · High · Functional · LAMTT

**Điều kiện:** PI TikTok trong list có nhiều SKU; có raw/transform output và variant history để đối chiếu.

**Các bước:**

1. Đối chiếu từng SKU từ response/Transform sang variant_item_histories.
2. Chạy Mobile/WS.
3. So giá ngày/PIW và số SKU đủ giá.

**Test Data:**

- platform=tiktok
- SKU A=80.000, B=100.000, C=200.000 sau voucher
- selected_sku_id=B

**Expected Result:**

- Cả A/B/C có giá sau voucher đúng tại variant history
- giá ngày BA=140.000, không chỉ dùng SKU B=100.000.
- Need Confirm: nguồn TikTok có giá đúng cho SKU chưa chọn.

## TC_MOBILE_054 — [High] [Positive] Detect sửa số bán thì tính lại GMV theo giá mobile

**Module:** Tích hợp 3 sàn và regression

**Trạng thái:** OPEN · High · Functional · LAMTT

**Điều kiện:** Tuần trước readjustable=true; Detect phải sửa last_total_sold của PI đã có giá mobile và tuần đã được đánh abnormal.

**Các bước:**

1. Chụp history và doc PIW trước Detect.
2. Chuẩn bị điều kiện buff rồi chạy Detect/Calculate theo DAG.
3. Đối chiếu delta_sold, gmv và abnormal trên CH/Solr.

**Test Data:**

- sell_price mobile=100.000
- delta_sold sau Detect=20
- readjustable=true
- Các ngày khác không đóng góp sold/GMV

**Expected Result:**

- Ngày bị sửa có GMV=20×100.000=2.000.000
- PIW dùng sold và GMV sau sửa
- sell_price kỳ=GMV/sold
- Không dùng GMV cũ khi delta_sold đã thay đổi.

## TC_MOBILE_055 — [Medium] [Positive] Kết quả PIW/PIM mới lên Solr nhưng daily_gmv giữ cách tính riêng

**Module:** Tích hợp 3 sàn và regression

**Trạng thái:** OPEN · Medium · Functional · LAMTT

**Điều kiện:** Có PI trong list với giá mobile khác web; kết quả PIW/PIM được sync sang Solr; product_item_daily đã có daily_gmv.

**Các bước:**

1. Chụp CH PIW/PIM, Solr và product_item_daily trước chạy.
2. Chạy Mobile/WS/MS cho kỳ đủ điều kiện.
3. Đối chiếu từng field kỳ và daily_gmv.

**Test Data:**

- mobile=100.000
- web=150.000
- sold ngày=10
- PI trong list

**Expected Result:**

- Solr PIW/PIM phản ánh sold/GMV/giá đã chốt từ job
- product_item_daily.daily_gmv vẫn theo script riêng và không bị rewrite bởi 08-F01.

## TC_MOBILE_057 — [High] [Negative] Đổi danh sách PI không tự tính lại kỳ đã chốt

**Module:** Danh sách PI và hiệu lực

**Trạng thái:** OPEN · High · Functional · LAMTT

**Điều kiện:** PIW đã tính; không phát sinh buff, dữ liệu về muộn hoặc lịch chạy khác có quyền điều chỉnh kỳ cũ trong lượt test.

**Các bước:**

1. Chụp PIW và history của kỳ đã chốt.
2. Thêm hoặc bớt PI khỏi list tại ngày hiện tại.
3. Chạy kỳ mới; so lại kỳ cũ và kỳ mới.

**Test Data:**

- PIW cũ=tuần 04–10/10
- đổi list=12/10
- mobile và web có giá khác nhau

**Expected Result:**

- Thao tác thêm/bớt list không tự kích hoạt tính lại PIW/PIM kỳ đã tính
- Kỳ mới dùng trạng thái list theo ngày hiệu lực
- Không suy rộng thành cấm mọi thay đổi history do crawler/Detect hợp lệ
- Need Confirm: Dev cần cách lưu lịch sử hiệu lực list.

## TC_MOBILE_059 — [High] [Edge] Ngày suy giá lấy giá niêm yết từ crawl thường

**Module:** Giá suy ra và ngày miss

**Trạng thái:** OPEN · High · Functional · LAMTT

**Điều kiện:** PI đã dùng mobile; ngày test không có giá mobile; crawl thường có giá niêm yết ngày test.

**Các bước:**

1. Chuẩn bị giá mobile thật ngày trước và giá gốc crawl thường ngày test.
2. Chạy kỳ.
3. So giá bán suy ra, giá niêm yết ngày, avg_price và avg_discount.

**Test Data:**

- 07/10 mobile sell=100.000/original=120.000
- 08/10 không mobile
- web original=150.000

**Expected Result:**

- Giá bán suy ra08/10=100.000
- Theo BA, nguồn giá niêm yết ngày suy ra là crawl thường trong ngày
- Need Confirm: BA chưa chốt cách chọn giá niêm yết cụ thể
- phần avg_price/avg_discount chưa có oracle để đánh PASS/FAIL.

## TC_MOBILE_060 — [High] [Negative] Record lũy kế tụt về0 không làm sai số bán khi dùng mobile

**Module:** Tính WS/MS và abnormal

**Trạng thái:** OPEN · High · Functional · LAMTT

**Điều kiện:** Hai PI đối chứng có cùng lũy kế; một trong list, một ngoài list. Ngày test luôn có giá hợp lệ nên không lẫn ngày miss.

**Các bước:**

1. Chuẩn bị cùng lịch sử lũy kế cho hai PI, chỉ khác giá/list.
2. Chạy Detect và WS.
3. So số bán ngày đã làm sạch và cờ invalid.

**Test Data:**

- Platform=lazada
- Hôm trước lũy kế=1.011
- Hôm nay có hai record lũy kế=0 và1.051
- Mobile=100.000
- Web=150.000

**Expected Result:**

- Record lũy kế0 bị bỏ theo rule cũ
- Cả hai PI có sold ngày=40
- PI trong list dùng mobile100.000 nên GMV=4.000.000
- PI ngoài list dùng web150.000 nên GMV=6.000.000.

## TC_MOBILE_061 — [High] [Edge] Kỳ toàn ngày miss không chạy rule abnormal theo giá

**Module:** Tính WS/MS và abnormal

**Trạng thái:** OPEN · High · Functional · LAMTT

**Điều kiện:** PI đã kích hoạt mobile từ trước; cả kỳ không có giá thật hoặc giá suy ra; web history có giá cực trị.

**Các bước:**

1. Chuẩn bị history đủ ngày nhưng không có mobile trong 90 ngày.
2. Chạy kỳ.
3. Xem cờ abnormal và log rule giá.

**Test Data:**

- 7 ngày miss
- web sell=100.000 ở 6 ngày, 20.000.000 ở 1 ngày

**Expected Result:**

- Không đánh abnormal theo giá từ các giá web của ngày miss
- kỳ không có ngày giá hợp lệ nên rule giá không được xét
- Kết quả PIW toàn miss theo quyết định NC-03.

## TC_MOBILE_062 — [High] [Positive] Giá mobile vượt ngưỡng làm bật abnormal dù giá web ổn định

**Module:** Tính WS/MS và abnormal

**Trạng thái:** OPEN · High · Functional · LAMTT

**Điều kiện:** PI có đủ ngày hợp lệ để chạy rule giá; giá web các ngày không vượt ngưỡng; giá mobile có một ngày cực trị.

**Các bước:**

1. Chuẩn bị 7 ngày web ổn định và 7 giá ngày mobile.
2. Chạy WS.
3. So abnormal_count và abnormal với tỷ lệ giá mobile.

**Test Data:**

- Hai fixture độc lập, đủ7 ngày và ngày liền kề
- Web=100.000/ngày
- A: mobile min100.000, max1.000.000 (ratio10)
- B: mobile min100.000, max1.100.000 (ratio11)
- Các giá còn lại100.000, không có rule sold bất thường

**Expected Result:**

- A: ratio=10 không bật abnormal theo điều kiện >10
- B: ratio=11 bật abnormal theo giá
- Cờ dựa trên mobile dù web ổn định
- Lưu actual riêng cho A và B.

## TC_MOBILE_063 — [High] [Edge] Tuần vắt tháng có đa số ngày tháng mới vẫn được chỉnh

**Module:** Lịch chạy và khóa tháng

**Trạng thái:** OPEN · High · Functional · LAMTT

**Điều kiện:** Tháng cũ đã khóa; tuần trước vắt tháng, ít nhất 4/7 ngày thuộc tháng mới.

**Các bước:**

1. Chuẩn bị tuần vắt tháng và lỗi số buff sau ngày 01.
2. Chạy Detect ở dateRun phù hợp.
3. So history trước/sau mốc và Solr tuần trước.

**Test Data:**

- dateRun=2026-12-14
- prevWeek=29/11–05/12/2026
- buffFrom=01/12
- 5/7 ngày thuộc tháng mới
- readjustable=true

**Expected Result:**

- 29–30/11 chỉ đọc làm mốc, không bị sửa
- các ngày 01–05/12 được chỉnh theo rule
- Solr tuần trước được cập nhật vì readjustable=true.

## TC_MOBILE_064 — [High] [Negative] Tuần trước nằm trọn tháng đã khóa không bị Detect sửa

**Module:** Lịch chạy và khóa tháng

**Trạng thái:** OPEN · High · Functional · LAMTT

**Điều kiện:** MS tháng trước đã chốt; toàn bộ tuần trước thuộc tháng đó và có dữ liệu có thể kích hoạt buff.

**Các bước:**

1. Chụp history và PIW của tuần đã khóa.
2. Chạy DAG đầu tháng.
3. So history, cờ abnormal và Solr tuần trước.

**Test Data:**

- dateRun=09/11/2026
- prevWeek=25–31/10
- tháng 10 đã chốt

**Expected Result:**

- Detect không sửa last_total_sold/is_abnormal và không ghi/xóa Solr của tuần 25–31/10
- tuần vừa qua vẫn xử lý.

## TC_MOBILE_065 — [High] [Edge] Ngày 03 chốt tháng vẫn xử lý tuần cuối tháng

**Module:** Lịch chạy và khóa tháng

**Trạng thái:** OPEN · High · Functional · LAMTT

**Điều kiện:** Ngày 03 chưa có job DONE; tuần cuối tháng có số buff cần Detect sửa trước khi MS chốt.

**Các bước:**

1. Chuẩn bị buff ở tuần cuối tháng.
2. Chạy DAG ngày 03.
3. So tuần cuối, PIM tháng và thứ tự job.

**Test Data:**

- dateRun=03/11/2026
- tháng chốt=10/2026
- tuần cuối tháng có last_total_sold cần sửa

**Expected Result:**

- Với dateRun03/11/2026: Detect dùng buffFrom=18/10 theo bảng ví dụ Dev
- Tuần cuối tháng10 được xét sửa khi cần, readjustable=true
- PIM tháng10 dùng số bán sau Detect
- Mobile hoàn tất trước Detect.

## TC_MOBILE_066 — [Medium] [Edge] Ngày01 là thứHai chỉ tạo kỳ weekly

**Module:** Lịch chạy và khóa tháng

**Trạng thái:** OPEN · Medium · Functional · LAMTT

**Điều kiện:** Có thể chạy dateRun giả lập; không có job DONE cùng dateRun.

**Các bước:**

1. Chuẩn bị history tuần cuối tháng1.
2. Chạy DAG dateRun01/02/2027.
3. Đọc job, khoảng Mobile, PIW và PIM.

**Test Data:**

- dateRun=2027-02-01, thứHai
- WS=24–30/01
- Mobile=24–31/01

**Expected Result:**

- Chạy weekly tuần24–30/01
- Không tạo PIM tháng1 chỉ vì hôm nay là ngày01
- Mobile xử lý đến31/01 theo contract Dev.

## TC_MOBILE_067 — [High] [Edge] Dùng version mới nhất khi ClickHouse chưa merge

**Module:** ClickHouse và chạy lại

**Trạng thái:** OPEN · High · Functional · LAMTT

**Điều kiện:** Cùng PI/crawled_date có nhiều version product_item_histories với updated_date khác nhau; CH chưa merge.

**Các bước:**

1. Chuẩn bị hai version có giá/số bán khác nhau.
2. Chạy Override và Calculate.
3. So latest history và PIW với version mới.

**Test Data:**

- Cùng product_item_id và crawled_date=08/10/2026 09:00 VN
- Version cũ updated09:10: total_sold1011, last_total_sold991
- Version mới updated10:00: total_sold1051, last_total_sold1011
- Mobile sell=100.000
- CH chưa merge

**Expected Result:**

- Chọn row updated10:00 làm nguồn override
- Giữ total_sold1051 và last_total_sold1011
- delta_sold=40, GMV=4.000.000
- Không cộng cả hai version hoặc lấy số bán của version cũ.

## TC_MOBILE_069 — [Medium] [Edge] Giá web gốc NULL không bị thay bằng giá mobile trong *_old

**Module:** ClickHouse và chạy lại

**Trạng thái:** OPEN · Medium · Functional · LAMTT

**Điều kiện:** History web ban đầu có giá bán NULL; override và force rerun đều có thể chạy.

**Các bước:**

1. Chuẩn bị web sell_price=NULL và mobile sell hợp lệ.
2. Chạy Override.
3. Thêm version mobile mới rồi force rerun, so sell_price_old.

**Test Data:**

- web sell_price=NULL
- mobile lượt 1=100.000
- mobile lượt 2=120.000

**Expected Result:**

- sell_price_old vẫn NULL sau cả hai lượt
- không copy giá mobile 100.000/120.000 thành web gốc.

## TC_MOBILE_070 — [High] [Negative] Chạy dateRun đã DONE không xử lý lại dữ liệu

**Module:** ClickHouse và chạy lại

**Trạng thái:** OPEN · High · Functional · LAMTT

**Điều kiện:** Job dateRun đã DONE; sau đó có variant history mới làm giá ngày thay đổi.

**Các bước:**

1. Hoàn tất Mobile job và chụp checkpoint/history.
2. Thêm dữ liệu mobile mới rồi gọi lại cùng dateRun, START_FROM_SCRATCH=false.
3. So log, checkpoint và history.

**Test Data:**

- dateRun=12/10
- giá cũ=100.000
- variant mới khiến giá=120.000

**Expected Result:**

- Job thoát do DONE
- Không xử lý thêm dữ liệu mới ở lượt gọi này
- History không có version từ lượt gọi lại
- Force rerun được kiểm ở040/041, không dùng để đánh status case này.

## TC_MOBILE_071 — [High] [Edge] Crawler ghi version web sau override được xử lý ở lượt Mobile kế tiếp

**Module:** ClickHouse và chạy lại

**Trạng thái:** OPEN · High · Functional · LAMTT

**Điều kiện:** Một ngày đã có version MOBILE_ACTUAL; crawler sau đó ghi version mới hơn với price_source=NULL.

**Các bước:**

1. Chạy Override và chụp latest.
2. Chuẩn bị version web mới hơn từ crawler.
3. Chạy Mobile cho cùng ngày ở lượt kế; so latest và *_old.

**Test Data:**

- ngày=08/10
- mobile=100.000
- web mới=160.000
- updated_date web > mobile cũ

**Expected Result:**

- Trước lượt Mobile kế, latest là web
- sau lượt Mobile kế, latest lại dùng 100.000/MOBILE_ACTUAL
- Giá web gốc trong *_old phản ánh version web mới theo Dev
- đối soát kỳ tính trong khoảng giữa hai lượt.
- Need Confirm: BA cần chốt cách lưu không ghi đè.

## TC_MOBILE_072 — [High] [Edge] Hết timeout Airflow retry từ offset đã lưu

**Module:** Vận hành và lỗi

**Trạng thái:** OPEN · High · Functional · LAMTT

**Điều kiện:** Có hook trì hoãn xử lý batch sau checkpoint trong môi trường test; timeout1 phút, Airflow retry đã bật.

**Các bước:**

1. Cho batch đầu hoàn tất và chụp checkpoint.
2. Dùng hook giữ batch tiếp theo lâu hơn timeout1 phút.
3. Quan sát Airflow kill/fail; bỏ hook để retry hoàn tất.
4. So PI/ngày và trạng thái downstream.

**Test Data:**

- batch_size=2
- 5 PI
- timeout test=1 phút
- dateRun chưa DONE

**Expected Result:**

- Có sự kiện timeout thực tế, không chỉ pod bị dừng thủ công
- Detect/Calculate chưa chạy khi Mobile chưa thành công
- Retry dùng checkpoint
- Kết quả cuối đủ PI/ngày, không cộng trùng
- Khôi phục timeout/hook sau test.

## TC_MOBILE_073 — [Medium] [Edge] Mobile Override xử lý khoảng6.000 PI trong kỳ monthly lớn nhất

**Module:** Vận hành và lỗi

**Trạng thái:** OPEN · Medium · Performance · LAMTT

**Điều kiện:** Môi trường gần production có dữ liệu history thực tế cho khoảng 2.000 PI mỗi sàn và cấu hình batch/timeout mục tiêu.

**Các bước:**

1. Chuẩn bị dữ liệu đủ3 sàn cho33 ngày của khoảng monthly.
2. Chạy Mobile Override thật với batch500 và timeout60 phút.
3. Ghi thời gian, số batch, thống kê và kiểm output.

**Test Data:**

- Shopee/Lazada/TikTok ~2.000 PI/sàn
- batch_size=500
- timeout=60 phút
- kỳ monthly có thể tới 33 ngày

**Expected Result:**

- Xử lý đủ PI/ngày có history
- Không mất dữ liệu ở ranh giới batch
- Ghi thời gian thực tế và việc hoàn tất trong timeout60 phút của cấu hình mục tiêu
- Không lấy dry run để thay số đo chạy thật
- Deadline weekly được kiểm riêng ở082.

## TC_MOBILE_074 — [Medium] [Positive] Market Insight, Product Management và export dùng kết quả PIW/PIM mới

**Module:** Tích hợp 3 sàn và regression

**Trạng thái:** OPEN · Medium · Functional · LAMTT

**Điều kiện:** Một PI trong list có PIW/PIM mới đã lên Solr; người test có quyền xem hai màn hình và Data Export.

**Các bước:**

1. Chụp PIW/PIM trong Solr.
2. Xem PI trên Market Insight và Product Management.
3. Export cùng kỳ và so sold/GMV/giá.

**Test Data:**

- PI test có mobile=100.000 khác web=150.000
- kỳ có sold=10

**Expected Result:**

- Các bề mặt dùng PIW/PIM hiển thị/export cùng sold, GMV và giá với Solr đã chốt
- không lấy giá web 150.000 cho kỳ mobile.

## TC_MOBILE_075 — [Medium] [Negative] Dùng giá mobile không làm thay đổi rule quà tặng

**Module:** Tích hợp 3 sàn và regression

**Trạng thái:** OPEN · Medium · Functional · LAMTT

**Điều kiện:** PI có title ngày cuối tuần chứa keyword gift được rule hiện hành nhận diện; có PI đối chứng không có keyword.

**Các bước:**

1. Xác nhận baseline gift của hai PI.
2. Chạy WS sau khi áp giá mobile.
3. So gift và bộ lọc Exclude Gift Products.

**Test Data:**

- PI-A title chứa [gift], baseline gift=1
- PI-B không có keyword, baseline gift=0
- Mobile=100.000, web=150.000

**Expected Result:**

- PI-A vẫn gift=1, PI-B vẫn gift=0
- Bộ lọc quà tặng vẫn loại PI-A theo chức năng hiện hành
- Thay nguồn giá không tự đổi rule gift.

## TC_MOBILE_076 — [High] [Positive] Tính lại ad hoc PI lỗi đọc giá sau khi sửa nguồn

**Module:** Vận hành và lỗi

**Trạng thái:** OPEN · High · Functional · LAMTT

**Điều kiện:** Lượt tính kỳ trước có PI-A lỗi đọc giá và không có PIW/PIM; PI-B thành công; member đã khắc phục nguồn giá PI-A.

**Các bước:**

1. Chụp cảnh báo Slack và trạng thái PI-A/PI-B.
2. Chạy ad hoc đúng PI-A và kỳ.
3. So PIW/PIM, cảnh báo và dữ liệu PI-B.

**Test Data:**

- PI-A lỗi đọc ở lượt đầu
- kỳ tuần YYYYWW hoặc tháng YYYYMM
- PI-B đã có doc

**Expected Result:**

- Sau khắc phục và chạy ad hoc, PI-A có PIW/PIM đúng kỳ theo dữ liệu hợp lệ
- PI-B đã thành công không bị nhân bản hoặc đổi do lượt chạy riêng PI-A
- QA lưu evidence lượt lỗi và lượt khôi phục
- Need Confirm: Dev cung cấp lệnh ad hoc cho PI/kỳ và cơ chế thông báo.

## TC_MOBILE_077 — [High] [Edge] Phân biệt version cập nhật lại với lần crawl mới của variant

**Module:** Giá mobile thực tế

**Trạng thái:** OPEN · High · Functional · LAMTT

**Điều kiện:** Hai row của A có cùng variant_item_id và cùng crawled_date, chỉ khác updated_date; B là variant khác cùng ngày.

**Các bước:**

1. Chuẩn bị hai version của variant A và một row variant B.
2. Chạy Mobile Override.
3. So tập giá ngày và output.

**Test Data:**

- A crawled09:00: updated09:10 sell80.000
- A cùng crawled09:00: updated10:00 sell120.000
- B crawled09:00 sell200.000

**Expected Result:**

- Theo query Dev mục8: chỉ giữ A updated10:00 trong bước chọn version
- Sau bước này còn A120.000 vàB200.000
- Nếu áp công thức BA trên record hiện hành: giá ngày160.000
- Need Confirm: BA chưa phân biệt bản sửa cùng logical record với record crawl độc lập
- Dev mô tả latest theo ngày nhưng query theo timestamp
- Chốt oracle này trước khi PASS/FAIL.

## TC_MOBILE_078 — [High] [Positive] PIM tính đủ sold GMV và giá trung bình từ ngày có giá

**Module:** Tính WS/MS và abnormal

**Trạng thái:** OPEN · High · Functional · LAMTT

**Điều kiện:** PI kích hoạt mobile từ trước tháng7; 90 ngày trước01/10 không có giá mobile. Chỉ ba ngày test có history, có lũy kế nền hợp lệ.

**Các bước:**

1. Chuẩn bị số bán/giá cho hai ngày hợp lệ và ngày miss.
2. Chạy monthly ngày 03.
3. So từng field PIM với bảng tính tay.

**Test Data:**

- 01/10 miss, sold50
- 02/10 sold10, sell100.000, original125.000
- 03/10 sold1, sell200.000, original250.000
- dateRun=03/11/2026
- Những ngày khác không có history

**Expected Result:**

- PIM sold=11
- gmv=1.200.000
- sell_price≈109.090,91
- avg_sell_price=150.000
- avg_price=187.500
- avg_discount=20%
- Ngày01/10 miss không tham gia sold/GMV hoặc giá trung bình
- Need Confirm: bước làm tròn cuối theo NC-10.

## TC_MOBILE_079 — [High] [Positive] Detect tính lại tuần vẫn giữ cờ abnormal đúng rule

**Module:** Tích hợp 3 sàn và regression

**Trạng thái:** OPEN · High · Functional · LAMTT

**Điều kiện:** Tuần trước được phép chỉnh; Detect phải sửa last_total_sold và tính lại PIW; giá ngày vẫn đủ điều kiện abnormal.

**Các bước:**

1. Chuẩn bị PIW abnormal=1 và history có buff cần Detect sửa.
2. Chạy Detect trên tuần được phép chỉnh.
3. Kiểm rule giá và cờ PIW trên Solr.

**Test Data:**

- readjustable=true
- Giá ngày min100.000, max1.100.000
- PIW trước Detect abnormal=1
- Giá không đổi khi sửa số bán

**Expected Result:**

- Sau sửa số bán, tỷ lệ giá vẫn11>10
- Solr PIW abnormal=1 theo rule
- Không bị ghi đè thành0 chỉ vì chạy lại Detect.

## TC_MOBILE_080 — [High] [Negative] Shopee loại số lũy kế chẵn tròn mà vẫn dùng giá mobile

**Module:** Tính WS/MS và abnormal

**Trạng thái:** OPEN · High · Functional · LAMTT

**Điều kiện:** PI Shopee trong list có giá mobile hợp lệ; có PI đối chứng ngoài list với cùng lịch sử số bán.

**Các bước:**

1. Chuẩn bị lũy kế hợp lệ và một record chẵn tròn.
2. Chạy Detect/WS cho hai PI.
3. So số bán đã làm sạch và GMV.

**Test Data:**

- Hôm trước=951
- Hôm nay có record1000 và1051
- Mobile=100.000
- Web=150.000

**Expected Result:**

- Record1000 bị loại theo rule Shopee
- Lũy kế hợp lệ hôm nay=1051, sold=100
- PI trong list GMV=10.000.000
- Số bán sau làm sạch giống PI đối chứng.

## TC_MOBILE_081 — [Medium] [Edge] Kỳ monthly tháng2 không thừa hoặc thiếu ngày

**Module:** Lịch chạy và khóa tháng

**Trạng thái:** OPEN · Medium · Functional · LAMTT

**Điều kiện:** Có dữ liệu tháng2/2027 và hai ngày đầu tháng3; dateRun chưa DONE.

**Các bước:**

1. Chuẩn bị giá/số bán ngày28/02,01/03,02/03.
2. Chạy DAG03/03/2027.
3. So khoảng Mobile và PIM.

**Test Data:**

- dateRun=2027-03-03
- Mobile=01/02–02/03,30 ngày
- PIM=01–28/02
- 28/02 sold10 giá100.000
- 01–02/03 sold20/ngày giá200.000
- Không có history ngày khác

**Expected Result:**

- Mobile xét khoảng30 ngày
- PIM tháng2 chỉ cộng28/02: sold10, gmv1.000.000
- Không tạo ngày29/02 và không đưa tháng3 vào PIM tháng2.

## TC_MOBILE_082 — [Medium] [Positive] Luồng weekly có kết quả trước10 giờ thứHai

**Module:** Vận hành và lỗi

**Trạng thái:** OPEN · Medium · Performance · LAMTT

**Điều kiện:** Môi trường đại diện có khoảng6000 PI và đủ history; scheduler/connection hoạt động, đồng hồ theo giờ VN.

**Các bước:**

1. Ghi thời điểm DAG weekly bắt đầu lúc00:00 thứHai.
2. Theo dõi Mobile→Detect→Calculate đến khi dữ liệu có thể đọc.
3. Kiểm kết quả PIW và thời điểm sẵn sàng.

**Test Data:**

- Khoảng2000 PI/sàn
- 3 sàn VN
- Mốc bắt đầu00:00 và có số10:00 cùng thứHai
- Ghi image/config/tải môi trường

**Expected Result:**

- Luồng chạy đúng thứ tự
- PIW đủ dữ liệu kiểm tra đã sẵn sàng trước hoặc tại10:00 theo mốc BA
- Lưu thời gian từng job và kết quả đối soát
- Nếu chỉ chạy mô phỏng ngoài lịch, báo số đo thời lượng, chưa xác minh lịch thực.

## TC_MOBILE_083 — [Medium] [Negative] Mobile Override không mở khóa sync của Restricted Industries

**Module:** Tích hợp 3 sàn và regression

**Trạng thái:** OPEN · Medium · Functional · LAMTT

**Điều kiện:** Có PI thuộc ngành/kỳ đã khóa sync theo rule hiện hành và một PI đối chứng không khóa; quyền test đủ đọc cờ và output.

**Các bước:**

1. Chụp ngành, kỳ khóa và trạng thái sync baseline.
2. Thay giá nguồn mobile, chạy luồng WS/MS.
3. So hành vi sync thông tin PI với baseline.

**Test Data:**

- PI-A thuộc ngành khóa với kỳ cụ thể đã xác nhận
- PI-B không khóa
- Giá mobile khác web
- Ghi ngành/kỳ thực tế vào evidence

**Expected Result:**

- PI-A vẫn tuân thủ khóa sync thông tin theo rule Restricted Industries
- Giá mobile không tự mở khóa
- PI-B vẫn sync theo rule thường
- Không đồng nhất khóa sync với khóa sửa số bán tháng.

## TC_MOBILE_084 — [High] [Edge] Ngày không có giá niêm yết bị loại khỏi trung bình giá gốc

**Module:** Tính WS/MS và abnormal

**Trạng thái:** OPEN · High · Functional · LAMTT

**Điều kiện:** PI có một ngày giá mobile thật và một ngày INFERRED; ngày INFERRED không có giá niêm yết hợp lệ từ crawl thường.

**Các bước:**

1. Chuẩn bị hai ngày với giá niêm yết khác trạng thái.
2. Chạy WS sau khi chốt cách chọn giá gốc ngày INFERRED.
3. So mẫu số của các trường giá trung bình.

**Test Data:**

- D1 mobile sell100.000, original125.000, sold10
- D2 INFERRED sell100.000, web originalNULL, sold10
- Không có ngày khác tham gia kỳ

**Expected Result:**

- Nếu D2 không có giá niêm yết theo rule đã chốt: D2 vẫn tham gia avg_sell_price
- avg_sell_price=100.000
- avg_price chỉ dùng D1=125.000
- avg_discount chỉ dùng D1=20%
- Need Confirm: BA phải chốt nguồn/chọn giá niêm yết ngày INFERRED
- chưa thực thi assertion này với oracle chưa chốt.

## TC_MOBILE_085 — [High] [Positive] Tính lại tuần do buff giữ giá ngày và giá niêm yết đã chốt

**Module:** Tính WS/MS và abnormal

**Trạng thái:** OPEN · High · Functional · LAMTT

**Điều kiện:** PIW tuần trước đã tính; có ngày giá thật và ngày giá suy ra đã lưu; Detect phát hiện buff và tuần readjustable=true.

**Các bước:**

1. Chụp giá bán/niêm yết đã dùng của từng ngày trong PIW.
2. Chuẩn bị số buff khiến Detect sửa số bán; giữ fixture đủ phân biệt việc tính lại giá.
3. Chạy luồng tính lại tuần do buff.
4. So giá từng ngày và số bán/GMV mới.

**Test Data:**

- D1 đã chốt sell100.000, original125.000
- D2 đã chốt inferred110.000, original150.000
- Sau chốt có giá nguồn mới khác giá đã chốt
- Sold sau sửa D1=10,D2=20

**Expected Result:**

- Theo BA BR-12: D1/D2 giữ nguyên giá bán và giá niêm yết đã chốt
- Chỉ tính lại số bán và các kết quả phụ thuộc số bán
- GMV mới=10×100.000+20×110.000=3.200.000
- Need Confirm: Dev rerun Mobile có thể cập nhật giá nguồn mới
- phải chốt cách bảo vệ giá đã chốt khi chạy luồng buff.

## TC_MOBILE_086 — [Medium] [Edge] Thay list giữa lượt chạy không đổi snapshot đang xử lý

**Module:** Vận hành và lỗi

**Trạng thái:** OPEN · Medium · Functional · LAMTT

**Điều kiện:** Có hook tạm dừng sau khi job đọc list; chạy liên tục không có retry để tránh cơ chế đọc lại list khi resume.

**Các bước:**

1. Cho job đọc list rồi tạm dừng trước batch.
2. Thêm PI-C vào database list.
3. Tiếp tục job hiện tại.
4. Chạy lượt mới và so tập PI được đọc.

**Test Data:**

- List lúc bắt đầu=A,B
- Thêm C sau khi đọc list
- C có history/mobile hợp lệ
- Lượt tiếp theo dùng job/dateRun mới phù hợp

**Expected Result:**

- Theo Dev: lượt đang chạy chỉ xử lý snapshotA,B
- C chưa được xét ở lượt này
- Lượt mới đọc list cóC
- Việc áp giá cho C vẫn phải tuân thủ ngày hiệu lực BA
- Không suy kết luận này sang retry vì Dev nói đọc lại list khi resume.

## TC_MOBILE_087 — [High] [Edge] Ngưỡng giá trung bình100 triệu áp trên giá mobile VN

**Module:** Tính WS/MS và abnormal

**Trạng thái:** OPEN · High · Functional · LAMTT

**Điều kiện:** PI VN có đủ các ngày trong khung abnormal; giá đều nhau nên ratio=1; không có rule số bán bật cờ.

**Các bước:**

1. Chuẩn bị hai fixture giá mobile ngay dưới và đúng ngưỡng.
2. Chạy WS cho từng PI.
3. So abnormal theo giá.

**Test Data:**

- A: giá mobile mọi ngày=99.999.999
- B: giá mobile mọi ngày=100.000.000
- Web ổn định thấp hơn ngưỡng
- Khung gồm7 ngày và ngày liền kề

**Expected Result:**

- A không bật abnormal do ngưỡng trung bình
- B bật abnormal vì giá trung bình≥100.000.000
- Rule dùng giá ngày mobile của VN
- Lưu kết quả riêng hai fixture.

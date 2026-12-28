# Review thiết kế 78 case 08-F01 — 09/11/2026

Kết luận: không nên dùng nguyên bộ 78 case như một bộ đã hoàn thiện. Bản review trước đã bổ sung coverage nhưng chưa kiểm tra đủ sự chồng lặp, khả năng fixture phát hiện lỗi và sự nhất quán của expected. Đây là review thiết kế, không phải kết quả execute.

Nguồn đối chiếu: BA FRD v0.5 BR-01–13/EC-02/S8; Dev mobile-price-override mục4,5,6,7,8,10; test plan T01–T09; baseline ws-ms-calculation. Đã đọc cả bảy cột của 78 case. Chi tiết từng ID ở file CSV cùng tên.

## Những dòng nên gộp

| Dòng | Đưa vào | Lý do |
|---|---|---|
| 027 | 008 | Cùng fixture ba giá bán và giá gốc; bổ sung assertion PIW avg_price/avg_discount vào cùng lượt chạy. |
| 030 | 036 | Cùng ngày03, cùng ranh giới tháng; giữ fixture số bán cụ thể của030. |
| 056 | 002 | Thêm biến thể giá mobile hợp lệ trước start vào kiểm tra chờ first-valid; không bỏ coverage trước-start. |
| 058 | 009 | Nhiều nguồn mobile là requirement thật BR-05; đưa thành biến thể nguồn của case gộp nhiều record/ngày. |
| 068 | 039 | Bổ sung assertion sáu trường *_old và bốn trường giá web NULL vào kiểm tra override lần đầu. |

Gộp không có nghĩa bỏ assertion. Nếu một vòng chạy cần nhiều biến thể thì lưu expected và actual riêng từng biến thể. Không đánh PASS toàn bộ chỉ vì một biến thể đạt.

040/070/041 cần chỉnh phạm vi: 040 chạy thật lại cùng dữ liệu để kiểm idempotency; 070 chỉ kiểm job DONE thoát sớm; 041 kiểm dữ liệu về muộn đổi INFERRED thành ACTUAL. Job thoát sớm không chứng minh idempotency của xử lý dữ liệu.

## Lỗi fixture/expected quan trọng

- **021:** chỉ có giá thật100k khiến suy dây chuyền cũng ra100k. Fixture thay thế: D=10/10/2026; giá thật11/07=100k và08/10=200k. Ngày09/10 suy150k; ngày10/10 chỉ còn giá thật08/10 trong90 ngày, phải suy200k. Nếu dùng nhầm giá suy09/10 thì có thể ra175k.
- **031/078:** ngày không crawl không tự là ngày miss. Nếu có giá thật trong90 ngày thì phải INFERRED. Đặt ngày miss trước ngày giá thật quay lại, đồng thời chứng minh PI đã kích hoạt mobile từ trước hơn90 ngày. Với078:01/10 miss;02/10 giá100k sold10;03/10 giá200k sold1; các ngày khác không có history; expected tổng vẫn giữ được.
- **044:** hai giá33333/33334 chỉ tạo33333.5, không test được rounding hai chữ số. Steps còn ghi ba giá. Dùng ba ngày thật100000/100000/100001 để suy100000.333…; chốt thứ tự làm tròn và ép kiểu GMV trước khi PASS/FAIL.
- **067:** hai version khác giá web có thể đều bị override về cùng giá mobile nên không nhận ra chọn nhầm version. Hai version phải khác cả số bán/cột được bảo toàn; giữ cùng crawled_date và khác updated_date.
- **077:** không phân biệt hai lần crawl với hai version của cùng record. Dev mục5.2 nói latest theo ngày nhưng query mục8 dùng `LIMIT 1 BY variant_item_id, crawled_date`. Phải tách hai thời điểm crawl (case009) khỏi cùng timestamp nhưng cập nhật lại (case077), và chốt oracle phiên bản trước khi kết luận lấy min từ version cũ là đúng.
- **072:** 5 PI thường xử lý xong trước1 phút. Cần delay/hook có kiểm soát để thật sự gây timeout sau checkpoint. Không yêu cầu processing đúng một lần nếu retry có thể replay; cần kiểm không mất dữ liệu và kết quả cuối không bị nhân đôi.
- **016/017:** dãy đối xứng hoặc các giá bằng nhau có thể cho cùng output khi thuật toán lấy thiếu ngày. Đổi thành giá bất đối xứng và ghi rõ từng ngày.

## Case có nhiều kết quả độc lập

054 gộp sửa GMV và giữ abnormal;060 trộn số0/số tròn/buff;066 trộn lịch ngày01 với tháng2;073 dùng lượt monthly để kết luận cả deadline weekly;075 gộp gift và Restricted Industries. Cần tách case hoặc ít nhất tách dữ liệu, lượt chạy và kết quả; không dùng một status để che phần chưa chạy. Vì vậy chưa chốt tổng số cuối là73 chỉ từ phép trừ78−5.

## Những case giống nhau nhưng nên giữ

- 038/063/064/065: lần lượt tuần vắt tháng không cho sửa Solr, tuần vắt tháng cho sửa, tuần trọn tháng đã khóa, và ngoại lệ khi chốt tháng.
- 046/072: pod bị dừng và Airflow timeout là hai nguyên nhân recovery khác nhau; cần xác nhận timeout có thật.
- 051/052/053: ba integration nguồn Shopee/Lazada/TikTok; chỉ giữ giá trị riêng nếu thật sự đối chiếu nguồn→CH, không chỉ seed lại cùng loại fixture.
- 025/078: WS và MS dùng luồng tính kỳ khác nhau; có ích khi kiểm output thật từng loại kỳ.
- 055/074: kiểm CH/Solr và kiểm nơi tiêu thụ trên UI/export khác nhau.
- 049/076: lỗi đọc một phần PI và recovery ad hoc sau sửa nguồn khác nhau.
- 059: chưa có oracle giá niêm yết INFERRED hoàn chỉnh do BA TBD; đây là yêu cầu cần chốt, không phải case dư.

## Coverage vẫn còn cần hoàn thiện

- BR-10: ngày có giá bán nhưng không có giá niêm yết bị loại khỏi avg_price/avg_discount, vẫn tham gia avg_sell_price; chưa có fixture độc lập rõ ràng.
- BR-12: bằng chứng giữ cả giá ngày và giá niêm yết đã chốt khi Detect tính lại tuần do buff; không thể thay bằng chỉ test force-rerun Mobile.
- Dev5.1: snapshot danh sách khi job bắt đầu/đọc lại khi resume chưa được kiểm trực tiếp; cần chốt hành vi nếu list thay đổi giữa hai lượt.
- Abnormal ratio đúng10/vượt10 và ngưỡng giá trung bình100triệu chưa có đủ đối chứng.

CSV review ghi rõ xử lý từng ID. Các case có Need Confirm vẫn cần chốt oracle; review này không chứng minh implementation đúng. Google Sheet chưa thay đổi trong lượt review.

# Rà soát độ bao phủ 08-F01 (09/11/2026)

## Kết luận

Bộ 55 case trong Google Sheet là 55 dòng của template cũ được thay thế, **không phải số case tối ưu được suy ra từ yêu cầu**. Đối chiếu BA FRD v0.5, technical spec và ma trận T01–T09 của test plan cho thấy 55 case đã có các rule lõi nhưng thiếu nhánh riêng để phát hiện một số lỗi về hiệu lực list, ClickHouse version, lịch khóa tháng, vận hành và regression. Không nên tuyên bố bộ 55 case đã cover đủ.

Đã soạn **23 case bổ sung, TC_MOBILE_056–078**. Tổng thiết kế hiện tại: **78 case**, chưa chạy nên status dự kiến là `OPEN`. Các case có mâu thuẫn BA–Dev hoặc rule TBD được gắn `Need Confirm`; điều này không thay thế việc BA/Dev chốt expected. 78 cũng chưa đồng nghĩa đạt 100% coverage nếu tài liệu thay đổi hoặc phát hiện luồng mới.

## Khoảng trống và case bổ sung

| Nhóm | Điều bộ 55 case chưa tách rõ | Case mới | Căn cứ |
|---|---|---|---|
| Hiệu lực list | Record mobile trước start date; đổi list không tự tính lại kỳ cũ | 056–057 | BA BR-01–03 |
| Giá thật | Gộp hai loại record mobile; nhiều version của cùng variant trong một ngày | 058, 077 | BA BR-05, change log v0.5; Dev 5.2; NC-01 |
| Giá suy ra | Giá niêm yết của ngày suy giá còn TBD, cần case riêng để chốt oracle | 059 | BA BR-10; NC-08 |
| Số bán/abnormal | Làm sạch số 0/số tròn/buff giữ nguyên; kỳ toàn miss không xét giá; giá mobile tự làm bật abnormal | 060–062 | BA BR-08/11; WS/MS baseline |
| Khóa tháng/lịch | Tuần vắt tháng `readjustable=true`; tuần cũ trọn tháng khóa; ngày 03 xử lý tuần cuối; ngày 01 là T2 và tháng 2 | 063–066 | Dev 4.2, 6.4; BA BR-12 |
| ClickHouse/rerun | Đọc version mới nhất trước merge; đủ sáu cột `*_old`; web gốc NULL; job DONE vs force rerun; crawler ghi web lại sau override | 067–071 | Dev 5.3–5.5, 10; NC-04 |
| Reliability/scale | Timeout thật và retry; 6.000 PI, batch 500, deadline WS | 072–073 | Dev 7; BA S4 |
| Downstream/regression | Market Insight/Product Management/Export; gift và Restricted Industries | 074–075 | BA S8; test plan T09 |
| Khắc phục lỗi | PI lỗi đọc giá được tính ad hoc sau khi sửa nguồn | 076 | BA EC-02; NC-06 |
| Monthly aggregate | PIM tính đầy đủ sold, GMV, các giá trung bình khi có ngày miss | 078 | BA BR-09/10 |

## Tình trạng đồng bộ

- Google Sheet hiện có 56 hàng vật lý: 1 header và 55 case. Google Sheets MCP đang cung cấp đọc/ghi ô, **không có thao tác thêm hàng hoặc resize tab**. Thử ghi `B57:H57` trả lỗi HTTP 400 `exceeds grid limits; Max rows: 56`, nên 23 case mới đã được lưu ở CSV, chưa được ghi vào Google Sheet.
- File bổ sung: `TestCases_08-F01_Mobile_Price_WS_MS_BoSung_056-078.csv`.
- File tổng hợp: `TestCases_08-F01_Mobile_Price_WS_MS_DayDu_78.csv`.
- Sau khi tab được tăng tối thiểu lên 79 hàng, ghi case mới vào `B57:H79`; `J57:M79` đặt `OPEN`, Priority theo tiền tố tên case, `Functional` cho các case trừ **TC_MOBILE_073 = Performance**, assignee `LAMTT`. Giữ Actual Result và Bug ID trống khi chưa execute.

## Lưu ý đánh giá

- TC_MOBILE_058/077 sẽ cho output BA khác Dev hiện mô tả; chỉ đánh PASS sau khi NC-01 được chốt.
- TC_MOBILE_059 chưa có oracle giá niêm yết ngày suy ra; cần BA chốt NC-08.
- TC_MOBILE_070/071 phụ thuộc quyết định lưu và tính lại giá theo NC-04.
- TC_MOBILE_076 cần Dev cung cấp lệnh ad hoc và cách phát cảnh báo theo NC-06.
- Không lấy số lượng 78 làm tiêu chí đủ coverage. Tiêu chí là mỗi rule/nhánh rủi ro có oracle, dữ liệu và bằng chứng chạy độc lập.

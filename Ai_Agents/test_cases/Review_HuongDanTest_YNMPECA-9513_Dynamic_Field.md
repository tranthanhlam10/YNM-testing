# YNMPECA-9513 — Review testcase và hướng dẫn test Dynamic Field

Ngày review: 08/12/2026. Phạm vi: 67 testcase, 14 module, Phase 0 Việt Nam.

**Cách đọc nhanh:** nếu mới làm quen tính năng, bắt đầu từ **mục 5.1–5.3** để hiểu dữ liệu và thao tác lưu; đọc **5.4–5.6** cho bulk/job/Sync; làm bài mẫu **5.10** để thấy dữ liệu trước–sau. **Mục 9** có ảnh UI kèm cách thao tác; **mục 10** giải thích database, sơ đồ liên kết và ví dụ dữ liệu. Mục 3–4 dùng để rà coverage và câu hỏi cần confirm; mục 6 dùng khi chuẩn bị chạy bộ test đầy đủ.

## 1. Kết quả review

**Bộ testcase bao phủ các luồng chính nhưng chưa đủ cơ sở xác nhận đáp ứng toàn bộ yêu cầu BA để nghiệm thu.** Đây là review thiết kế testcase; chưa chạy tính năng, seed dữ liệu, job hay benchmark. Trạng thái OPEN trong Sheet không phải bằng chứng chức năng đã đạt.

Đã đối chiếu phần S2–S8 của FRD 07-F01 1.7 với testcase và quyết định BA ngày 30/11, chốt kỹ thuật ngày 07/12. Phần S6 có **77 mã AC** trong bản gộp đang đọc (đếm các heading AC, không đếm mọi dòng Examples thành một AC). 67 testcase có thể gộp nhiều AC; số testcase không đại diện phần trăm coverage. Không công bố coverage 100% khi còn thiếu biến thể và oracle còn dùng FRD cũ.

**Ba việc phải xử lý trước khi sign-off:**

1. Đổi oracle của các case đang dùng FRD cũ sang quyết định BA đã chấp nhận; ghi deviation và phiên bản baseline được duyệt.
2. Bổ sung các tình huống thiếu ở mục 3, đặc biệt xóa/archive trước Save và bulk ghi ngay, hai người cùng sửa, regression UI cũ.
3. Chốt cấu hình vận hành, lock baseline, benchmark và evidence Data Team ở mục 4; chạy test và lưu bằng chứng.

Ghi chú review đã được đặt tại cột **REMARKS** của 41 testcase liên quan. Nội dung testcase/Expected Result và kết quả thực thi hiện có không được thay trong lượt review. Vì vậy, với case có Expected cũ, đọc REMARKS trước khi execute; không lấy câu FRD cũ để tự mở bug cho hành vi BA đã chấp nhận.

## 2. Nguồn và cách chọn kết quả đúng

- [Testcase hiện tại](https://docs.google.com/spreadsheets/d/1gL1RVHoVthufVxuio4Bw2i3mo3ezpEkaRLLwlzw4H4k/edit#gid=1704880699).
- [FRD BA 07-F01](https://git.portal.younetmedia.com/YNM/product-ai-docs/-/blob/feature/dynamic-field/EcomHeat/specs/07-dynamic-field/business-specs/07-F01-dynamic-field-product-management.md): nguồn BR/AC/UX/NFR.
- [Quyết định BA–Dev và các lệch FRD](https://git.portal.younetmedia.com/YNM/product-ai-docs/-/blob/feature/dynamic-field-dev/EcomHeat/specs/07-dynamic-field/technical-specs/_code-vs-business-gaps.md): A1–A3, B1–B7, C1–C4; đặc biệt phần “Đã chốt”.
- [Technical spec README](https://git.portal.younetmedia.com/YNM/product-ai-docs/-/blob/feature/dynamic-field-dev/EcomHeat/specs/07-dynamic-field/technical-specs/README.md): kiến trúc và bốn gói triển khai.
- [Jira 9513](https://jira.younetco.com/browse/YNMPECA-9513) là task technical spec; story tính năng là [9510](https://jira.younetco.com/browse/YNMPECA-9510). Review này không xác minh trạng thái deploy hiện tại.

Bản đối chiếu nằm trong `docs/reference/ECI/dynamic-field/dynamic-field-ba-docs.md` và `dynamic-field-dev-docs.md` của workspace YNM-testing. Đây là snapshot đã dùng để lập test plan; review không khẳng định tài liệu online chưa có cập nhật sau snapshot.

Quy tắc chấm: BA là nguồn nghiệp vụ; quyết định BA chấp nhận trong bảng gaps giải thích phần FRD chưa sửa. Khi chỉ có đề xuất Dev chưa duyệt thì để Need Confirm. Không mở lại các quyết định đã có câu trả lời. Nếu reviewer yêu cầu nghiệm thu đúng FRD nguyên văn, chín AC sau còn lệch: US-04-AC-08, US-05-AC-05, US-06-AC-08, US-07-AC-03/06/07/08/14, US-09-AC-05. Cần BA/QA Lead thống nhất baseline ký nghiệm thu.

## 3. Coverage và phần cần bổ sung

Trong bảng dưới, hậu tố `ED_007` nghĩa là `TC_9513_ED_007`. “Có case” chỉ nói về thiết kế; không nói đã test pass.

| Nhóm BA | Case đang có | Nhận xét review |
|---|---|---|
| US-01: xem cột, detail, quyền và lỗi đọc | PM_001–003, AU_001, HI_001 | Luồng chính có. Bổ sung regression cột hệ thống, tooltip/nền cột và nhãn lịch sử Set/Cleared/—. |
| US-02: lọc | FL_001–005 | Có numeric boundary, AND, chip, Text có dấu. Thiếu Only unset cho Text; dấu phẩy trong filter; xác nhận mapping Base Size/Bundle; regression toàn bộ control cũ. |
| US-03: sửa từng PI | ED_001–007, AU_001–002, HI_001, JB_009 | **Chưa có steps trực tiếp cho AC-11** xóa/archive trước Save. JB_009 không thay test hai user inline edit AC-07. Bổ sung chuyển lỗi Text ở AC-04. |
| US-04: Set bulk | BK_001/002/004–008, HI_001 | **Thiếu nhánh AC-10** PI đã tick bị xóa/archive trước Confirm ở lượt <1.000. Thiếu overwrite=0 và phân biệt validation required với disable vì preview. |
| US-05: Clear bulk | BK_001/003/004/006–008, HI_001 | **Thiếu nhánh AC-08** Clear <1.000 có xóa/archive. BK_006 chưa nêu chạy Clear để phủ AC-06 thay đổi scope lúc popup mở. |
| US-06: Report Sync | RS_001–004, SY_001/004–009 | Có luồng/lock/concurrency. Bổ sung expected tooltip cả ba mode và lock tooltip; sửa oracle filter All Fields; xác nhận lock boundary. |
| US-07: job nền | BK_006–007, JB_001–009, AU_002 | Có main flow, retry/race. Oracle JB_004–006 còn lỗi thời; thiếu assertion Progress nhiều job/empty và payload toast Set/Clear nhiều field. |
| US-08: field lifecycle | DF_001–007 | Có create/delete/permission/race. Bổ sung search client-side theo tên và đúng thứ tự tại các nơi dùng field; API nội bộ là đường nghiệm thu đã chốt. |
| US-09: downstream | SY_002–004, WS_001–003 | Có All Fields/Only Labels/snapshot/industry. Sửa oracle tính lại tuần; cần evidence mapper/writer thật và regression mapping cũ, không chỉ số doanh thu. |
| S4: NFR | PF_001–004 | Có target và kích cỡ dữ liệu. Protocol và bằng chứng chưa có; 11 user tương tác và 11 job đồng thời phải là hai workload riêng. |
| S8: regression | PM_001, FL_005, HI_001, RS/SY/WS | Coverage còn một phần: Set Label/Clear Label; cột hệ thống; khoảng 28 control cũ; form Sync Title/Description/Period/Create another; Progress job cũ; mapping Industry/Category/Model/Brand/Label trong WS/MS. |

### Checklist bổ sung có thể chạy được

| Ưu tiên | Tình huống và cách dựng | Điều kiện đánh giá | Neo BA |
|---|---|---|---|
| High | Hai phiên cùng mở PI, lần lượt lưu 3 rồi 7 | Một value cuối là 7, audit hai người đúng thứ tự ghi thực tế | US-03-AC-07 |
| High | Mở ô sửa, phiên khác xóa PI hoặc archive **trước khi backend đọc**, rồi Save | Không ghi, không audit đổi; giữ nội dung gõ, báo lỗi. Test hai biến thể riêng | US-03-AC-11 |
| High | Tick 3 PI; xóa/archive 1 PI trước Confirm; Set dưới 1.000 | Hai PI hợp lệ được ghi, không tái tạo PI bị xóa; số OK/SKIP và audit đúng | US-04-AC-10 |
| High | Lặp bộ trên bằng Clear, mọi PI ban đầu có value | PI hợp lệ được gỡ, PI SKIP không audit; không dùng job ≥1.000 thay lượt ghi ngay | US-05-AC-08 |
| Medium | Pack Type chứa text, bật Only unset rồi bỏ tick | Contains bị xóa/disable; bỏ tick không khôi phục text; 0 ở Number không được coi là trống | US-02-AC-02 |
| Medium | Popup Set chọn field chưa PI nào có value | overwrite=0 là dòng chữ thường, không cảnh báo ghi đè; preview hoàn tất mới xác nhận | US-04-AC-04 |
| Medium | Không chọn field/value, bấm xác nhận ở Set/Clear | Đúng lỗi required; không tự giả định mọi trạng thái thiếu dữ liệu đều disable nút | US-04-AC-01, US-05-AC-01 |
| Medium | Text: +5 → +5 hộp → Hộp Túi; chuỗi >255 có ký tự cấm | notText → invalidChars → hết lỗi; quá dài ưu tiên tooLong | US-03-AC-01/04 |
| Medium | Mở Clear theo filter, thêm PI trước Confirm và sau Confirm | Tập gồm PI thêm trước Confirm, không gồm PI thêm sau Confirm | US-05-AC-06 |
| Medium | Thực hiện Set Label/Clear Label và các control cũ trên dữ liệu đối chứng | Kết quả không đổi sau bổ sung Segmentation; giữ riêng dữ liệu test label | S8 |

Đây là gap trong testcase, chưa phải defect sản phẩm. Có thể bổ sung biến thể vào case cùng setup hoặc tạo case riêng nếu cần pass/fail độc lập; review này chưa thêm số lượng testcase mới.

### Những Need Confirm đã có câu trả lời

| Case | Quyết định đã ghi nhận | Ảnh hưởng khi test |
|---|---|---|
| FL_001 | Filter cho phép dấu phẩy ngăn nghìn và thập phân; ô value không nhận dấu phẩy | `1,000` trong filter khác `1,000` trong ô Set |
| ED_002 | Lưu Number 15 chữ số có nghĩa; vượt thì làm tròn | Không đòi lưu vô hạn độ chính xác; kiểm `0.1234567890123456789 → 0.123456789012346` |
| BK_008 | Solr bulk ghi ngay có thể cập nhật một phần khi lỗi | Không đòi rollback tất cả; snapshot/đối soát từng ID |
| JB_004–005 | Không Paused, không lịch retry 1/5/15, không hai trần 60 phút | Không chờ 60 phút để đòi Failed; dùng cửa sổ kiểm retry được thống nhất |
| JB_006 | Giao lại chunk có thể đếm lại và DONE sớm | Phải đọc đủ PI sau khi hết lô; toast không đủ bằng chứng |
| JB_007, DF_005 | Không xóa field qua API khi còn job, kể cả chưa có value | DELETE thường trả 409; test field biến mất cần fixture race được Dev hỗ trợ |
| JB_008 | Archive đúng khe đọc–ghi có thể vẫn nhận value/audit | Phân biệt với archive trước đọc và với PI bị xóa |
| HI_002 | Audit có thể trễ/thiếu/trùng trong nhánh lỗi | Lưu bằng chứng, không đòi exactly-once ngoài scope; SLA vẫn cần chốt |
| RS_004 | Filter All Fields trả cả Only Segmentation | Sửa oracle “chỉ trả đúng mode”; mode mới vẫn có nhánh lọc riêng |
| AR_001 | Approve Analysis Report phải chép Segmentation như mapping | Không hỏi lại có thực hiện hay không; còn việc BA bổ sung BR chính thức |
| WS_002 | Tính lại tuần dựng lại doc từ PI hiện tại | Snapshot cũ 4, PI hiện tại 9 → sau tính lại là 9 |

Giới hạn 200 dòng history, ẩn Progress với view-only, trần 10.000 ID cho super system admin, tạo/xóa field qua API và release VN trước cũng đã được chốt ngày 07/12.

## 4. Các câu hỏi thực sự còn cần confirm

| Mã | Cần quyết định/cung cấp gì | Người xác nhận | Ảnh hưởng |
|---|---|---|---|
| C1 | Phiên bản FRD/biên bản làm baseline nghiệm thu sau 9 AC lệch và BR cho Analysis Report; phê duyệt deviation theo bảng gaps | BA + QA Lead/PM | Tránh chấm ngược quyết định BA; chưa sign-off đúng nguyên văn FRD 1.7 |
| C2 | Baseline 02-F01: timezone, công thức kỳ mở/chốt, mốc biên inclusive và industry dùng để xét lock khi PI đổi ngành | BA + Data Team | SY_004/005, SY_002 và WS_003 không tự suy rule lock |
| C3 | Queue/worker route, retry interval/config, pod/prefetch/slot; điểm dừng và fault injection; thời gian quan sát, cách dọn job QA | Dev + Infra + QA | JB_002–008/SY_009; không kéo dài job hạ tầng dùng chung thiếu kiểm soát |
| C4 | SLA hoặc cửa sổ poll audit API/bulk; mốc phân biệt trễ với thiếu dòng | Dev + QA | HI_002/PF_004; SLA chưa chốt không biến thành assert 0 giây |
| C5 | Route Sync industry chiều 1, cú pháp danh sách field/mapper, writer cuối; evidence E1/E1b/E2 | Data Team | Chưa có bằng chứng nghiệm thu BR-29 chỉ từ spec App |
| C6 | Số mẫu, warm-up/cache, metric UI hay API, cấu hình staging, log bắt đầu ghi/lô cuối; lịch tải 11 user và 11 job | QA + Dev Lead + Infra | Chưa kết luận P50/P95 từ vài lượt thủ công hoặc tracker DONE |
| C7 | Có rollout TH không, field TH nào và lock policy TH | BA/PM | Còn mở nhưng không chặn Phase 0 VN; không seed mặc định bộ VN sang TH |

Không cần hỏi lại “có rollback toàn bộ không”, “retry có Failed sau 60 phút không” hoặc “tính lại tuần có giữ snapshot cũ không”: các câu này đã được trả lời trong nguồn quyết định.

## 5. Hiểu logic trong vài phút

### Field, value và snapshot là ba thứ khác nhau

**Field definition** là định nghĩa dùng chung, ví dụ Pack Size có kiểu Number. **PI value** là giá trị trên từng sản phẩm, ví dụ PI A có Pack Size=6, PI B chưa gắn. **Snapshot PIW/PIM** là bản dữ liệu theo tuần/tháng; sửa PI không tự sửa mọi record tuần/tháng đã tồn tại.

Bốn field VN: Pack Size, Base Size, Bundle là Number; Pack Type là Text. Một PI giữ tối đa một value cho mỗi field. `0` là giá trị hợp lệ; ô trống là chưa gắn. Clear gỡ value, không đổi thành số 0.

```mermaid
flowchart LR
  D[Field definition] --> P[PI: giá trị hiện tại]
  P -->|Sửa ô hoặc Set/Clear| P
  P -->|Job WS/MS tạo hoặc tính lại kỳ| W[PIW/PIM theo tuần/tháng]
  P -->|Report Sync theo mode và kỳ| W
  P -->|Analysis Report approve| W
  P -->|Sync industry: field được chỉ định| W
```

**Ví dụ:** tuần T đang lưu Pack Size=4. Bạn đổi PI thành 9: bảng/detail PI thành 9, tuần T vẫn 4 nếu chưa writer nào chạy. Sync đúng kỳ và không bị lock thì record T thành 9. Tính lại tuần theo quyết định A2 cũng có thể chụp lại 9. Không lấy giả định “snapshot bất biến” để chấm mọi luồng.

### Sửa và lọc

Number nhận 0–1.000.000, kể cả thập phân. Ô value trim đầu/cuối, bỏ số 0 thừa; số âm/dấu phẩy/cú pháp như `.5`, `5.`, `1e-7` bị chặn ở UI. Text trim đầu/cuối, tối đa 255 ký tự sau trim, giữ khoảng trắng giữa; không nhận chuỗi chỉ là số hay ký tự cấm. Kiểm rule value ở FE là quyết định đã chấp nhận; API vẫn phải kiểm quyền và shape request.

Enter hoặc bấm ra ngoài lưu; Esc hủy. Không đổi giá trị thì không tạo lịch sử mới trong lượt thường. History ghi khi value thực sự đổi; số PI xử lý không bằng số dòng audit vì một PI có thể no-op hoặc Clear nhiều field.

Filter Number dùng min/max inclusive; vượt biên được kẹp, min>max cho rỗng; không làm tròn max=1.555 thành 1.56. Filter Text là contains, không phân biệt hoa/thường nhưng phân biệt dấu. Các field/filter/Search kết hợp AND. Đổi filter/Search xóa lựa chọn PI cũ.

### Bulk: nhớ ba con số

| Con số | Ý nghĩa | Kiểm gì |
|---|---|---|
| 999 / 1.000 | <1.000 ghi ngay; từ 1.000 tạo job nền | Ngưỡng theo **số PI chọn**, không theo số PI thật sự đổi |
| 50.000 | Trần chọn toàn bộ kết quả cho Set/Clear | Test 49.999/50.000/50.001, không lẫn trần nhập Product ID Sync |
| 5.000 / 10.000 | Trần Product ID trên form Report Sync: user thường/super system admin | Không áp ngưỡng job Segmentation 1.000 để chặn form này |

Set chọn một field, áp cùng value. Clear chọn nhiều field, preview affected đếm PI có ít nhất một field sẽ mất value, không đếm số field. Preview là ảnh tại lúc đếm; **Confirm mới chốt tập ID**. PI thêm sau Confirm không được xử lý; PI đổi industry sau Confirm vẫn thuộc tập nếu chưa xóa/archive.

Job chạy độc lập với màn hình, không Cancel. PI bị xóa/archive trước đọc được SKIP; PI đã ra khỏi filter sau Confirm không tự bị SKIP. Giá trị cuối theo lượt ghi cuối. Queue giao lại chunk có thể làm Progress/DONE sai nhịp với dữ liệu cuối, nên phải so record theo tập ID đã chốt.

### Ba mode Report Sync

| Mode | Segmentation | Mapping | Labels | Lock |
|---|---|---|---|---|
| All Fields | Ghi từ PI | Ghi từ PI | Ghi từ PI | Theo 02-F01; kỳ chốt thuộc industry lock bị SKIP |
| Only Segmentation | Chỉ field Segmentation đang mở | Giữ nguyên | Giữ nguyên | Cùng cổng lock như All Fields |
| Only Labels | Giữ nguyên | Giữ nguyên | Ghi từ PI | Giữ hành vi Labels của 02-F01; case hiện tại yêu cầu Labels vẫn đổi ở kỳ chốt |

Record ngoài kỳ/phạm vi không đổi; số kỳ không được cập nhật nhầm. PI trống field thì lượt sync xóa value cũ của field đó ở record đích. Không có record PIW/PIM thì SKIP, không tạo doc mới. “Không có record” khác “sold=0”: PIW có thể tồn tại với sold=0.

Danh sách field chốt khi tạo request; value PI đọc khi worker chạy. Vì vậy thêm field sau tạo request không tự đi vào request cũ; sửa value của field cũ trước worker thì worker đọc value mới. Lock plan cũng cần kiểm snapshot tại lúc tạo request theo baseline 02-F01.

### 5.1 Ai làm việc gì trong luồng này?

Bạn có thể đọc các phần dưới như một câu chuyện: **người dùng yêu cầu thay đổi → hệ thống ghi giá trị trên PI → một luồng riêng chép giá trị đó xuống dữ liệu tuần/tháng khi được yêu cầu**.

| Thành phần | Hiểu đơn giản | Việc làm trong tính năng |
|---|---|---|
| Màn hình / FE | Nơi bạn chọn, nhập và bấm nút | Kiểm định dạng value, gọi API, hiện dữ liệu và Progress |
| API / backend | Nơi nhận yêu cầu | Kiểm quyền, tìm đúng PI, ghi ngay hoặc gửi việc cho worker |
| Field definition | Danh mục các cột được phép dùng | Lưu tên, kiểu Number/Text, mã và trạng thái field trong MySQL |
| Solr | Nơi lưu và tìm dữ liệu sản phẩm | Giữ value hiện tại của PI và các record PIW/PIM; hỗ trợ lọc |
| Queue / hàng đợi | Danh sách công việc chờ xử lý | Giữ các lô PI để worker nhận; gửi yêu cầu chưa có nghĩa đã ghi xong |
| Worker | Chương trình làm việc ở phía server | Nhận từng lô, đọc PI, ghi dữ liệu, ghi audit và cập nhật tiến độ |
| Tracker | Phiếu theo dõi job | Lưu trạng thái và số đếm; màn hình đọc lại định kỳ để hiện Progress |
| Audit / Action history | Nhật ký giá trị đã đổi | Lưu người, thời gian, field và giá trị trước/sau trong Mongo |

Giải thích này dựa trên technical spec và các chốt BA đang tham chiếu, chưa phải kết quả quan sát build đã deploy. Tên queue, cỡ lô và cấu hình chạy thật cần đối chiếu môi trường khi test integration.

### 5.2 Khi mở màn hình, field xuất hiện như thế nào?

1. Hệ thống đã có định nghĩa field, ví dụ `Pack Size`, kiểu Number. Định nghĩa này chỉ nói “được phép có cột gì”, chưa gán value cho sản phẩm nào.
2. Khi mở Product Management, màn hình tải danh sách field đang mở và danh sách PI. Field sắp theo thứ tự tạo; mặc định cột Segmentation đang ẩn.
3. Bạn vào Column picker, bật Pack Size rồi Apply. Bảng lấy value Pack Size của từng PI để hiển thị: PI có 0 thì hiện 0, PI chưa gắn thì hiện Not set.
4. Cùng danh sách field đó được dùng ở Filter By, popup Set, popup Clear và tooltip Only Segmentation. Khi team mở field mới, các nơi này lấy được field sau nạp lại, không cần tạo riêng từng dropdown bằng tay.

**Ví dụ:** mở thêm field `QA Pack Group` không làm mọi PI tự có value “Hộp”. Cột mới có thể xuất hiện nhưng PI cũ vẫn Not set. Tester kiểm riêng hai việc: field có xuất hiện đúng không, và value trên từng PI có đúng không.

Nếu tải danh sách field lỗi, hệ thống không được coi như không có field rồi cho chạy bulk trên danh sách rỗng. Riêng tooltip Sync có fallback chữ Segmentation theo BA. Xem PM_003, DF_001 và RS_002.

### 5.3 Bạn sửa một ô rồi Enter: chuyện gì xảy ra?

**Ví dụ xuyên suốt:** PI A đang có Pack Size=4. Bạn muốn đổi thành 6.

| Bước | Bạn thấy/làm trên màn hình | Hệ thống xử lý | Cần kiểm |
|---|---|---|---|
| 1 | Bật Edit Mode, bấm ô Pack Size của A | Mở ô nhập chứa value hiện tại | Đang sửa đúng PI A và đúng field |
| 2 | Gõ 6 rồi Enter hoặc bấm ra ngoài | FE kiểm value theo kiểu Number; sai thì giữ ô sửa và báo lỗi | Nhập sai như -5 không được làm value lưu đổi |
| 3 | Chờ kết quả lưu | API kiểm quyền sửa, định nghĩa field và PI; đọc value hiện tại để so với value đích | Gọi thẳng API bằng user thiếu edit cũng phải bị từ chối |
| 4 | Lưu hợp lệ | Nếu 4 khác 6, ghi Pack Size=6 lên PI trong Solr; chỉ cập nhật field cần đổi | Các field khác và PI khác giữ nguyên |
| 5 | Ô về dạng hiển thị, có thông báo kết quả | Sau khi ghi value, API gửi sự kiện để worker ghi audit | Value có thể đã đúng trước khi dòng history xuất hiện |
| 6 | Reload bảng, mở detail, lọc Pack Size=6 | Đọc lại giá trị đã lưu và history | Cả bảng/detail/filter đều nhận A=6 sau commit |

Nếu gõ 4 khi PI vẫn là 4, hệ thống thấy không có thay đổi và bỏ qua ghi/audit mới. Nếu xóa hết nội dung rồi lưu, value bị gỡ và hiện Not set. Nếu nhấn Esc, màn hình bỏ bản đang gõ và giữ value cũ.

**Tại thời điểm này:** PI A đã là 6; record tuần/tháng đang lưu 4 vẫn có thể là 4. Sửa một ô Product Management không tự tạo Report Sync. Đây là lý do phải kiểm PI và PIW/PIM bằng hai bước riêng.

Về lịch sử: đường API ghi value trước, audit qua queue sau. Trong lượt thường phải có lịch sử tương ứng; nếu có lỗi đúng giữa hai bước thì có thể thiếu/trễ theo giới hạn đã chấp nhận. Không thấy history ngay chưa đủ kết luận value chưa lưu. Xem ED_001/006/007, HI_001/002.

### 5.4 Bạn bấm Set hoặc Clear cho nhiều PI: preview và Confirm khác nhau ở đâu?

**Set** là đặt cùng một value cho một field trên các PI chọn. **Clear** là gỡ value của một hoặc nhiều field, đưa về trạng thái trống.

Giả sử bạn đang lọc được A, B, C và chọn toàn bộ kết quả:

| PI | Pack Size trước | Pack Type trước |
|---|---|---|
| A | 4 | Hộp |
| B | 0 | Trống |
| C | Trống | Túi |

**Nếu Set Pack Size=6:**

1. Bạn mở Set Segmentation, chọn Pack Size, nhập 6.
2. API preview đếm A và B đang có value; số sẽ bị ghi đè là 2. B=0 vẫn tính là có value. C trống không tính vào overwrite.
3. Khi bạn bấm Assign to all, API mới chốt tập ID được xử lý. Với lựa chọn “tất cả kết quả lọc”, tập lấy ở thời điểm xác nhận; số preview trước đó có thể đã cũ.
4. Sau lượt thường thành công: A/B/C đều có Pack Size=6; Pack Type giữ nguyên. Nếu PI D mới khớp filter trước Confirm thì D có thể nằm trong tập; PI E mới khớp sau Confirm không nằm trong tập đã chốt.

**Nếu Clear cả Pack Size và Pack Type trên bộ dữ liệu ban đầu:**

1. Bạn chọn hai field trong popup Clear.
2. Affected=3 PI vì A, B, C đều mất ít nhất một value. Không hiển thị affected=4 dù có bốn cặp PI–field cần gỡ.
3. Confirm xong, cả ba PI trống hai field. Lượt thường tạo bốn dòng audit thay đổi tương ứng: A hai field, B một field, C một field.

Khi preview đang đếm hoặc bị lỗi, nút xác nhận không dùng được; lỗi có Retry. Clear mà affected=0 cũng không chạy lượt ghi. **Nhìn số preview đúng chưa đủ:** vẫn cần so value từng PI sau Confirm. Xem BK_001–006.

### 5.5 Vì sao 999 PI và 1.000 PI chạy khác nhau?

Sau Confirm, API chọn đường xử lý dựa trên **số PI trong phạm vi đã chọn**, không dựa vào số PI thật sự đổi value.

```mermaid
flowchart TD
  A["Bấm Confirm: kiểm quyền và chốt tập PI"] --> B{"Số PI đã chốt?"}
  B -->|"Dưới 1.000"| C["API đọc, so và ghi value ngay"]
  C --> D["Gửi audit rồi trả kết quả"]
  B -->|"Từ 1.000"| E["Tạo tracker và chia tập ID thành các lô"]
  E --> F["Đưa các lô vào queue"]
  F --> G["Worker lần lượt nhận lô và ghi PI"]
  G --> H["Ghi audit và cộng số đếm tracker"]
  H --> I["Màn hình đọc tracker để hiện Progress"]
```

**Đường ghi ngay:** chọn 999 PI thì API xử lý trong request, không tạo job nền. Nếu 999 PI chỉ có 10 PI đổi, vẫn xử lý theo đường ghi ngay. Khi lỗi Solr giữa lượt, một phần PI có thể đã đổi; không có rollback tất cả theo chốt B1. Phải đọc lại từng ID trước khi chạy bù.

**Đường job nền:** chọn 1.000 PI thì tạo tracker và gửi job, kể cả chỉ 10 PI đổi. Theo spec hiện tại, API chia lô 200 ID; 1.000 PI thành năm message. API gửi sẵn các lô; worker không đợi user ở lại màn hình mới làm việc.

Trong mỗi lô, worker làm các bước:

1. Đọc tracker, thông tin thao tác và field. Field đã mất là lỗi nghiệp vụ; xử lý theo nhánh FAILED tương ứng.
2. Đọc PI hiện tại. PI bị xóa/archive trước lúc đọc được bỏ qua; PI đổi ngành ra ngoài filter sau Confirm vẫn thuộc tập đã chốt.
3. So value hiện tại với value đích. PI đã đúng value thì không cần ghi lại hay tạo audit mới trong lượt thường.
4. Ghi value cho PI cần đổi vào Solr.
5. Ghi audit trực tiếp ở worker, sau bước ghi value.
6. Cộng số đếm vào tracker; màn hình đọc lại tracker định kỳ để cập nhật Progress. Khi hoàn tất theo tracker, có toast và job rời danh sách đang chạy.

**Ví dụ số đếm trong lượt thường:** chọn 1.000 PI, có 2 PI bị xóa/archive trước đọc và 10 PI đã sẵn đúng value. Kết quả có thể là OK=998, SKIP=2, FAIL=0; chỉ 988 PI thực sự đổi nên có audit thay đổi tương ứng cho một field. Không lấy 998 dòng audit làm điều kiện pass.

Khi worker lỗi hạ tầng hoặc chết trước khi xác nhận đã nhận xong message, queue có thể giao lại cả lô. Ghi cùng value lần nữa thường không đổi dữ liệu, nhưng số đếm có thể bị cộng lại và tracker báo DONE sớm. Vì vậy, để nghiệm thu job, cần **đợi xử lý hết các lô và đối soát tập ID ban đầu**, thay vì chỉ chụp toast xanh. Không có tự Failed vì quá 60 phút theo chốt BA hiện tại. Xem BK_007/008 và JB_001–009.

### 5.6 Bạn tạo Report Sync: dữ liệu đi từ PI xuống tuần/tháng như thế nào?

Đây là luồng riêng với job Set/Clear. Set/Clear sửa **PI hiện tại**; Report Sync chép thông tin từ PI sang **record tuần/tháng trong kỳ bạn chọn**.

Ví dụ A trên PI đang Pack Size=6, còn tuần W và tháng M đang Pack Size=4. Bạn muốn cập nhật lại dữ liệu tuần/tháng đó.

1. Bạn mở Report Synchronization → Create Sync Request; nhập PI A, chọn Sync Period có W/M và mode Only Segmentation.
2. Khi tạo request, API đọc danh sách field đang mở và cấu hình lock, dựng danh sách field cần cập nhật cùng phạm vi tuần/tháng. Request được lưu và công việc được đưa vào queue.
3. Worker/consumer nhận việc, đọc value PI tại lúc xử lý. Nếu trước lúc worker đọc bạn đã đổi A từ 6 thành 8 thì value mang xuống là 8.
4. Consumer tìm record PIW/PIM đã có trong kỳ và phạm vi được phép cập nhật. Record bị lock theo kế hoạch lock thì SKIP; record không tồn tại thì không tạo thêm doc.
5. Với record hợp lệ, consumer chép đúng các field của mode. PI trống field thì value cũ của field đó ở record bị gỡ.
6. Luồng gửi kết quả hoàn tất về hệ thống theo cơ chế callback hiện có. Bạn đọc lại request, record W/M và record ngoài kỳ để kiểm.

**Kết quả ví dụ khi PI vẫn là 6 và không bị lock:** W/M đổi Pack Size từ 4 thành 6; Brand, labels, sold/GMV/giá không đổi vì mode chỉ Segmentation. Nếu chọn All Fields thì mapping và labels cũng được cập nhật từ PI. Nếu chọn Only Labels thì Pack Size của W/M giữ 4.

Các thời điểm dễ nhầm:

| Thứ cần quan tâm | Chốt/đọc lúc nào? | Ví dụ kiểm |
|---|---|---|
| Những field nào được sync | Danh sách field lấy khi tạo request | Mở field mới sau tạo request không làm request cũ tự có field đó |
| Value nào được sync | Đọc từ PI khi consumer xử lý | Đổi Pack Size trước worker chạy thì worker lấy value mới |
| Lock plan | Dựng khi tạo request theo baseline hiện có | Tắt lock sau tạo request không tự đổi quyết định của request cũ; test request mới riêng |
| Record nào được ghi | Theo ID/filter, quyền và kỳ đã dựng cho luồng | Ngoài kỳ/phạm vi phải giữ nguyên; không có record thì SKIP |

**Ví dụ lock đơn giản:** bạn chọn một tuần đã chốt và một tuần đang mở, record thuộc industry lock. Tuần chốt giữ Pack Size=4, tuần mở được ghi 6. Mốc tuần/tháng nào đang mở và industry nào dùng để xét khi PI đổi ngành phải lấy baseline 02-F01 ở C2; không tự đặt mốc ngày.

Trạng thái Synced có thể đi trước lúc toàn bộ message giao lại ghi xong trong nhánh lỗi đã biết. Khi test lỗi/retry, phải so record cuối. Xem RS_001–004 và SY_001–009.

### 5.7 Job tính WS/MS chạy khác Report Sync ở đâu?

WS là dữ liệu theo tuần; MS là dữ liệu theo tháng. Job tính WS/MS vừa tính số kỳ vừa dựng record chứa thông tin PI tại thời điểm xử lý.

1. Job lấy dữ liệu số theo ngày của kỳ từ ClickHouse để tính sold, GMV, giá theo logic hiện có.
2. Job đọc thông tin PI hiện tại từ Solr, gồm mapping, label và value dynamic field.
3. Job ghép số kỳ với thông tin PI để dựng doc PIW/PIM.
4. Job ghi **toàn bộ doc** xuống Solr. Field trống trên PI không được biến thành value cũ còn sót trong doc mới.

**Ví dụ:** tuần W đã có Pack Size=4, PI hiện tại là 9. Khi chạy lại job dựng tuần W, doc được dựng lại từ PI nên Pack Size có thể thành 9; các số kỳ vẫn phải theo đúng input tính toán. Đây là quyết định A2 đã chấp nhận, dù FRD cũ ghi giữ 4.

Report Sync chủ yếu cập nhật các field chỉ định trên record đã tồn tại. WS/MS dựng cả doc kỳ, nên khi test cần so cả mapping/label và số kỳ để phát hiện field bị rơi hoặc số bị đổi sai. Không lấy việc triển khai WS/MS làm bằng chứng dữ liệu lịch sử đã được backfill toàn bộ. Xem WS_001/002.

### 5.8 Hai đường khác cũng có thể cập nhật Segmentation

**Approve Analysis Report:** khi report được approve, worker đọc danh sách dynamic field trước khi tạo tracker xử lý, thêm các field này vào danh sách mapping rồi gửi message sync. Consumer chép value xuống record trong phạm vi report. Labels và sheet impact giữ hành vi cũ; theo tech spec luồng approve hiện **không áp cổng lock Restricted Industries**, và giữ như vậy. Không áp quy tắc lock của form Report Sync sang luồng approve. Nếu đọc danh sách field lỗi trước khi bắt đầu, không được tạo tracker mới hoặc gửi message thiếu field. Xem AR_001/002.

**Sync industry chiều 1:** Data Team chỉ định các field cần chép trong cấu hình luồng đang có. Nếu có Segmentation trong danh sách thì writer cuối phải đưa value PI xuống record; không chỉ định thì Segmentation giữ nguyên. Vì có nhiều bước xử lý/mapper, cần kiểm ở nơi ghi cuối cùng thay vì chỉ nhìn cấu hình đầu vào. Route, cú pháp field và evidence triển khai còn cần C5. Xem WS_003.

Hai luồng này giải thích vì sao đôi khi bạn không tự bấm Only Segmentation mà record tuần/tháng vẫn đổi: có thể một writer khác vừa xử lý cùng record. Khi tái hiện bug, ghi lại job/request/report ID và thời gian để biết nguồn ghi nào đã chạy.

### 5.9 Field được tạo và xóa như thế nào?

1. Người có quyền vận hành gọi API nội bộ để tạo definition: tên field và kiểu Number/Text. Quyền edit PI thông thường không tự cấp quyền tạo/xóa definition.
2. Sau khi thành công và nạp lại danh sách, field mới xuất hiện tại các nơi dùng danh sách field. PI cũ chưa có value.
3. User bắt đầu Set/Clear value trên field đó. Lúc này xóa definition phải kiểm dữ liệu và job đang dùng field.
4. Nếu còn ít nhất một PI có value, kể cả value 0, không được xóa. Nếu còn job chưa kết thúc dùng field, cũng bị chặn theo chốt 07/12.
5. Khi đủ điều kiện và xóa thành công, field không còn trong danh sách đang mở; UI dọn cột/chip liên quan khi tải lại. Snapshot và lịch sử cũ được giữ theo rule đã nêu.

Ví dụ: muốn bỏ field QA nhưng còn một PI giữ 0, bạn phải Clear value PI đó trước; chỉ đổi từ 5 thành 0 chưa đáp ứng “field không còn value”. Sau đó kiểm job đã xong mới thử xóa. Xem DF_001–007.

### 5.10 Một bài chạy mẫu để tự nhìn thấy cả luồng

Đây là bài làm quen trên bộ QA riêng, không thay toàn bộ testcase. Chọn một PI A và record tuần/tháng đã tồn tại, có thể cập nhật theo lock baseline; lưu snapshot trước chạy.

| Thứ tự | Bạn thao tác | Điều bạn cần thấy |
|---|---|---|
| 1 | Đặt PI A Pack Size=4; chuẩn bị record W/M=4 | Đọc rõ PI, W và M là ba record khác nhau |
| 2 | Bật cột, sửa A thành 6 rồi Enter | PI A=6, detail/filter nhận 6; audit xuất hiện sau xử lý; W/M vẫn 4 nếu chưa có writer khác |
| 3 | Tạo Only Segmentation cho đúng A và kỳ W/M | Sau xử lý, W/M=6; mapping/labels/số kỳ và record ngoài phạm vi giữ nguyên |
| 4 | Clear Pack Size trên A | PI thành Not set, W/M vẫn 6 khi chưa sync lại |
| 5 | Tạo Only Segmentation lần nữa | Value Pack Size cũ ở W/M bị gỡ; không đổi thành 0 |
| 6 | Set A thành 0 rồi sync lại | PI và record hợp lệ đều là 0; filter Only unset không trả A |
| 7 | Khôi phục dữ liệu QA theo snapshot/runbook | Hoàn trả dữ liệu và cấu hình, giữ evidence trước cleanup |

Sau bài này, chạy riêng bulk với 3 PI rồi bộ 999/1.000 PI để quan sát sự khác nhau giữa request ghi ngay và Progress job nền. Các kịch bản lock, race và lỗi queue dùng bộ riêng, tránh làm kết quả bài làm quen khó đối chiếu.

## 6. Hướng dẫn chạy nhanh

### Chuẩn bị một bộ dữ liệu nhỏ

Tạo bộ QA cô lập, chỉ dùng trên staging được cho phép. Mỗi case thay đổi dữ liệu dùng bộ riêng hoặc reset snapshot trước biến thể kế tiếp.

| PI | Pack Size | Pack Type | Mục đích |
|---|---|---|---|
| A | Trống | Trống | Not set, Set mới |
| B | 0 | Hộp giấy | Phân biệt 0/trống, lọc dấu |
| C | 1.55 | Hop giay | Biên numeric, Text không dấu |
| D | 1.56 | Lon_330-ml | max=1.555 phải loại D |
| E | 1.000.000 | Hộp | Biên trên |
| X ngoài phạm vi | 7 | Đối chứng | Phải giữ nguyên sau mọi bulk/sync của bộ khác |

Với test sync, chuẩn bị PIW và PIM có value cũ khác PI; có kỳ mở/kỳ chốt, industry lock/unlock, một PI không có record. Không dùng dữ liệu tài chính thật của người khác để sửa. Snapshot ID, value, mapping, labels, sold/GMV/giá và audit trước chạy; ghi run ID để tìm log.

### Thứ tự chạy đề nghị

1. **Precheck:** đúng build VN, definition đủ 4 field, view/edit user, record nguồn/đích đọc được; chưa đủ thì dừng đúng nhóm phụ thuộc.
2. **Smoke UI:** bật cột; xem A/B; Set một PI; Enter/Esc/Clear; lọc Number/Text/Not set. Đọc lại sau reload.
3. **Permission và validation:** view-only, thu hồi edit; Number/Text đúng/sai, no-op và history. Chạy nhánh hai user và xóa/archive đã nêu trong gap.
4. **Bulk nhỏ:** Set/Clear 3–5 PI, preview 0/có ảnh hưởng, nhiều field, dữ liệu ngoài tập không đổi. Test lỗi ghi một phần khi Dev có fixture.
5. **Boundary và job:** 999/1.000/1.001, chốt ID, queue wait, SKIP và job độc lập màn hình. Lượt 50.000 dùng môi trường/slot đã chốt.
6. **Downstream:** Only Segmentation → All Fields → Only Labels trên hai bộ tuần/tháng; đối chiếu cả field phải đổi và field phải giữ. Sau đó lock, snapshot request, retry/concurrency.
7. **Writer khác:** approve, WS/MS kỳ mới/tính lại, Sync industry khi có evidence Data Team.
8. **NFR và regression:** chạy protocol benchmark riêng; hồi quy control/label/form cũ. Đọc writer cuối, không chốt pass chỉ vì toast xanh.
9. **Cleanup:** xóa request/job QA theo runbook, trả lock/quyền/config, gỡ value rồi xóa definition QA; giữ evidence trước cleanup. Không xóa field đang có job để dọn nhanh.

Không coi fault injection/xóa PI/chỉnh deleted_at là thao tác thường cho tester tự chạy trên môi trường dùng chung. Dùng cơ chế Dev hỗ trợ và fixture riêng; tài liệu này chưa thực hiện các thao tác đó.

### Mỗi case cần giữ bằng chứng gì?

Ghi ID nguồn/đích + kỳ + mode + field, snapshot trước/sau, ảnh UI hoặc response cần thiết, request/tracker/process ID, các mốc thời gian và log writer nếu case integration. Trong fault case, lập bảng từng ID có value nào sau chạy; số đếm tổng không phát hiện được ghi nhầm ID.

Ví dụ Only Segmentation: PI Pack Size=0 và Pack Type trống; đích Pack Size=9, Pack Type=Cũ, Brand=A, labels=Old. Sau sync hợp lệ: Pack Size=0, Pack Type bị gỡ; Brand=A, labels=Old và số kỳ giữ nguyên. Nếu record bị lock trong kỳ chốt thì toàn bộ record đó giữ snapshot cũ.

Chấm **PASS** khi đúng oracle đã duyệt và đủ evidence; **BUG/FAIL** khi lệch rule còn hiệu lực; **Blocked/Need Confirm trong ghi chú** khi thiếu oracle hoặc môi trường, không biến thành PASSED. Dropdown hiện có thể dùng BUG cho lỗi; SummaryReport đã đếm BUG cùng FAILED. Lượt này chưa đổi trạng thái execution của case nào.

## 7. NFR cần nhớ

| Metric BA S4 | Target còn dùng | Phân biệt |
|---|---|---|
| Save một PI | P95 ≤2 giây | Enter đến ô thoát edit/toast, không chỉ response API |
| List 100 dòng, kho ≥1 triệu PI | P95 ≤3 giây | Có cột/filter 4 field + filter khác |
| Detail ≤200 history | P95 ≤2 giây | Không đánh đồng limit lịch sử với sample size benchmark |
| Preview 50.000 PI | P95 ≤3 giây | Đến khi con số sẵn sàng và có thể xác nhận |
| Bulk 999 PI | P95 ≤5 giây | Đo các cỡ 10/500/999 |
| Job 50.000 PI | P50 ≤5 phút, P95 ≤15 phút | Từ bắt đầu ghi đến lô cuối, tách queue wait; DONE sớm không là finish |
| Freshness | Reload kế tiếp sau commit thấy đúng | Mốc kỹ thuật 10 giây không tự thay yêu cầu BA |

Hai trần 60 phút của FRD đã được BA chấp nhận bỏ; việc này không tự xóa mục tiêu hiệu năng P50/P95. Benchmark cần nhiều mẫu theo protocol; một lượt 50.000 PI chạy nhanh chưa đủ chứng minh percentile.

## 8. Điều kiện sẵn sàng nghiệm thu

- Đã thống nhất baseline/deviation cho 9 AC lệch và BR Analysis Report.
- Đã bổ sung các biến thể còn thiếu; Expected không còn dùng rollback/timeout/snapshot cũ làm oracle trái quyết định.
- Đã chạy đủ các writer, đặc biệt evidence Sync industry từ Data Team; lock có baseline rõ.
- Đã kiểm quyền, scope, dữ liệu ngoài tập và regression; không suy pass từ số đếm/toast.
- Đã có kết quả benchmark và protocol, hoặc giới hạn nghiệm thu được người có thẩm quyền chấp nhận rõ.

Hiện các điều kiện trên chưa được chứng minh bằng thực thi. Tài liệu này cung cấp kết quả review và cách chuẩn bị/chạy test để hoàn thiện việc nghiệm thu.

## 9. Nhìn UI để biết thao tác và kiểm ở đâu

Ảnh dưới đây lấy nguyên bản từ bộ prototype trong tài liệu tham chiếu của task, **không phải ảnh chụp build testing đã nghiệm thu**. Thanh “Prototype Controls” trên cùng chỉ phục vụ demo, không phải chức năng cần tìm trên môi trường thật. Giá trị, ID và người dùng trên ảnh là dữ liệu minh họa.

### 9.1 Bảng sản phẩm và Column picker

![Product Management ở Edit Mode với bốn cột Segmentation](/Users/tranthanhlam/YNM-testing/Ai_Agents/test_cases/assets/YNMPECA-9513/01-list-edit-mode.png)

**Nhìn ở đâu:** bốn cột Pack Size, Base Size, Bundle, Pack Type nằm sau Label, trước AI Standard Category; ô trống hiện Not set. Trên toolbar có Set Segmentation, Clear Segmentation và Progress. Đây là value hiện tại của **PI**, chưa nói record tuần/tháng đã đổi.

![Column picker với nhóm Segmentation và nút Apply, Cancel](/Users/tranthanhlam/YNM-testing/Ai_Agents/test_cases/assets/YNMPECA-9513/02-column-picker.png)

**Làm thử:** bấm Column → mở Segmentation → tick Pack Size/Pack Type → Apply. Kiểm cột hiện đúng thứ tự; mở lại, thay lựa chọn rồi Cancel thì giữ cấu hình đã Apply. Reload để kiểm lưu cấu hình. Danh sách cột lấy từ **definition MySQL**, còn value từng ô lấy từ **PI Solr**; hai nguồn này có thể lỗi độc lập. Case PM_001, FD_001, DF_001.

### 9.2 Filter By → Segmentation

![Panel Filter By với Number min max, Text Contains và checkbox Only items without a value](/Users/tranthanhlam/YNM-testing/Ai_Agents/test_cases/assets/YNMPECA-9513/03-filter-segmentation.png)

**Làm thử:** nhập max=1.555 cho Pack Size → Apply. PI=1.55 được trả về, PI=1.56 bị loại. Tick Only items without a value để kiểm value trống, không được trả PI=0. Pack Type dùng Contains; “hộp” khớp “Hộp giấy”, không khớp “Hop giay”.

**Vì sao cần kiểm:** UI chọn `field_id`; backend dùng definition để tìm đúng `solr_field`, rồi đưa điều kiện vào query PI. Nếu mapping nhầm field, panel nhìn đúng nhưng tập PI trả về sai. Case FL_001–005.

### 9.3 Sửa một ô và lỗi validation

![Inline edit Pack Size báo lỗi dấu phẩy khi nhập 1,5](/Users/tranthanhlam/YNM-testing/Ai_Agents/test_cases/assets/YNMPECA-9513/08-inline-error.png)

**Làm thử:** Edit Mode → bấm Pack Size → nhập `1,5` → Enter. Ô phải giữ trạng thái sửa, có viền và thông báo lỗi; value lưu chưa đổi. Sửa thành `1.5` rồi Enter để kiểm hết lỗi, lưu và đọc lại. **Ô value không nhận dấu phẩy; filter Number có thể nhận dấu phẩy phân cách hàng nghìn theo chốt A3.** Case ED_001–007; luồng xử lý ở 5.3.

### 9.4 Popup Set và Clear

![Popup Set Segmentation: Apply to, field, New value và cảnh báo overwrite](/Users/tranthanhlam/YNM-testing/Ai_Agents/test_cases/assets/YNMPECA-9513/04-bulk-assign.png)

**Đọc ảnh:** Apply to=12 là phạm vi; cảnh báo 6/12 là số PI hiện có value ở Pack Size. New value=24 chỉ ghi vào Pack Size sau khi bấm Assign to all. Với phạm vi dưới 1.000 PI, API ghi ngay; value của Pack Type không được đổi theo. Đếm preview phải so với dữ liệu thật, không dùng số minh họa trên ảnh làm expected. Case BK_001/002/004/007.

![Popup Clear Segmentation chọn Pack Size và Base Size](/Users/tranthanhlam/YNM-testing/Ai_Agents/test_cases/assets/YNMPECA-9513/05-bulk-clear.png)

**Đọc ảnh:** hai field được chọn nhưng số đỏ “6 product items” đếm **PI**, không đếm tổng số value sẽ mất. Clear value gỡ value khỏi các field chọn; không gán 0 và không xóa definition. Nếu tất cả PI đã trống ở các field chọn thì affected=0, nút xác nhận bị khóa. Case BK_003/004; ví dụ đếm ở 5.4.

### 9.5 Chi tiết PI: Current values và Action history

![Segmentation detail: giá trị hiện tại phía trên, lịch sử Set và Cleared phía dưới](/Users/tranthanhlam/YNM-testing/Ai_Agents/test_cases/assets/YNMPECA-9513/06-detail.png)

**Hai khối là hai nguồn dữ liệu:** Current values đọc PI Solr; Action history đọc audit Mongo. “Cleared” hiện value `—`, không phải 0. History mới nhất trước, tối đa 200 dòng. Ghi qua API có thể hiện value trước khi audit worker xử lý xong; cần poll theo cửa sổ đã chốt để phân biệt trễ với thiếu dòng. Case PM_002, HI_001/002.

### 9.6 Tạo Sync Request và xem danh sách

![Create Sync Request với ba mode và tooltip danh sách field của Only Segmentation](/Users/tranthanhlam/YNM-testing/Ai_Agents/test_cases/assets/YNMPECA-9513/10-sync-create.png)

**Làm thử:** nhập Title dễ nhận diện run QA → chọn kỳ tuần/tháng → chọn Only Segmentation → nhập ID → Sync. Tooltip chỉ liệt kê những field mode sẽ cập nhật. Form này không chọn riêng Pack Size: mode Only Segmentation gửi **mọi field Segmentation đang mở** trong danh sách của request. Trần ID là 5.000 cho user thường, 10.000 cho super system admin; ngưỡng 1.000 của bulk PI là luồng khác.

**Kiểm dữ liệu:** đọc PI làm nguồn; đọc PIW/PIM trong đúng kỳ làm đích. Ngoài Segmentation, mapping/labels/số kỳ phải giữ nguyên ở mode này. Có ghi chú Apply Restricted Industries nên phải dựng cả record đủ điều kiện và record bị lock. Case RS_001–003, SY_001/004/007.

![Danh sách Report Synchronization có cột Sync Mode](/Users/tranthanhlam/YNM-testing/Ai_Agents/test_cases/assets/YNMPECA-9513/09-sync-list.png)

**Chú thích khác biệt:** ảnh prototype có một request `Failed`. Theo chốt hiện tại, Report Sync không bổ sung trạng thái Failed; không lấy ảnh này để yêu cầu timeout/retry phải chuyển Failed. Cột mode/tag và cách chọn request vẫn dùng để tham khảo. Trong nhánh giao lại message, Synced cũng chưa đủ chứng minh tất cả record cuối đã đúng. Case RS_004, SY_009.

### 9.7 Progress của job nền

![Popover Progress hiển thị job Segmentation và thanh tiến độ](/Users/tranthanhlam/YNM-testing/Ai_Agents/test_cases/assets/YNMPECA-9513/12-progress-jobs.png)

**Làm thử:** chọn từ 1.000 PI, Set/Clear → mở Progress. Màn hình đọc tracker để hiện số job và tiến độ; job vẫn chạy khi bạn đổi màn hình. Không có Cancel job.

**Chú thích khác biệt:** ảnh đang demo “Paused — retrying”. Chốt BA hiện tại giữ PROCESSING khi chờ/retry, không thêm Paused hoặc trần 60 phút. Tracker có trạng thái FAILED cho lỗi nghiệp vụ thích hợp như field biến mất; điều này khác với trạng thái request Report Sync ở ảnh trước. Case JB_001–007.

## 10. Cấu trúc database và cách đối chiếu với UI

### 10.1 Sơ đồ dữ liệu: không dồn tất cả vào một database

**Phần này là cấu trúc theo technical spec, chưa đọc schema DB testing trực tiếp.** Định nghĩa nghiệp vụ và một số quyết định đã chốt; tên bảng definition, DDL/kiểu cụ thể và index vận hành vẫn cần kiểm `data-model.md`/migration/schema thật trước khi viết query chạy trên môi trường.

```mermaid
flowchart LR
  DEF["MySQL: definition field\nname, code, data_type, solr_field"]
  UI["UI: cột, filter, Set/Clear, tooltip"]
  PI["Solr: product_items\nvalue hiện tại từng PI"]
  SNAP["Solr: product_item_weekly / monthly\nvalue theo kỳ"]
  AUD["Mongo: audit_log_headers + audit_log_values\nlịch sử PI và field"]
  TR["MySQL: monitoring_app_new.trackers\ntrạng thái, số đếm, metadata"]
  MQ["Queue: các lô product_item_ids\ntracker_id, chunk_no"]
  REQ["Mongo: report_synchronizations\nmode, kỳ, thông tin request"]
  DEF -->|"Danh sách field"| UI
  DEF -->|"solr_field xác định key cần đọc/ghi"| PI
  PI -->|"Sync / WS-MS / approve / industry"| SNAP
  PI -->|"Ghi value trước, audit sau"| AUD
  TR -->|"Theo dõi"| MQ
  MQ -->|"Worker xử lý"| PI
  REQ -->|"Yêu cầu sync theo mode và kỳ"| SNAP
```

Mũi tên là **liên kết logic hoặc luồng xử lý**, không phải foreign key giữa các database. Ví dụ MySQL `solr_field` chứa tên key để API dùng đọc Solr; Solr không tự join bảng MySQL. `report_synchronizations` lưu request, consumer/queue mới thực hiện ghi đích.

### 10.2 MySQL: bảng định nghĩa field

Database logic là `eca_reports` của deployment VN; tên kết nối/database vật lý và **tên bảng definition** phải đối chiếu migration. Spec Foundation vẫn đánh dấu tên bảng/cột là đề xuất; không mặc định endpoint `dynamic-field-definitions` chính là tên bảng.

| Cột theo thiết kế | Kiểu theo đề xuất | Hiểu đơn giản / điểm test |
|---|---|---|
| `id` | INT UNSIGNED, tăng tự động | Mã field API sử dụng; danh sách sort theo thứ tự tạo/id |
| `name` | VARCHAR(100), NOT NULL | Tên hiển thị như Pack Size; tên ASCII theo contract tạo definition |
| `code` | VARCHAR(100), UNIQUE, NOT NULL | Mã ổn định `pack_size`; chặn trùng cả dòng đã soft-delete |
| `data_type` | ENUM NUMBER/TEXT | Chọn kiểu và quy tắc value |
| `solr_field` | VARCHAR(150), UNIQUE, NOT NULL | Key thật trên PI và snapshot; không đổi sau khi tạo |
| `created_by`, `created_at`, `updated_at` | Đối chiếu migration | Người tạo và thời gian |
| `deleted_at`, `deleted_by` | Nullable | Xóa mềm; giữ dòng để tra tên field lịch sử |

API dùng thuộc tính `type` trong request/response mô tả, còn cột đề xuất trong DB là `data_type`; kiểm mapping này, không tự sửa payload thành `data_type` chỉ vì đọc bảng trên.

| Name | Code | Data type | Solr field theo spec |
|---|---|---|---|
| Pack Size | pack_size | NUMBER | `dynamic_field_number_pack_size` |
| Base Size | base_size | NUMBER | `dynamic_field_number_base_size` |
| Bundle | bundle | NUMBER | `dynamic_field_number_bundle` |
| Pack Type | pack_type | TEXT | `dynamic_field_text_pack_type` |

**Ví dụ dễ hiểu:** tạo Pack Size chỉ thêm một dòng definition. Gán Pack Size=6 cho 1.000 PI không tạo 1.000 dòng value trong bảng này; 1.000 value được giữ trên các doc PI ở Solr.

### 10.3 Solr: value hiện tại và value theo kỳ

| Collection VN theo spec | Một doc đại diện cho | Key cần quan tâm |
|---|---|---|
| `product_items` | Một PI hiện tại | `id`, các `dynamic_field_number_*` / `dynamic_field_text_*`, mapping/labels hiện có |
| `product_item_weekly` | Một PI trong một tuần | ID record kỳ, cùng key dynamic field, số/mapping/labels của kỳ |
| `product_item_monthly` | Một PI trong một tháng | ID record kỳ, cùng key dynamic field, số/mapping/labels của kỳ |

Trên môi trường thật phải lấy collection/shard từ config, không viết cứng tên trên khi chạy truy vấn. Theo thiết kế WS/MS, ID kỳ có dạng `W{tuần}{năm}_{PI}` / `M{tháng}{năm}_{PI}`; định dạng số/padding và routing cần đối chiếu record thật.

Hai pattern schema được đề xuất:

| Pattern | Kiểu | Ý nghĩa test |
|---|---|---|
| `dynamic_field_number_*` | double, một value (`multiValued=false`) | 0 là value; số dài có giới hạn 15 chữ số có nghĩa |
| `dynamic_field_text_*` | `string_lc_exact`, một value | Giữ text gốc khi hiển thị; tìm kiếm không phân biệt hoa/thường nhưng phân biệt dấu |

Schema nhận pattern giúp mở thêm field mà không khai từng key Solr riêng. Kiểu `string_lc_exact`, các option index/stored/docValues và configset áp dụng phải kiểm schema triển khai; không coi XML đề xuất là bằng chứng đã deploy.

**Dữ liệu minh họa, chỉ trích các field liên quan:**

```json
{
  "id": "QA_PI_A",
  "dynamic_field_number_pack_size": 6,
  "dynamic_field_text_pack_type": "Hộp"
}
```

Trước sync, record tuần/tháng của QA_PI_A có thể đang giữ Pack Size=4. Sau Only Segmentation hợp lệ, key cùng tên trên record đích thành 6. Value không nằm trong một cột JSON chung tên `segmentation` theo thiết kế này.

**Clear thực hiện thế nào?** Update gửi `{ "dynamic_field_number_pack_size": { "set": null } }`; kết quả field được gỡ khỏi doc. Khi đọc API, nó có thể được chuẩn hóa thành `null` để UI hiện Not set. Gửi `{ "set": 0 }` giữ field với value số 0, không phải Clear.

Với update PI, spec yêu cầu `_version_: 1` để chỉ ghi doc đang tồn tại; PI đã xóa không được tạo lại thành doc rác. Trạng thái search index có thể trễ hơn realtime get khi tái hiện race xóa; ghi evidence đúng phương thức đọc đã dùng.

### 10.4 Mongo: audit log của PI

History tái sử dụng `audit_log_headers` và `audit_log_values`. Không tạo bảng lịch sử MySQL riêng cho feature này. Mỗi thay đổi **một PI × một field** trong lượt thường tạo một header và một value; Clear hai field trên một PI có thể có hai cặp bản ghi.

| Collection / thuộc tính liên quan | Ý nghĩa |
|---|---|
| Header: `_id` | ID header để nối với audit values |
| Header: `record_pk` | ID PI được sửa |
| Header: `table` | Giá trị `product_item` cho luồng này |
| Header: `user`, `created_at` | Người thao tác và thời gian; job nền lấy người đã Confirm |
| Header: `action` | `set_field` hoặc `clear_field`; UI hiển thị Set/Cleared |
| Value: `audit_log_id` | Tham chiếu header tương ứng |
| Value: `field_name` | Tên key Solr; definition giúp đổi ra tên hiển thị |
| Value: `previous_value`, `new_value` | Value trước/sau; phải hỗ trợ null và 0 đúng cách |

Ví dụ: A có Pack Size=0 rồi Clear → `previous_value=0`, `new_value=null`, action=`clear_field`. Nếu code coi null bằng 0 thì có thể mất audit; đây là tình huống cần test rõ.

Detail tìm header theo PI + `table=product_item` + hai action trên, lấy 200 mới nhất; sau đó lấy values qua `audit_log_id`. Tên field đã xóa vẫn tra được nhờ definition còn dòng soft-delete.

Index được đề xuất: headers `{record_pk:1, table:1, created_at:-1}` và values `{audit_log_id:1}`. Sự tồn tại/index build ở DB thật còn cần Dev xác nhận. Value Solr và audit Mongo không chung transaction: có thể ghi value xong rồi lỗi ghi audit, như giới hạn đã chấp nhận.

### 10.5 MySQL tracker và message queue: hai nơi giữ hai loại thông tin

Bảng có sẵn: `monitoring_app_new.trackers`. Job nền Segmentation dùng lại bảng này, không cần thêm bảng chứa từng PI theo thiết kế đã chốt.

| Thuộc tính tracker | Ví dụ minh họa | Dùng để kiểm |
|---|---|---|
| `id` | 90001 | Tra job và nối message qua tracker_id |
| `tracker_type` | Loại Set/Clear theo hằng số build | Không lẫn với job label/report khác |
| `created_by` | ID người Confirm | Actor audit phải là người này |
| `status` | PROCESSING / DONE / FAILED | Chờ queue cũng PROCESSING; không Paused |
| `loaded_count` | 1000 | Tổng PI đã chốt |
| `processed_count` | 998 | PI xử lý OK gồm no-op; không phải số value thật sự đổi |
| `failed_count` | Theo logic worker đang dùng | Không suy toàn bộ công thức toast chỉ từ cột này |
| `metadata` | action, field_id hoặc field_ids, value, chunk_total, skipped_count, chunk_done | Thao tác và số đếm; kiểm đúng contract triển khai |

Một số phần Foundation mô tả metadata rút gọn; spec worker/API chi tiết có thêm `chunk_done`. Cần so entity/build thực tế trước khi dựa vào key này để truy vấn. Theo spec FE, FAIL hiển thị tính từ TOTAL−OK−SKIP và có xử lý không âm ở nhánh đếm lại; đối chiếu cùng tracker/log.

**Tập ID PI không nằm trong `trackers.metadata`**. API chia ID vào message queue, ví dụ rút gọn:

```json
{
  "tracker_id": 90001,
  "chunk_no": 1,
  "product_item_ids": ["QA_PI_A", "QA_PI_B"]
}
```

Ví dụ chỉ có hai ID để dễ đọc; cỡ lô theo spec hiện là 200, còn cần benchmark xác nhận. Tracker đã tạo trước khi publish để worker đọc được. Nếu tìm trong MySQL mà không có danh sách 1.000 ID thì chưa phải bug; phải đối chiếu message/evidence tập chốt ở queue.

### 10.6 Mongo request sync, MySQL lock và Redis

| Nơi lưu | Vai trò | Đối chiếu khi test |
|---|---|---|
| Mongo `report_synchronizations` | Document request, gồm thông tin form/mode/kỳ, người tạo, trạng thái theo model hiện có | Mode trong `form_data.sync_mode` và phạm vi phải khớp form; kiểm path/kiểu đầy đủ qua model thật |
| MySQL `industry.lock_sync` | Cấu hình industry bị lock | Dựng lock plan lúc tạo request; record thuộc kỳ chốt/kỳ mở xử lý theo 02-F01 |
| Redis tracking của Report Sync | Theo dõi hoàn tất khi luồng lock có phần phạm vi cần tracking | Không phải nơi lưu value Segmentation; key/TTL theo cấu hình thực tế |
| ClickHouse history theo ngày | Đầu vào số kỳ của job WS/MS | Sold/GMV/giá không được đổi sai khi thêm field; đây không phải nơi lưu value PI mới gõ |

Phần này không cung cấp DDL đầy đủ của các store dùng chung: technical spec feature chỉ nêu những thuộc tính liên quan. Đặc biệt không suy trạng thái tracker job PI chính là trạng thái request Mongo; chúng là hai luồng khác nhau.

### 10.7 Từ triệu chứng trên UI, chọn đúng nơi kiểm

| Bạn gặp tình huống | Kiểm lần lượt | Câu hỏi cần trả lời |
|---|---|---|
| Không thấy Pack Size trong dropdown | Definition đang mở → response API danh sách → UI | Field chưa có, bị soft-delete, thiếu quyền hay chỉ UI không tải được? |
| Toast lưu thành công nhưng ô vẫn cũ | Đúng doc PI/key Solr → response/reload → commit/search visibility | Value đã ghi nhưng đọc trễ, hay đang xem nhầm PI/field? |
| Value đúng nhưng history chưa hiện | Audit event/log → header theo record_pk/action → value theo audit_log_id → API detail | Trễ queue, thiếu header/value hay UI mapping field sai? |
| Job Progress đứng ở 0% | Tracker → queue/lô đang chờ → worker log | Chờ slot hay worker gặp lỗi? PROCESSING không tự chứng minh đang ghi |
| DONE nhưng còn PI cũ | Tập ID đã chốt → message/lô chưa xong → Solr từng ID → số đếm tracker | Có giao lại làm đếm hai lần hoặc lô đến sau DONE không? |
| PI đúng nhưng report tuần/tháng cũ | Request/mode/kỳ → field list → lock plan → consumer → doc PIW/PIM | Đã sync đúng kỳ chưa, record có tồn tại không, bị SKIP hay writer chưa ghi? |
| Only Segmentation làm Brand đổi | Message fields → hai writer/request cùng thời điểm → record trước/sau | Mode gửi dư field hay một All Fields/WS-MS/approve khác vừa ghi? |
| Không xóa được definition | Tracker đang dùng field → PI có key/value → lỗi Solr khi đếm | Còn job hay còn value 0? Không dùng row definition để đếm PI có value |

**Giới hạn của tài liệu:** chưa chạy query hay sửa DB ở lượt bổ sung này. Khi triển khai test, dùng đúng schema/config đã được Dev chỉ định và lưu snapshot nguồn/đích; bảng trên giúp chọn nơi đọc bằng chứng, không phải script thao tác dữ liệu thật.

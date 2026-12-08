# TEST PLAN — YNMPECA-9513 · Dynamic Field (Segmentation)

| Thuộc tính | Nội dung |
|---|---|
| Sản phẩm / phạm vi release | EcomHeat · 07-F01, Phase 0 · đợt đầu Việt Nam (VN) |
| Task tham chiếu | [YNMPECA-9513 — Technical Spec](https://jira.younetco.com/browse/YNMPECA-9513) · story [YNMPECA-9510](https://jira.younetco.com/browse/YNMPECA-9510) |
| Ngày lập | 07/12/2026 · GMT+7 |
| Trạng thái | Draft để BA / Dev / QA review; chưa phải kết quả execution hoặc sign-off release |
| BA / PM theo nguồn | NhungNTC |
| Dev phụ trách technical spec theo Jira | Tanh Tran Tue (`tanhtt`) |
| Baseline BA | PRD-07 1.11 · FRD 07-F01 1.7, Ready for Review, ngày 01/12/2026; bản gộp commit `a1f5060c` |
| Baseline Dev | Nhánh `feature/dynamic-field-dev`, commit `f8e94d9c`; bản gộp ngày 07/12/2026; các spec còn Draft |

**Cách dùng:** task 9513 yêu cầu hoàn thành technical spec cho 4 TDU và được Leader duyệt Ready for Dev. Kế hoạch này chuẩn bị kiểm thử tính năng thuộc story 9510 và các phần triển khai liên quan; không coi việc viết xong spec là đã có build để test. Chưa chạy API, seed dữ liệu, job hoặc cập nhật Jira trong lượt lập kế hoạch này.

**Thuật ngữ:** PI = Product Item hiện tại; PIW / PIM = record doanh số tuần / tháng, có bản chép thuộc tính PI tại lúc ghi; dynamic field là tên kỹ thuật, **Segmentation** là tên hiển thị trên UI. TDU là một gói công việc kỹ thuật có thể bàn giao. “Oracle” là căn cứ xác định expected và đối chiếu kết quả thật.

### Inventory và cách sử dụng nguồn

Các mã nguồn dưới đây dùng xuyên suốt tài liệu. Mục/tiểu mục là locator trong bản gộp, không phải bằng chứng code đã deploy.

| Mã | Loại nguồn / đường dẫn | Vai trò và giới hạn |
|---|---|---|
| J1 | [Jira 9513](https://jira.younetco.com/browse/YNMPECA-9513), cập nhật 04/12/2026; không có comment hoặc attachment | Yêu cầu viết architecture, 4 TDU, gaps, review, task breakdown; Done khi Leader duyệt Ready for Dev. Không có AC triển khai riêng. |
| J2 | [Story 9510](https://jira.younetco.com/browse/YNMPECA-9510), cập nhật 03/12/2026 | Title nhắc VN & TL; description trống. Comment chỉ có estimate, không có quyết định nghiệp vụ mới. Subtask: Foundation 9515, Backend 9516, Report Sync 9517, Snapshot 9518, Worker 9528, UI 9529. |
| B1 | [PRD-07](/Users/tranthanhlam/YNM-testing/docs/reference/ECI/dynamic-field/dynamic-field-ba-docs.md#prd-07), Phần 1 | Mục tiêu, governance, 4 field go-live, ranh giới Phase 0 / Phase 1. |
| B2 | [FRD 07-F01](/Users/tranthanhlam/YNM-testing/docs/reference/ECI/dynamic-field/dynamic-field-ba-docs.md#frd-07-f01), Phần 2: S2–S8 | Rule / AC / UX / NFR / regression. Dùng cùng quyết định D5 cho các điểm chưa đồng bộ câu chữ. |
| B3 | [Brainstorm và các review BA](/Users/tranthanhlam/YNM-testing/docs/reference/ECI/dynamic-field/dynamic-field-ba-docs.md#brainstorm), Phần 3–6 | Bối cảnh và lịch sử quyết định; nội dung cũ đã được PRD/FRD thay thế không dùng làm expected mới. |
| D1 | [Architecture](/Users/tranthanhlam/YNM-testing/docs/reference/ECI/dynamic-field/dynamic-field-dev-docs.md#dev-architecture) và [README](/Users/tranthanhlam/YNM-testing/docs/reference/ECI/dynamic-field/dynamic-field-dev-docs.md#dev-readme) | Luồng tổng, quốc gia, phụ thuộc, ma trận Ready for Dev. README đang để **No cho cả 4 TDU**; review “sẵn sàng implement có điều kiện” không thay được Leader approval. |
| D2 | [Foundation](/Users/tranthanhlam/YNM-testing/docs/reference/ECI/dynamic-field/dynamic-field-dev-docs.md#dev-packages-dynamic-field-foundation-overview), Phần 3–5 | MySQL định nghĩa field, seed, permission nội bộ, Solr pattern, Number precision, commit và thứ tự deploy. |
| D3 | [Product Management](/Users/tranthanhlam/YNM-testing/docs/reference/ECI/dynamic-field/dynamic-field-dev-docs.md#dev-packages-dynamic-field-product-management-overview), Phần 6–9 | API, UI, chốt tập PI, tracker/chunk, worker, audit log và failure contract. |
| D4 | [Report Sync](/Users/tranthanhlam/YNM-testing/docs/reference/ECI/dynamic-field/dynamic-field-dev-docs.md#dev-packages-dynamic-field-report-sync-overview), Phần 10–14 | 3 mode, lock plan, consumer, callback và Analysis Report approve. |
| D5 | [Gaps / quyết định BA–Dev](/Users/tranthanhlam/YNM-testing/docs/reference/ECI/dynamic-field/dynamic-field-dev-docs.md#dev-code-vs-business-gaps), Phần 18; [Tech review](/Users/tranthanhlam/YNM-testing/docs/reference/ECI/dynamic-field/dynamic-field-dev-docs.md#dev-tech-review), Phần 19 | Quyết định BA 30/11 và các chốt 07/12. Phân biệt rõ hành vi được chấp nhận với phần BA còn phải sửa câu chữ. Coverage trong review là **coverage tài liệu**, không phải kết quả test. |
| D6 | [WS/MS Snapshot](/Users/tranthanhlam/YNM-testing/docs/reference/ECI/dynamic-field/dynamic-field-dev-docs.md#dev-packages-dynamic-field-wsms-snapshot-overview), Phần 15–16 | Chụp value xuống Solr PIW/PIM, tính lại tuần, dependency Sync industry E1 / E1b / E2. |
| A1 | [13 ảnh prototype](/Users/tranthanhlam/YNM-testing/docs/reference/ECI/dynamic-field/_assets) | Căn cứ bố cục cùng B2 S5. Ảnh vẫn có Progress treo, Progress ở view-only, và `Failed` trên danh sách sync; hành vi hiện hành phải theo D5, không suy expected từ các trạng thái minh họa đó. |
| A2 | [Task breakdown XLSX](/Users/tranthanhlam/YNM-testing/docs/reference/ECI/dynamic-field/_attachments/_task-breakdown.xlsx), `Checklist!C12`, `C17:C18`, `C26`; [bản Markdown](/Users/tranthanhlam/YNM-testing/docs/reference/ECI/dynamic-field/dynamic-field-dev-docs.md#dev-task-breakdown) | Dùng để đối chiếu đầu việc. XLSX còn `QUEUED` và gán role vận hành; không dùng các ô cũ này thay chốt 07/12: tracker `PROCESSING`, gán role là việc sau. Estimate Dev không phải estimate QA/NFR. |
| A3 | [Tech presentation HTML](/Users/tranthanhlam/YNM-testing/docs/reference/ECI/dynamic-field/_attachments/_tech-presentation.html) | Bản trình bày có nội dung cũ: coverage 130, 10 AC chờ sửa, body tạo field `data_type`, chờ xóa 2 giây. Dùng D3/D5 ngày 07/12 cho contract hiện hành: body `type`, chờ xóa 5 giây, danh sách 9 AC ở mục 3.1. |

Không khảo sát source code/runtime trực tiếp trong lượt này. Các nhận xét về code hiện có là **quan sát được ghi trong technical spec**, chưa xác nhận với image testing. Template áp dụng: [baseline 2508](/Users/tranthanhlam/YNM-testing/qa/templates/codex/testplan_template_codex_2508.md) tại `qa/templates/codex` (không có thư mục `Ai_Agents/templates/codex`); tham khảo convention của test plan 9508, không lấy facts của feature đó.

## 1. MỤC TIÊU & TỔNG QUAN (Introduction & Objective)

ECI hiện dùng nhóm label để gắn thuộc tính đơn trị như Pack Size, dẫn tới một PI có thể mang nhiều label cùng nhóm và gây lỗi khi chuyển label thành cột report. Dynamic Field cho phép mỗi PI giữ **tối đa một value trên mỗi field**, có kiểu Number hoặc Text. ECI bật cột, lọc, sửa từng PI hoặc gắn/gỡ hàng loạt; value được đưa xuống record tuần/tháng qua sync và job WS/MS. Nguồn: B1 S1–S6, B2 S1.

Mục tiêu QA là xác minh field mở mới dùng được mà không release riêng; value và bộ lọc đúng rule; ghi đúng tập PI đã xác nhận; phân quyền đúng; trace được thao tác trong điều kiện bình thường; các đường PI → PIW/PIM chép đúng value/trống và áp lock đúng theo từng luồng. Đồng thời kiểm các hạn chế đã chấp nhận để kết luận dựa trên dữ liệu thật, không chỉ toast hoặc tracker.

Luồng cần quan sát theo D1–D6:

```text
MySQL định nghĩa field → API danh sách field → UI Product Management / Report Sync
UI sửa 1 PI hoặc bulk < 1.000 → SL-API → Solr PI
                                            → audit event → worker → Mongo lịch sử
UI bulk ≥ 1.000 → SL-API chốt ID → tracker + queue chunk → bulk worker
                                                       → Solr PI + Mongo + tracker
Report Sync / Analysis Report approve → queue sync → ynm-eca consumer → Solr PIW/PIM
ClickHouse số kỳ + Solr PI → job tính WS/MS → Solr PIW/PIM
Sync industry chiều 1 → mapper / loader / service ghi đích → Solr PIW/PIM
```

PI là dữ liệu hiện tại; thay value trên PI **không tự đổi ngay mọi kỳ cũ**. QA phải tách thời điểm chốt tập ID, danh sách field lúc gửi sync, thời điểm đọc value khi chạy và thời điểm lock snapshot. Đây là những mốc khác nhau, không được dùng thay nhau.

## 2. PHẠM VI KIỂM THỬ (Scope of Testing)

### 2.1 In-Scope và ranh giới bàn giao

| Gói / luồng | Phạm vi kiểm thử | Điểm kết thúc có thể chứng minh |
|---|---|---|
| Foundation | Seed VN: Pack Size, Base Size, Bundle = Number; Pack Type = Text; thứ tự tạo; MySQL definition và unique code; Solr Number/Text single-value; quyền API nội bộ; migration chạy lại | Schema/seed/permission đúng, PI cũ chưa có value vẫn đọc được, field mới dùng được qua API/UI. D2. |
| Product Management | Cột/Column picker; 6 nhóm Filter By, search control, 8 special flags; lọc Number/Text/missing; sửa/gỡ một ô; Set/Clear; preview; detail/history; view/edit permission | UI + request/response + Solr + Mongo/tracker khớp oracle từng đường. B2 BR-01–BR-21, D3. |
| Bulk / worker | Tick ID và toàn bộ theo filter; chốt ID lúc xác nhận; ngưỡng 999/1.000, trần 50.000; chunk, retry/requeue, PI xóa/archive, queue lỗi, orphan chunk, field bị xóa, concurrency | Đối soát **từng ID** trong tập chốt và ngoài tập; job kết thúc khi hoàn tất chunk trong lượt thường; recovery giữ dữ liệu đã ghi theo D5. |
| Vòng đời field | POST/DELETE nội bộ; validation tên/type/code; quyền riêng; chặn xóa khi còn value hoặc job; race khi xóa; giữ snapshot/history | Kết quả API, definition và 5 điểm UI sau nạp lại; field đã xóa không tái sử dụng code. D2/D3 §4.8. |
| Report Synchronization | Mode mới; All Fields thêm dynamic field; Only Labels; cột/lọc mode; tooltip; cổng lock; request cũ; record chưa tồn tại; cạnh tranh hai mode | Message `fields`/`lookupFilters` và record tuần **lẫn** tháng, log lock và callback; không chỉ `Synced`. B2 BR-22–BR-27, D4. |
| Analysis Report approve | Đưa mọi dynamic field đang mở vào message trên các nhánh include/exclude ID và filter; null; lỗi đọc definition trước tạo tracker | Record đích đúng; labels và sheet impact theo hành vi cũ; không tạo tracker/message thiếu field khi lookup lỗi. Chốt C4, D4 Phần 14. |
| WS/MS | Kỳ mới có value/trống; tuần tính lại chụp lại PI theo chốt A2; field mở thêm tự đi theo; regression số và mapping | Solr PIW/PIM và input số kỳ cùng baseline. B2 US-09, D6. |
| Sync industry | Chiều 1 có/không chỉ định dynamic field, null, record bị lock; case chỉ lệch dynamic field | Verify đầu cuối sau khi Data Team hoàn tất E1/E1b/E2; đây là dependency nghiệm thu BR-29, **không** loại khỏi scope vì nằm ngoài Ready for Dev. D6. |
| NFR / recovery có căn cứ | Mốc FRD S4 còn hiệu lực, tải đồng thời, freshness, audit latency, ảnh hưởng query khi ghi/xóa field | Số đo staging và giới hạn môi trường được ghi rõ; các đề xuất chưa chốt không tự thành release threshold. |

**Quốc gia:** D1/D5 chốt 07/12 đợt 1 chỉ VN dù title story ghi VN & TL. Schema chung có thay đổi trên cả 4 configset VN/TH: kiểm schema tương thích và không seed nhầm field VN sang TH trong bước deploy. Chưa nghiệm thu chức năng đầy đủ của tool TH; điều kiện mở TH ở mục 3.8 (Q9).

### 2.2 Out-of-Scope có lý do

- **07-F02 / Phase 1:** migration label, đối chiếu một tuần, xóa label, extraction Nestle/Danone, BigQuery/Looker Enfa. PRD tách thành FRD khác, chưa có FRD 07-F02; chỉ giữ contract value/audit và ranh giới bàn giao, không đánh giá metric migration bằng test Phase 0.
- UI self-service tạo/sửa/xóa definition, min–max riêng từng field, sort PI theo dynamic field, snapshot tuần/tháng trong popup detail: B1/B2 loại khỏi Phase 0. API nội bộ tạo/xóa vẫn in-scope.
- Thay thuật toán tính sold/GMV/giá, Sync industry chiều 2, tự động backfill mọi kỳ cũ, thêm dynamic field vào ClickHouse qua `pim-clickhouse-sync`: D6 không triển khai các phần này. Vẫn kiểm regression số và xác nhận boundary ClickHouse (Q8).
- Làm mới cơ chế chống trùng audit/chunk count, thêm trạng thái paused hoặc timeout 60 phút, thêm server validation value/sync_mode: D5 ghi nhận giữ hành vi hiện có. Kiểm tác động và phục hồi, không đặt expected là hệ thống phải có các cải tiến này.
- App native iOS/Android, compatibility diện rộng, penetration test: nguồn chỉ nêu web UI, phân quyền và validation liên quan; không có yêu cầu riêng cho các loại test này.
- Gán quyền vận hành vào role của team gọi API production: chốt 07/12 là việc sau. Kiểm migration catalog và kiểm quyền POST/DELETE bằng tài khoản staging có quyền tạm thời vẫn thuộc kế hoạch.

## 3. CHIẾN LƯỢC KIỂM THỬ (Test Strategy & Approach)

### 3.1 Test oracle: rule gốc và quyết định thay thế

Rule nghiệp vụ lấy B1/B2. Các ngoại lệ sau có quyết định BA hoặc chốt được ghi rõ tại D5; không phải QA tự chọn hành vi implementation. Kết quả test cần có hai nhận xét riêng: **đạt quyết định đã chốt** và **AC gốc còn lệch câu chữ**. Không tự đánh PASS cho AC gốc đang mâu thuẫn.

| Điểm | B2 / nguồn cũ | Oracle theo quyết định mới và tác động khi kiểm |
|---|---|---|
| Number precision | Nhận số lẻ không giới hạn; dạng tối giản | D2 §6.5/D5 chốt 07/12: lưu `double`, 15 chữ số có nghĩa, phần vượt làm tròn khi lưu; không báo lỗi. `0.1234567890123456789` → `0.123456789012346`; `0.0000001` không hiện dạng mũ. Không áp expected “giữ nguyên mọi chữ số”. |
| Number filter | Number input, không dấu phân cách | A3/B4: ô text `rangeNumber`, nhận thập phân không làm tròn; ô filter có dấu phẩy phần nguyên như bộ lọc cũ. **Ô ghi value** vẫn từ chối dấu phẩy. |
| Bulk < 1.000 lỗi | EC-03 all-or-nothing, toast 0 | B1: một update request Solr, có thể ghi một phần, không rollback. Đọc realtime từng ID để biết phần đã ghi; toast 0 không chứng minh 0 PI đổi. |
| Retry / timeout job | Paused, 1→5→15 phút, trần treo/lượt 60 phút | B2/B3: retry theo `failedIdleTimeout`, không giới hạn, không paused, không trần thời gian. Không chờ 60 phút rồi yêu cầu Failed; kiểm retry và phục hồi qua log/queue. |
| Redelivery / DONE | Không xử lý lại chunk, toast sau ghi đủ | B2: chunk có thể đếm hai lần và DONE sớm. Chunk đến sau DONE vẫn phải ghi khi field còn; FAIL trên FE = max(0, TOTAL−OK−SKIP). Đối soát ID cuối cùng thay vì tin thời điểm DONE/toast. |
| Trạng thái chờ | XLSX còn QUEUED | D3/D5 chốt 07/12: tạo tracker PROCESSING ngay; chờ có tiến độ 0%; không dùng QUEUED/PAUSED. |
| Validation server | FRD mô tả rule chung | B5: value chỉ kiểm ở FE; API kiểm shape/quyền, không enforce luật value. API value sai được lưu là giới hạn đã chấp nhận; **API thiếu quyền ghi được** vẫn là defect. |
| Audit | Một dòng ngay cho mỗi value đổi | D5: Mongo audit bất đồng bộ cho đường API; có thể thiếu khi lỗi giữa Solr–audit, trùng khi redelivery/Mongo retry. Lượt thường vẫn phải đúng null/0/action/user/field; không yêu cầu cơ chế chống trùng mới. |
| Detail | Không nêu trần hiển thị | Chốt 07/12: tối đa 200 dòng mới nhất, gồm tên field đã xóa trong history; Current values chỉ field đang mở. |
| Xóa field | Chỉ cần 0 PI có value | Chốt 07/12: còn job chưa kết thúc cũng chặn `409 DYNAMIC_FIELD_JOB_RUNNING`; không dựng EC-10 bằng DELETE khi job đang chạy. Dựng race bằng `deleted_at` trên staging có kiểm soát. |
| Archive race | PI archive luôn SKIP | Chốt 07/12: archive trước đọc → SKIP; archive giữa đọc–ghi có thể nhận value/audit, đã chấp nhận. PI bị **xóa** giữa đọc–ghi vẫn phải chống doc rác. |
| View-only | Ảnh vẫn có Progress | Chốt 07/12 giữ **ẩn Progress** khi thiếu quyền edit; Edit Mode disable + alert vẫn giữ. |
| Lọc All Fields | Chỉ đúng mode đó | B6: filter All Fields còn trả cả mode mới và request cũ thiếu mode; filter Only Segmentation phải chỉ trả mode mới. Không mở bug cho ngoại lệ All Fields đã chốt. |
| Sync ID limit | Tài liệu cũ 1.000 ID | A1/B2 bản 1.4: FE thường tối đa 5.000; super system admin 10.000 theo luật cũ. API không có kiểm số lượng. Không nhầm với 1.000 PI là ngưỡng bulk nền. |
| Recalculate tuần | BR-28/US-09-AC-05 giữ snapshot | A2: chạy lại job dựng nguyên doc, **chụp lại** value/mapping/label từ PI hiện tại. Đây là khác biệt đã chấp nhận, BA còn sửa FRD. |
| Analysis Report | Chưa có BR đầy đủ | C4: approve phải chép dynamic field như mapping; giữ hành vi cũ không labels, không cổng lock, không thêm cột sheet impact. Không áp lock của mode mới sang luồng này. |
| Sync failure / mode sai | Ảnh có Failed; FRD ngụ ý hoàn tất | C1–C3: sync không có Failed, retry có thể vô hạn; mode thiếu/lạ fallback all fields nhưng không áp lock. Giữ thành giới hạn đã chấp nhận, FE phải gửi đúng 3 mode hợp lệ. |

D5 liệt kê **9 AC chưa pass được theo câu chữ FRD 1.7**: US-04-AC-08; US-05-AC-05; US-06-AC-08; US-07-AC-03, AC-06, AC-07, AC-08, AC-14; US-09-AC-05. QA vẫn execute theo quyết định, ghi deviation; BA cập nhật/duyệt baseline trước sign-off nghiệp vụ (Q1). US-06-AC-07 đã ra khỏi danh sách sau khi FRD sửa trần 5.000; không dùng danh sách 10 AC trong HTML cũ.

### 3.2 Thứ tự thực thi và cách thu evidence

1. **Review/readiness:** chốt baseline B2+D5, kiểm approval 4 TDU, xác định build/URL/store/config thật. Hoàn tất Q2/Q3 cho các nhóm phụ thuộc; không tự suy table name hoặc queue từ ví dụ.
2. **Foundation và quyền:** schema → DDL/seed → permission catalog → API/worker/FE; smoke một PI từ UI tới Solr/Mongo rồi mới chạy bulk. Xác nhận package `libs/core` sửa null/0 đã publish và image worker thực sự dùng bản mới (D3 Worker §5).
3. **Functional/UI:** value/filter/column/detail, preview, các ngưỡng, chốt tập, permission, đời field. Đọc trực tiếp request và store để tách lỗi UI khỏi API/persistence.
4. **Integration:** 3 sync mode, lock/rolling boundary, null/missing record, Analysis Report, WS/MS, Sync industry; hoàn tất cả tuần và tháng.
5. **Failure/concurrency:** fault ở điểm đọc–ghi, publish–tracker, Solr–audit, audit–tracker/ack. Dựng riêng từng khe thời gian; restore trước nhóm tiếp theo. Dùng môi trường staging cô lập, không chặn service/queue dùng chung của người khác.
6. **Regression và NFR:** chạy trên data/reset phù hợp, so với baseline cùng input/config. Retest các lỗi và phạm vi chịu tác động sau fix.
7. **Đối soát/cleanup:** lưu snapshot/evidence trước cleanup. Phục hồi đúng các PI/record/lock/config của lượt QA; field tạo thử đã soft-delete vẫn giữ code theo contract, ghi vào manifest để không tái dùng tên ở lượt sau.

Mỗi lượt lưu: case/group ID, build/config, account/role, field ID/code, danh sách PI đã chốt, period, giá trị trước–sau, request/response, `tracker_id` hoặc `processId`/`hash`, chunk, log timestamps, query Solr/Mongo, ảnh UI cần thiết và trạng thái cleanup. Che JWT/credential. Không lấy riêng HTTP thành công, queue rỗng, toast xanh hay `Synced` làm bằng chứng end to end.

### 3.3 Ma trận nhóm kiểm thử và traceability

Đây là nhóm kiểm thử để thiết kế testcase sau review; không thay cho test cases chi tiết. Tất cả AC của từng US được dẫn theo dải; ngoại lệ cụ thể áp bảng 3.1.

| Nhóm | Rule / AC / EC | Hướng kiểm và oracle chính |
|---|---|---|
| G01 · Deploy, seed, schema | BR-04/18/21; US-08; D2 | 4 seed VN đúng name/type/code/solr_field và thứ tự; seed chạy lại không trùng. Number/Text `multiValued=false`; type Text lowercase index nhưng stored giữ bản gốc/dấu. Cả PI và PIW/PIM nhận pattern; không cần re-index. Kiểm không seed VN vào TH. |
| G02 · Quyền | BR-01/02; US-01-AC-07; US-03-AC-08/09; US-07-AC-12; EC-07 | View-only xem/lọc/detail được, không sửa và không Progress; server chặn ghi/preview/bulk khi thiếu edit. User chỉ có quyền tạo sync đọc definition cho tooltip được, không đọc detail PI bằng quyền đó. Thu hồi edit trước confirm → từ chối; sau chốt → job tiếp tục, lượt mới bị từ chối. Industry scope giữ như quyền hiện hành. |
| G03 · Cột/danh sách/detail | BR-03/04/05/20; US-01-AC-01–09; EC-08/16 | Mặc định ẩn; Apply/Cancel/đóng popover; nhóm/Select All/indeterminate; persistence như cột cũ; sau Label trước AI Standard Category, thứ tự tạo. Current values đủ field mở; history mới nhất, tối đa 200; error/retry không giả empty. Definition lỗi chỉ khóa phần segmentation. |
| G04 · Filter và panel | BR-06–08; US-02-AC-01–05 | min/max một/cả hai đầu, inclusive, thập phân, clamp, min>max rỗng; Text contains không phân biệt hoa/thường nhưng phân biệt dấu; missing khác 0. AND với field khác/Search; chip, Remove All, Reset, đổi Search đều xóa lựa chọn. 6 nhóm, tìm nhanh/badge/summary, 8 special flags giữ nghĩa cũ. |
| G05 · Sửa một PI/validator | BR-09/10/18; US-03-AC-01–11; EC-04/05/14 | Enter/blur lưu, Esc hủy, trống gỡ; lỗi lần đầu lúc lưu, khi đang lỗi kiểm lại mỗi lần sửa. Không đổi → không ghi/audit/toast. Number tương đương và Text khác hoa/thường. UI giữ input khi lỗi Solr; lỗi publish audit sau Solr thành công vẫn success + log, theo 3.1. |
| G06 · Chọn phạm vi/preview | BR-11/12/14/15; US-04-AC-02/03/04/07/09; US-05-AC-02/03/06/07; EC-06/15 | Tick ID hoặc all filtered; preview trên **toàn bộ tập**, Clear đếm hợp của PI có value ở các field, không cộng trùng PI. Preview loading/error khóa Confirm; Retry; Clear affected=0 không tạo lượt. Chốt ID ở confirm, preview có thể lệch nếu data đổi. Đổi filter sau confirm không thay tập job. |
| G07 · Set/Clear ghi ngay | BR-13/15/16/19; US-04-AC-01/05/06/08/10; US-05-AC-01/04/05/08; EC-03/05 | Set đúng một field/value và overwrite; đổi field xóa New value. Clear ≥1 field, không “chọn tất cả field”; 0 khác null. 999 PI không tracker nền, no-op tính OK nhưng không audit. Solr lỗi có thể partial theo B1; realtime xác minh/audit phần đã ghi. |
| G08 · Bulk nền và Progress | BR-12/16/17; US-07-AC-01–05/09/10/12/13; EC-04/05/07/09 | 1.000/50.000 tạo tracker PROCESSING và chunk theo cấu hình. User rời trang/đổi filter/mất edit không đổi tập. Job chờ 0%, không Cancel; DONE/FAILED rời Progress sau toast. Lượt thường: `chunk_done ≥ chunk_total` mới DONE, kể cả có SKIP; không dùng `processed_count ≥ loaded_count`. |
| G09 · Recovery/queue/race | US-07-AC-06/07/08/11/14; EC-01/02/04/05/10; D3/D5 | Retry không paused/timeout; restart/redelivery và DONE sớm; chunk sau DONE vẫn ghi; FAILED thì chunk sau ack không ghi. Orphan tracker → warn/ack, không ghi; MySQL mất kết nối không được hiểu thành tracker không tồn tại. Publish thất bại xóa tracker, quan sát cả message đã publish và phần đã ghi. Xóa PI giữa đọc–ghi không tạo doc rác; archive theo 3.1. |
| G10 · Audit/history | BR-10/19/20; US-03-AC-05/06; US-04-AC-06; US-05-AC-04; D3 §3.6/Worker §4.4 | Null→value, 0→null, Text→null; 1 header+1 value cho mỗi PI×field đổi trong lượt thường; đúng user chốt job/action/time/field/previous/new. No-op không dòng; field đã xóa còn tên lịch sử. Test riêng thiếu/trễ/trùng theo fault đã chấp nhận; không dùng audit count làm số PI đã commit. Regression audit `many-update`/nhánh industry–brand. |
| G11 · Vòng đời field | BR-04/21; US-08-AC-01–03; EC-10 | API tạo field mới Number và Text; tên/type/length/code; duplicate cùng code khác kiểu hoặc đã xóa; hai create cạnh tranh chỉ một thành công. DELETE còn 1 value, còn job trong field_id/field_ids, Solr lỗi, ghi chen giữa hai lần đếm, delete cạnh tranh; kiểm rollback soft-delete. Thành công rời 5 chỗ UI sau nạp lại, giữ snapshot/history, không tái dùng code. |
| G12 · Sync UI và filter | BR-22/25/26; US-06-AC-01/07/08/09/11; EC-08 | 3 radio, default All Fields, ghi chú lock dưới mode 1/3, tooltip từng mode/field theo thứ tự. Field lỗi → tooltip fallback Segmentation, không chặn tạo sync. Request cũ đúng tag sau Title; filter mode mới chính xác, All Fields theo ngoại lệ. Kiểm trần FE thường/admin, AND với filter/Search. |
| G13 · Sync data/lock | BR-23/24/27; US-06-AC-02–06/10; US-09-AC-01–03; EC-11–13 | So ma trận 3.6; explicit names/null/0; phạm vi ID/period và mapping/labels. Lock dựa industry của **record**, lock/boundary snapshot lúc tạo; value đọc lúc chạy. Toàn bộ lock vẫn Synced + log skip; record chưa có không tạo. Hai mode cùng ghi: dynamic field theo lượt sau, mapping/labels chỉ All Fields ghi. |
| G14 · Analysis Report | Chốt C4; D4 Phần 14 | Approve với include/exclude ID và filter đều mang field; null clear; field mới không release; không field mở thì như mapping cũ. Lookup definition lỗi trước startProcessing: không tracker mới/không message thiếu field, retry sau hồi phục đúng một tracker của lượt sạch. Labels/lock/sheet impact theo 3.1. |
| G15 · WS/MS | BR-28; US-09-AC-04/05; D6 | Tuần/tháng mới chép mọi field hiện có, trống→trống; đổi PI sau snapshot không tự đổi record nếu chưa có writer. Chạy lại tuần chụp value PI mới theo A2; có/trống/no-value đều kiểm. Input số kỳ cố định: sold/GMV/giá không lệch baseline; mapping/label theo luồng hiện tại. |
| G16 · Sync industry | BR-29; US-09-AC-06; D6 E1/E1b/E2 | Mapper có field trong `fields` và `select`, so dynamic field trong `where`, `isUpdate=true`. Dữ liệu mapping giống nhau nhưng dynamic field khác vẫn được sync. Chỉ định→chép; không chỉ định→giữ; PI trống→clear; locked record→giữ. Evidence phải tới service ghi Solr cuối, không dừng ở queue. |

### 3.4 Decision table dữ liệu value, filter và no-op

Áp validator cho ô bảng **và** popup Set. Giá trị test dưới đây là dữ liệu QA đề xuất để phân vùng; expected lấy B2 S2 và D2 §6.5, không phải config mới.

| Miền | Dữ liệu/biên tối thiểu | Expected / điểm phải quan sát |
|---|---|---|
| Number hợp lệ | 0; 1.505; 0.12345; 1000000; ` 12.5 `; 007; 1500.50; 20.00; 1.500 | Nhận sau trim, 0 giữ khác null; lần lượt chuẩn hóa 7/1500.5/20/1.5; không dấu hàng nghìn, không đơn vị. |
| Number không hợp lệ | -5; -1,5; -5g; 1,5; 1,500.5; .5; 5.; 5g; 1000000.01; 2000000.555; dạng mũ nhập `1e-7` | Không lưu qua FE. Thứ tự lỗi: comma → negative → notNumber → range. `-1,5` hiện comma; `-5g` hiện negative. `1e-7` không khớp cú pháp số của B2. |
| Precision | 0.0000001; 0.1234567890123456789; số có cả phần nguyên và phần lẻ dài | Theo D2: 15 chữ số có nghĩa tính cả phần nguyên; không hiện dạng mũ; kiểm UI, detail và history cùng quy tắc. Không dùng ngưỡng tự đặt cho mọi số double ngoài bộ oracle đã chốt. |
| Text hợp lệ | `Hộp giấy`; `Lon_330-ml, loại A.`; chuỗi có chữ thuộc hệ chữ khác; khoảng trắng đầu/cuối và nhiều khoảng trắng giữa; chỉ ký tự dấu cho phép không có chữ số | Trim đầu/cuối, giữ giữa; chỉ chữ/chữ số/space/`.` `,` `-` `_`. Value không bắt buộc chứa chữ nếu không rơi vào rule numeric-like. |
| Text không hợp lệ | `5`, `-5`, `+5`, `1.5`, `1,000`, `1 000`; `Hộp/Túi`; `Hộp (lớn) #`; emoji; tab/xuống dòng giữa chuỗi | Numeric-like bị chặn; ký tự ngoài whitelist bị chặn, thông báo liệt kê đúng ký tự (`↵`, `⇥`). `+5` báo notText trước invalidChars. Tab/newline đầu/cuối bị trim trước validation. |
| Text length / Unicode | 254, 255, 256 ký tự sau trim; 255 ký tự thêm space đầu/cuối; tiếng Việt có dấu dạng dựng sẵn và dạng tổ hợp | 255 nhận, 256 tooLong; đếm ký tự hiển thị theo B2, không đếm byte. Nếu hai biểu diễn Unicode khác kết quả, ghi defect/deviation với input codepoint rõ ràng, không tự đổi rule. TooLong → notText → invalidChars. |
| Trống / no-op | Inline rỗng hoặc chỉ whitespace; Set rỗng; 1.5→1.50; 7→007; null→null; Text cùng chuỗi và chỉ đổi hoa/thường | Inline trống gỡ; Set rỗng báo required; số tương đương/null→null không ghi/audit/toast; đổi hoa/thường Text là thay đổi thật. |
| Filter Number | Chỉ min/max; hai đầu bằng nhau; min>max; -5; 2000000; max=1.555 với PI 1.55 và 1.56; input `-`, `.`, `-.`, `1.2.3` | Bao gồm biên; clamp về 0/1000000; min>max kết quả rỗng. 1.55 có, 1.56 không. Theo D3 FE: chưa có chữ số không gửi biên; giữ chấm đầu, `1.2.3`→1.23; áp cả lần gõ đầu và lần sửa sau. |
| Filter Text/missing | `hộp`, `HỘP`, `hop`, chuỗi con `ộp`, chuỗi trim, ký tự đặc biệt trong chuỗi tìm; PI null/0 | Contains không phân biệt case, phân biệt dấu và thật sự chứa chuỗi con; special query được escape. Missing chỉ null/field absent, không lấy 0. Tick missing xóa/disable điều kiện của chính field; bỏ tick không khôi phục input. |

### 3.5 Dữ liệu bulk, state transition và failure

**Bộ dữ liệu:** PI riêng theo nhóm/case, có manifest ownership và snapshot trước chạy. Tạo tập có value bằng đích, khác đích, trống, 0, archive, bị xóa sau chốt và PI ngoài scope làm đối chứng. Với Clear nhiều field, có PI giữ chỉ field A, chỉ B, cả A+B và không field nào để kiểm đếm **PI duy nhất**; affected không phải số field bị xóa.

| Boundary / thay đổi | Cách kiểm | Oracle |
|---|---|---|
| Chưa chọn PI / field / value | Mở Edit Mode/Set/Clear, confirm thiếu dữ liệu | Disable khi chưa chọn PI; required đúng lúc; không tạo lượt ngoài ý muốn. B2 BR-11–15. |
| 999 / 1.000 / 1.001 PI | Set và Clear, scope ID và scope filter | 999 ghi ngay; từ 1.000 nền, server chọn mode. Không chọn ngưỡng theo affected: tập 1.000 mà chỉ vài PI đổi vẫn nền. B2 BR-16, D3 §4.5. |
| 49.999 / 50.000 / 50.001 PI | All filtered và gọi bulk vượt trần | Trong trần chọn được; 50.001 không có link all, server trả scope-limit theo D3. Preview không chỉ đếm trang hiện tại. |
| Preview khác confirm | Thay tập match khi popup mở; đổi industry một PI sau chốt, thêm PI mới khớp | Preview là snapshot lúc chọn field; tập ID lúc confirm mới là oracle. PI mới sau confirm không được tự thêm; đổi industry/không còn match không phải lý do SKIP trong tập đã chốt. |
| Lượt thường có SKIP | Xóa/archive trước worker đọc; có cả no-op | OK gồm đổi + không đổi; SKIP riêng; `OK+FAIL+SKIP=TOTAL` khi không redelivery. DONE theo chunk đủ dù processed_count thấp hơn loaded_count. |
| Lỗi ghi ngay | Fault Solr sau một phần doc | Trả lỗi; xác minh phần đã ghi qua realtime `/get`, audit cho phần xác định đã ghi; không giả định rollback. Không dùng toast `0` làm oracle data. |
| MySQL/queue publish lỗi | Hỏng health check; timeout publish sau một số message đã được nhận | Đối chiếu lỗi health `503` và lỗi publish `500` theo D3; tracker publish lỗi bị xóa. Orphan message warn/ack, không ghi thêm. Phần đã ghi trước xóa tracker được giữ; ghi nhận dữ liệu thật trước rerun. |
| Solr/MySQL/Mongo lỗi nền | Chặn sau ít nhất một chunk đã commit, rồi khôi phục; lặp lại lỗi sau hồi phục | PROCESSING, retry theo timeout cấu hình; không Paused/Failed theo 60 phút. Mở lại xử lý tiếp; giữ diff khi retry cùng process theo D3; ghi rõ khả năng trùng audit. |
| Restart / redelivery | Fault sau ghi Solr trước audit; sau audit trước đếm; sau đếm trước ack; giữ chunk khác tới muộn | Đọc lại value, phân biệt thiếu/trùng audit; count có thể vượt, DONE sớm đã chấp nhận. Chunk sau DONE vẫn ghi khi field còn; kiểm toàn tập cuối cùng và không lan ngoài scope. |
| Field bị xóa / tracker FAILED | Dùng field QA 0 value, job dừng trước lô đầu; set deleted_at ở staging để tạo race | Không dựng bằng DELETE bình thường (bị chặn). Worker FAILED, phần chưa ghi không đổi; chunk sau FAILED ack không ghi; trường hợp DONE sớm rồi field mất giữ DONE theo D3. Restore definition theo manifest. |
| Đồng thời cùng PI/field | Hai user, inline và job; dùng value đích phân biệt | Lần ghi sau thắng, không cảnh báo/version lock; audit theo lượt ghi thường. `_version_:1` chỉ yêu cầu doc tồn tại, không phải CAS chống ghi đè. |
| PI xóa giữa đọc–ghi | Chặn tại khe, xóa PI QA rồi tiếp tục | Solr 409; realtime get, retry tối đa 3 vòng theo D3 §3.6; không tạo doc rác. Nếu lặp 409 hết vòng, đi nhánh lỗi; archive race áp ngoại lệ 3.1. |

**API definition — contract để thiết kế G11 (D3 API §4.8/§5):** POST dùng `{name, type}`, không dùng key `data_type` của bảng MySQL. Kiểm tên sau trim ở biên 1/100/101 ký tự, tên rỗng, ngoài ASCII, chỉ ký tự đặc biệt làm code rỗng, type ngoài `NUMBER`/`TEXT`. Tạo hợp lệ trả 201; tên/code không hợp lệ 400; duplicate code kể cả đã soft-delete hoặc khác kiểu trả 409. `Pack Size`, `pack size`, `Pack-Size` có cùng code; thử hai create đồng thời để kiểm unique cuối cùng. GET/PATCH trên service nội bộ và DELETE không có ID không được mở thêm ngoài contract 405; đọc danh sách dùng `GET eca/dynamic-fields`. DELETE ID không có/đã xóa trả 404; còn value (kể cả 0) trả 409 kèm `pi_count`; còn job trả 409 kèm tracker; Solr lỗi trả 503 và definition không bị xóa hoặc đã hoàn tác. Xóa hợp lệ trả 200 sau bước chờ 5 giây + soft commit + đếm lại; không áp timeout UI 2 giây của lưu một PI vào DELETE này. Quyền create và delete-any được kiểm độc lập, thiếu quyền trả 403.

**State transition thực tế:** tạo/chờ/đang ghi đều `PROCESSING`; lỗi hạ tầng giữ `PROCESSING`; đủ chunk → `DONE`; field mất khi chưa DONE → `FAILED`. Không có `QUEUED`, `PAUSED`, cancel hoặc tự Failed sau 60 phút. Trần năng lực là **chunk** đồng thời (`prefetchCount × số pod`), không phải cố định 11 job. Số 11 là cấu hình khởi điểm đề xuất và workload benchmark; phải chụp runtime trước chạy (D3 Worker §4.3).

### 3.6 Ma trận sync, lock và snapshot

Dữ liệu cần có cùng PI với value hiện tại khác record tuần/tháng; một field 0, một field trống trên PI nhưng record có value cũ; mapping/labels khác nhau giữa PI và record; record thuộc industry lock và không lock; period đóng/mở/sát rolling boundary; PI thật sự không có record. **Không suy thiếu record chỉ từ sold=0**: D5/D6 ghi weekly có thể vẫn có record sold=0, monthly bỏ sold≤0.

| Luồng | Field được đổi | Lock / record thiếu | Mốc lấy dữ liệu và oracle |
|---|---|---|---|
| Sync Only Segmentation | Chỉ mọi dynamic field của request; 0 giữ 0, PI trống ghi null | Lock+period đóng SKIP; mở được cập nhật; không tạo record thiếu | Danh sách field lúc gửi request; **value lúc consumer đọc PI**. Industry/model/brand/product_line/labels và số kỳ giữ nguyên. |
| Sync All Fields | Mapping + labels + dynamic field | Cùng lock plan mode mới; missing record SKIP | Dynamic field chép/clear giống mode mới; mapping/labels theo luồng hiện tại. |
| Sync Only Labels | Chỉ labels | Không áp lock như hiện tại | Dynamic field và mapping giữ nguyên, kể cả PI value mới/trống. |
| Analysis Report approve | Mapping + dynamic field | Giữ luật cũ: không lock, không labels; không tạo record thiếu | Đọc definition một lần/report trước tracker; kiểm cả nhánh ID và filter. Sheet impact không thêm cột. |
| WS/MS kỳ mới | Ghi nguyên doc có dynamic field PI | Điều kiện tạo record theo job cũ, không biến thành sync có lock | Value tại lúc job đọc PI; thay PI sau đó chưa có writer thì snapshot giữ cũ. |
| Tính lại tuần | Ghi lại nguyên doc | Theo job hiện tại | Chụp lại dynamic field/mapping/labels mới theo A2; không dùng expected giữ snapshot cũ trong FRD. |
| Sync industry chiều 1 | Chỉ field được mapper chỉ định | Cổng lock như hiện tại; record SKIP giữ nguyên | Value tại lúc chạy; không chỉ định dynamic field thì không đổi; cần E1/E1b/E2. |

Các nhánh bổ sung bắt buộc cho G13:

- Đối chiếu lock theo **industry_id của record**, kể cả industry của PI đã khác. Lock state và rolling boundary được chốt lúc tạo request; đổi lock sau tạo không được làm request cũ đổi kế hoạch. Nguồn B2 BR-24/D4; công thức rolling boundary cụ thể cần nguồn 02-F01 hiện hành (Q3), không tự đặt số tuần/tháng.
- Request vắt qua period đóng/mở: tách phần lock/unlock đúng message `lookupFilters`, Redis tracking/callback theo D4. Toàn bộ bị SKIP vẫn kết thúc bình thường; thêm log lý do lock theo `process_id`, tối đa một dòng/request, có industry, requested range, `synced_for_locked`. Không log lock khi Only Labels, không lock hoặc toàn period mở (D4 API §4.2).
- Mọi `fields` trong message sync là **tên cụ thể**, không wildcard, không dấu `-`, cùng tên PI và PIW/PIM. Wildcard sẽ không clear value cũ khi field absent; phải chứng minh `set:null` xóa field và `0` không bị coi null (D4 §6.2a/consumer §4.1).
- Tạo thêm field giữa hai lần gửi request: request cũ không tự thêm field; request mới có field mới mà không release. Đổi value PI sau tạo trước consumer chạy → nhận value mới lúc đọc, không phải value lúc tạo.
- Hai mode ghi cùng record theo cả hai thứ tự: dynamic field theo lượt hoàn tất sau; Only Segmentation không đè mapping/labels của All Fields. Kiểm `title_exactly`/`normalized_title_exactly` không bị nhân đôi sau atomic update (D2/D4).
- Sync transient error/restart: theo dõi cursor/message và dữ liệu sau recovery. Không yêu cầu trạng thái Failed mới; nếu chưa biết ack/requeue chính xác thì case ở Q2 phải BLOCKED, không suy từ status UI.

### 3.7 NFR có nguồn và cách đo

Nguồn threshold: **B2 S4**, được D1–D3 nhắc lại. Đo trên staging, GMT+7, cùng build/config/data; ghi request count, phân bố latency, concurrency, thời gian chờ queue và retry riêng. **[Giả định - Assumption] (Need Confirm) Q4:** số mẫu, warm-up, thời lượng và cách đo từ k6/API tới mốc UI/toast cần Dev Lead/QA chốt trước benchmark; một lần chạy thành công không chứng minh P95.

| Chặng | Workload / pass target có nguồn | Cách quan sát |
|---|---|---|
| Lưu một PI | P95 ≤2 giây, Enter→ô rời edit và toast | API timings + dấu thời gian UI; tách audit bất đồng bộ. |
| Ghi ngay | Các cỡ 10/500/999 PI; P95 ≤5 giây ở 999 PI, confirm→toast | Không thay bằng chỉ thời gian Solr; latency publish audit và response nằm trong flow. |
| Bulk nền | 1.000/10.000/50.000 PI; tại 50.000: P50 ≤5 phút, P95 ≤15 phút | Bắt đầu ghi→ghi xong thực, không tính queue wait. Dùng logs/ID đối soát, không lấy DONE sớm làm mốc hoàn tất data. Fault/retry đo riêng. |
| Preview | 50.000 PI: P95 ≤3 giây | Chọn field→hiện count; cả Set và Clear nhiều field. |
| Listing/filter | Trang 100 dòng, kho ≥1 triệu PI, đủ filter 4 field go-live + điều kiện khác: P95 ≤3 giây | Có Text contains/AND, đúng cấu hình cache Solr; không chỉ Number. |
| Detail | PI có ≤200 dòng lịch sử, P95 ≤2 giây | API→render đủ hai khối; kiểm index Mongo thực tế. |
| Đồng thời | 11 ECI member, mỗi người một industry; benchmark 11 job | Mốc latency trên vẫn đạt; ghi prefetch/pod thật và queue wait. Không đồng nhất 11 VU với trần job hệ thống. |
| Freshness | Value xuất hiện ở lần nạp kế tiếp theo B2; D3 đề xuất `commitWithin=1000 ms`, query thấy sau 1 giây | Kiểm bảng/detail/filter ngay sau response và sau 1 giây; nếu reload ngay chưa thấy, ghi lệch “lần nạp kế tiếp”, chốt Q5; không âm thầm cho phép 15 giây autoSoftCommit. |
| Audit latency | D3 API §6 kiểm một PI có header+value trong ≤10 giây; bulk <1.000 tới 999 event chưa có ngưỡng chốt | Đo từ Solr ghi thành công tới Mongo/popup; ≤10 giây là mốc verification Dev, không thay bằng SLA business cho 999 PI (Q5). |

Đo thêm có điều kiện: query trong lúc job 50.000 PI/xóa field; delete gồm chờ 5 giây + soft commit + hai lần đếm, chưa có SLA DELETE; job WS/MS tăng ≤5% và workload khoảng 50 field là **đề xuất trong D2/D6, Need Confirm Q4**, không tự áp làm điều kiện fail. Giữ baseline số WS/MS cùng input: sold/GMV/giá chênh lệch 0 theo D6. Không áp hai trần 60 phút của FRD đã bị B2/B3 thay thế.

### 3.8 Các điểm cần xác nhận và giới hạn nghiệm thu

Các hành vi đã chốt ở 3.1 **không hỏi lại để quyết định nghiệp vụ**. Bảng này theo dõi approval, baseline và thông tin còn thiếu để execute/đánh giá đúng.

| ID | [Giả định - Assumption] (Need Confirm) | Tác động / nhóm bị block | Owner và điều kiện đóng |
|---|---|---|---|
| Q1 | BA chưa đồng bộ FRD theo D5; 4 TDU còn Ready for Dev=No dù tech review nói có thể implement có điều kiện | Chưa sign-off 9 AC theo câu chữ gốc; không tuyên bố task 9513 Done hoặc build sẵn sàng | BA cập nhật/duyệt baseline, gồm Analysis Report và các chốt 07/12; Leader duyệt 4 TDU. Có thể soạn testcase/test phần không phụ thuộc khi đã có build. |
| Q2 | Chưa có manifest runtime: build/URL, bảng definition thật, mode enum, queue/binding/durability, chunk size, ack khi handler throw, broker consumer_timeout, index Mongo, failedIdleTimeout, prefetch/pod | G01/G08–G14 và recovery chưa chấm đầy đủ; không coi các tên đề xuất là runtime đã xác nhận | Dev/DevOps cung cấp config đã resolve và image/package version; xác nhận reconnect/ack/requeue bằng thử có kiểm soát. |
| Q3 | Bản nguồn đầy đủ 02-F01 hiện hành và rolling boundary/lock gate chưa nằm trong folder được cung cấp; E1/E1b/E2 chưa có evidence | G13 tại boundary và G16 end to end bị block cho tới khi có nguồn/route; không tự đặt rolling period | BA/Dev cung cấp baseline lock; Data Team xác định writer cuối, mapper fields/select/where/isUpdate, lịch staging và kết quả E2. |
| Q4 | Benchmark chưa có kết quả; chưa chốt mẫu/thời lượng, baseline WS/MS, lịch tải 11 user; threshold mở rộng ~50 field và tăng job ≤5% còn đề xuất | Chưa kết luận P50/P95 hoặc release NFR; không hạ target FRD | Dev Lead/QA/Infra chốt protocol và môi trường; PM duyệt nếu thay target hoặc nhận giới hạn đo. |
| Q5 | Reload ngay có thể sớm hơn commitWithin; poll Progress 30 giây còn mở; audit bulk tới 999 event chưa có SLA | Freshness/UX timing/audit bulk chưa có oracle thời gian hoàn chỉnh | Dev+PM xác nhận timing và thiết kế final/fallback sau benchmark, phân biệt value visibility, audit visibility, toast poll. |
| Q6 | Chưa có URL staging, accounts/industry scope, quyền fault/seed và cách reset dữ liệu cô lập | Các case ghi/race/NFR chưa thể chạy an toàn và lặp lại | QA/DevOps cung cấp môi trường/slot, accounts theo mục 4, ownership và snapshot/restore. Không dùng production để dựng lỗi. |
| Q7 | Side effect event `eca.update_directly_product_item` khi chỉ đổi dynamic field vẫn Open trong D3 | Chưa đánh giá regression consumer của event; audit event đã chốt có gửi, không hỏi lại | Dev xác định có phát event trực tiếp không, consumer liên quan và contract cần regression. |
| Q8 | D6 loại dynamic field sang ClickHouse khỏi work item nhưng C7 #3 vẫn Open về xác nhận boundary downstream | Có thể hiểu nhầm Phase 0 đã cấp value cho consumer ClickHouse; chưa chốt claim bàn giao đó | Dev/Data Pipeline xác nhận không consumer Phase 0 nào cần field tại ClickHouse, ghi rõ boundary; nếu có, bổ sung scope/contract rồi đánh giá lại. |
| Q9 | Phạm vi TH/danh sách field/lock gate TH chưa được BA xác nhận | Không chặn VN; **chưa mở full functional TH**. Schema TH vẫn kiểm theo rollout chung | BA/PM chốt release TH; DevOps kiểm DB migration TH, queue riêng, lock hoặc ngoại lệ được duyệt trước khi mở đợt TH. |

## 4. MÔI TRƯỜNG KIỂM THỬ (Test Environment)

Môi trường thực thi đề xuất là **staging/testing dành cho VN** theo NFR/verification trong technical spec. **[Giả định - Assumption] (Need Confirm) Q6:** URL, namespace, deployment, phiên bản trình duyệt và test window chưa được nguồn cung cấp. Web desktop dùng trình duyệt nằm trong support matrix hiện hành do owner cung cấp; không tự cam kết browser/version cụ thể hoặc native mobile.

| Thành phần | Điểm cần có / cấu hình cần đối chiếu nguồn |
|---|---|
| Web/API | `eca-tool`, `social-listening-api` đúng build 9510; API paths theo D3, 3 Sync Mode FE/BE cùng enum; appCode mapping. D3/D4. |
| Foundation | `sl-api-migrates` và `solr-schemas` đúng version; schema trước seed/API; DDL definition, seed VN riêng, catalog hai quyền nội bộ không tự gán role. Ready for Dev chưa phải deploy evidence. D2. |
| Solr | Collection PI VN `product_items`; PIW/PIM `product_item_weekly`/`product_item_monthly` qua alias/shard/config thực tế; 4 configset gồm `th_product_items`, `th_product_item_time_range` có pattern. Mapping collection→configset, global collection còn Open: Q2. |
| MySQL | VN `eca_reports` cho definition (**tên bảng chưa chốt**), `monitoring_app_new.trackers` cho trạng thái/đếm và permission; danh sách ID trong **message**, không trong tracker metadata/bảng riêng. D1–D3. |
| Mongo | Audit headers/values, API `mongooseEciClient` và worker cùng đúng DB môi trường; `ecomheat_production` chỉ là tên production trong D1, **không dùng làm đích test**. Header index `{record_pk,table,created_at}`, value index `{audit_log_id}` cần xác minh Q2. |
| Worker/audit | `ynm-ecomheat` bulk worker + `AuditLogEventWorker/AuditLogWriter`; package core mới cho null/0/action; queue đề xuất `ecomheat.dynamic_field_bulk`, audit `ecomheat.audit_log_event`, exchange `ynm-eca`. Xác nhận queue thực, không lấy proposal làm env đã có. |
| Report Sync | Queue `app.eci.trigger.report_synchronization`; `ynm-eca` consumer k8s-job-trigger enable; callback `synced` về `ynm-ecomheat` API; Redis tracking cho lock-range theo D4. |
| Snapshot/industry | Job `ws-ms-calculate-pi-histories`, ClickHouse `product_item_histories_distributed` hoặc env `PRODUCT_ITEM_HISTORIES_TABLE`; input/dateRun cố định; loader/load-data-by-message-queue và writer cuối theo E1. Không chạy job toàn industry dùng chung khi chưa có phạm vi QA. |
| Observability | Quyền đọc request/log, query Solr realtime và search, MySQL tracker/definition, Mongo audit, RabbitMQ và Redis key thuộc lượt QA; timestamp/correlation theo ID; nơi lưu evidence. |
| Fault và restore | Điểm dừng có kiểm soát trước/sau Solr/audit/tracker/ack; quyền tạm cho account staging; snapshot PI/record/lock/config; script restore có manifest ownership. |

**Accounts tối thiểu theo vai trò nguồn:** không quyền liên quan; chỉ view Product Management; view+edit; user bị thu hồi edit giữa phiên; user chỉ create Report Sync; system admin; user chỉ có `dynamic-field-definitions:create`, rồi bổ sung `delete-any` tạm trong staging để tách hai quyền. Đối chiếu resource/action thực theo D3 §3.1; không gán quyền chung vào role thật để tiện test.

**Data tối thiểu:** đủ 4 field seed VN và field QA mới Number/Text; PI có/trống/0/no-op/archived/out-of-scope; các tập boundary 3.5; PIW/PIM period mở/đóng và thiếu record; industry lock/unlock với PI và record industry khác; PI có history 200 và hơn 200 dòng; Analysis Report các nhánh; kho ≥1 triệu PI cho NFR listing. Cần manifest IDs riêng, snapshot số kỳ và definition/lock trước chạy. Test plan không tự sinh hoặc seed data; script/data sẽ được chuẩn bị sau khi chốt schema/routing.

## 5. TIÊU CHÍ ĐÁNH GIÁ (Entry & Exit Criteria)

### 5.1 Entry theo giai đoạn

- **Bắt đầu thiết kế testcase:** đọc baseline B1/B2+D5, 9 AC lệch được gắn deviation; owner review Q1 đã xác định. Không cần chờ deploy để làm phần thiết kế độc lập.
- **Bắt đầu functional/integration:** đúng image/API/FE/worker đã deploy; Foundation schema/seed/permission smoke đạt; Dev cung cấp kết quả unit/integration liên quan validator, build-filter-query/resolve-scope/permission, worker null/0/skip, sync field/lock. Đây là đề xuất gate QA, không phải tuyên bố Dev đã pass.
- Có URL/access/accounts/data/restore và correlation tại mục 4; Q2/Q6 đóng đủ cho nhóm chạy. Không còn lỗi smoke khiến lưu một PI hoặc đọc lại field không thực hiện được.
- **Bắt đầu lock/industry:** có nguồn rolling boundary Q3; Data Team hoàn tất route/mapper và lịch chạy E1/E1b trước G16. Không dùng output queue làm điểm kết thúc nghiệm thu.
- **Bắt đầu recovery/NFR:** fault được cô lập; broker/ack/retry config và benchmark protocol Q2/Q4/Q5 đã chốt; kho dữ liệu đủ workload, có baseline cùng input. Không đo P95 trên tập nhỏ rồi suy ra tải production.

### 5.2 Exit / đề xuất gate QA để sign-off

Các gate sau là đề xuất của kế hoạch này, cần QA Lead/PM chấp thuận trong review, không phải severity policy được Jira định nghĩa:

- Các nhóm G01–G16 thuộc release VN có kết quả và evidence; phần chưa chạy ghi **BLOCKED/NOT RUN**, nêu owner và phạm vi ảnh hưởng. Không chốt full Phase 0 khi G16 hoặc nhánh WS/MS/lock còn thiếu evidence mà chưa có quyết định release boundary được phê duyệt.
- Traceability testcase→BR/AC/EC và deviation cập nhật; 9 AC lệch câu chữ không bị đánh PASS âm thầm. Q1 có baseline/approval hoặc waiver cụ thể trước sign-off nghiệp vụ; task 9513 chỉ coi Done khi Leader approval 4 TDU có bằng chứng.
- Lượt thường chứng minh value, phạm vi PI, no-op/0/null, history và count đúng; recovery chứng minh không bỏ mất ghi thật ngoài hạn chế đã chấp nhận. Đối soát xong dữ liệu sau chunk cuối thực thi, không dừng tại toast/DONE/Synced sớm.
- Mode mới giữ mapping/labels/số kỳ và lock đúng; All Fields/Only Labels/Analysis Report đúng từng contract; WS/MS sold/GMV/giá cùng input chênh lệch 0; regression các control cũ và audit cũ đạt.
- Có số đo các NFR còn hiệu lực theo 3.7. Nếu không đo đủ điều kiện hoặc vượt target, ghi rõ gap và quyết định của PM/Dev Lead; không tự giảm ngưỡng hoặc coi một run là P95 đạt.
- Không còn lỗi chưa xử lý gây ghi ngoài scope, sai quyền, sai lock ở luồng bắt buộc, mất/đổi sai value hoặc hồi quy số kỳ. Các defect còn lại có severity/impact, phương án và owner chấp nhận; các hạn chế D5 được lưu riêng, không tính là bug mới chỉ vì khác FRD cũ.
- Evidence/test summary hoàn tất; restore/cleanup được kiểm chứng theo ownership; mọi case chạy dở/retry vô hạn có trạng thái xử lý vận hành rõ ràng. QA/BA/Dev/Data Team xác nhận phần mình phụ trách; PM quyết định release trên phạm vi và giới hạn đã công khai.

## 6. RỦI RO & HƯỚNG GIẢI QUYẾT (Risks & Mitigations)

| Rủi ro / mức ưu tiên QA | Dấu hiệu và tác động | Giảm thiểu / owner |
|---|---|---|
| Baseline BA–Dev và attachment khác nhau · Cao | Expected theo QUEUED/Paused/rollback/snapshot cũ làm kết luận sai; spec Ready for Dev chưa được duyệt | Dùng bảng 3.1, link quyết định theo từng case; khóa version baseline và Q1. BA/Leader/QA. |
| DONE/Synced sớm, count trùng sau redelivery · Cao | Toast success trong khi còn ID chưa ghi, FAIL âm hoặc OK vượt; người dùng có thể xóa field/rerun quá sớm | So từng ID trước–sau với tập chốt, kiểm chunk tới muộn vẫn xử lý; FE kẹp FAIL; ghi rủi ro đã chấp nhận và hướng ECI kiểm/rerun theo filter. Dev/QA/ECI. |
| Retry vô hạn giữ slot / chặn queue · Cao | Log lặp cursor, PROCESSING kéo dài, request sau không tiến; không có timeout/Paused | Fault cô lập, monitor queue/ack/cursor và runtime timeout, đóng Q2; restore và runbook xử lý message QA trước kết thúc. Dev/DevOps. |
| Freshness và audit không cùng thời điểm · Cao | Value đã ghi nhưng query/filter cũ, hoặc popup history thiếu/trễ/trùng; dễ suy commit chưa xảy ra | Tách realtime/search/audit evidence, đo commitWithin/poll/audit; null/0 regression và index; công khai accepted gap, không dùng audit làm commit ledger. Dev/QA. |
| Race xóa PI/field và archive · Cao | Atomic update sinh doc thiếu field, field soft-delete nhưng value chen giữa, job SKIP không DONE | `_version_:1`, realtime 409 handling; kiểm job trước delete và soft commit/đếm lại/hoàn tác; DONE theo chunk. Archive race là ngoại lệ đã chấp nhận. Dev. |
| Rò phạm vi/lock giữa các đường sync · Cao | Mode mới đổi mapping/labels hoặc period đóng; áp lock nhầm Analysis Report; schema/seed lẫn VN/TH | Ma trận 3.6 với mapping PI≠record, lock snapshot và explicit field names; smoke schema TH riêng nhưng không bật feature/seed; Q3/Q9. Dev/BA/DevOps. |
| Sync industry thiếu mapper hoặc writer cuối · Cao | Queue có message nhưng Solr không đổi; record chỉ khác dynamic field bị where cũ loại | Đóng E1/E1b/E2, thêm case mapping giống/dynamic field khác, kiểm cuối Solr; không loại BR-29 khỏi exit. Data Team. |
| Dùng validator/filter chung sai · Trung bình/Cao | Gõ 1.5 thành 15, 0 bị coi trống, Text bỏ dấu, precision sai hoặc formatter đổi dữ liệu | Boundary table, shared cases, bản gốc stored; allowDecimal opt-in; regression Sell Price/Total Sold và Unicode/no-op. FE/BE/QA. |
| Query Text và soft commit tăng tải · Trung bình/Cao | P95 filter/listing vượt khi bulk, index Mongo thiếu, wildcard trên nhiều value khác nhau chậm | Benchmark đúng kho/cache/index/prefetch; cân nhắc n-gram/commit fallback do Dev quyết và PM chấp thuận; không đổi expected freshness ngầm. Dev Lead/Infra. |
| Test ghi dùng data/job chung · Cao | User khác sửa cùng PI, job cũ làm sai evidence, cleanup xóa nhầm snapshot/lock | ID/field/period QA riêng, manifest và precheck, snapshot/restore, fault window cô lập; kiểm ownership sau cleanup. QA/DevOps/Data Team. |

## 7. TÀI LIỆU BÀN GIAO (Deliverables)

**Đã tạo trong lượt này:** test plan Markdown này, gồm inventory nguồn, oracle/deviation, 16 nhóm kiểm thử, ma trận data/boundary/sync, NFR, môi trường và Q1–Q9. Đây là tài liệu chuẩn bị thực thi, không có kết quả test sản phẩm.

**Bàn giao ở các bước QA tiếp theo sau review và chuẩn bị môi trường:**

- Test cases theo G01–G16, gắn BR/AC/EC và quyết định D5; case bị block chỉ rõ Q tương ứng. Không tự đánh dấu AC cũ đạt theo expected khác.
- Test data/manifest và script seed/restore/cleanup theo schema/routing được xác nhận; baseline config, image, permission và số kỳ.
- Evidence từng case, gồm UI/request/message/DB/log theo ID, benchmark protocol và raw timings, biên bản E1/E1b/E2 của Data Team.
- Bug report cho sai khác ngoài quyết định đã chấp nhận; register riêng cho known limitations/deviation và kết quả retest/regression.
- Test Summary / Sign-off: phạm vi VN đã kiểm, PASS/FAIL/BLOCKED/NOT RUN, NFR đo được, defect còn lại, Q đã đóng/còn mở, giới hạn Phase 0/Phase 1/TH/ClickHouse và kết quả restore.

**Quality gate của tài liệu:** kiểm đủ 7 phần đúng thứ tự; rule có nhóm/oracle và source; có boundary/failure/permission/lock/recovery; con số được dẫn nguồn hoặc ghi Need Confirm; không lấy coverage tài liệu làm coverage execution; không dùng artifact cũ thay quyết định 07/12. Lịch execute/estimate QA chưa được nguồn cung cấp, sẽ lập sau khi chốt build, Q2–Q6 và nguồn lực; không dùng estimate Dev làm lịch QA.

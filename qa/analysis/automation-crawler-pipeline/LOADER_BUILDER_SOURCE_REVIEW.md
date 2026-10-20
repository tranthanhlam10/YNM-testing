# Loader và Builder — Cách source hoạt động và những điểm cần cải thiện

Ngày rà soát: **23/09/2026**. Branch: `feature/builder-testcases`, commit source:
`564f580`. Tài liệu dành cho QC và Dev, dùng để đọc source, chạy test hoặc chia sẻ
kiến trúc. Chuyển nơi lưu ngày 24/09/2026 theo yêu cầu người dùng sang
`YNM-testing/qa/analysis/automation-crawler-pipeline/`; ngày và baseline phân tích
vẫn là 23/09/2026. Phạm vi là Loader và Builder; Pusher chỉ được nhắc đến khi ảnh hưởng
kiểm tra dependency toàn repo.

**Đánh giá chính:** hướng test từng service độc lập là hợp lý. Loader đã có
suite kiểm tra đọc nguồn, publish và chống trùng; Builder đã chạy được live.
Tuy nhiên, kết quả từng service chưa chứng minh Loader → Builder tương thích.
Ưu tiên hiện tại là tăng độ tin cậy của assertion/cleanup, xử lý validation của
Builder và làm rõ contract giữa hai đầu.

## 1. Hiểu nhanh các khái niệm

| Từ trong source | Hiểu đơn giản |
| --- | --- |
| Loader | Chọn nguồn đủ điều kiện từ Solr rồi đưa yêu cầu crawl vào hàng đợi. |
| Builder | Nhận nguồn từ hàng đợi, tạo thông tin request để Crawler sử dụng. |
| Harness / context | Bộ điều khiển test: chuẩn bị dữ liệu, khởi động service, nhận kết quả và dọn tài nguyên. |
| Fixture | Dữ liệu mẫu do testcase chuẩn bị, gồm cả dữ liệu đúng và dữ liệu cố tình sai. |
| Schema / contract | Schema kiểm tra cấu trúc và kiểu field. Contract còn gồm ý nghĩa field, queue, cách xử lý lỗi và ACK/retry. |
| Run ID | Mã của một lần chạy, dùng để tìm đúng dữ liệu, queue, process/Pod và log của lần đó. |
| Pod ephemeral | Pod tạm được tạo cho một lần test, sau đó xóa đi. |
| Quiet-window | Khoảng tiếp tục quan sát sau khi đã đủ output để phát hiện message thừa hoặc trùng xuất hiện muộn. |

Ví dụ: một nguồn hợp lệ phải tạo một output Builder chứa hai request trong
`batch`. Kiểm tra “nhận được một output” chưa đủ để khẳng định service “chỉ tạo
đúng một output”; phải quan sát thêm để bắt output thứ hai nếu có.

## 2. Hai luồng đang chạy thực tế

```mermaid
flowchart LR
    LF[Fixture Loader] --> S[(Solr testing)]
    S --> L[Loader thật<br/>process riêng trong Pod pipeline]
    L --> LQ[(Queue output Loader riêng)]
    L --> R[(Redis Set riêng)]
    LQ --> LA[Assertion Loader]
    R --> LA
    BF[Fixture Builder] --> IQ[(Queue input Builder riêng)]
    IQ --> B[Builder thật<br/>Pod ephemeral]
    B --> OQ[(Queue output Builder riêng)]
    OQ --> BA[Assertion Builder]
```

Hai nhánh trong hình hiện **chưa nối với nhau**. Test Builder tự publish fixture,
không lấy message từ lần chạy Loader trước đó. Harness trên máy QC/CI kết nối
trực tiếp tới hạ tầng testing; service trong Pod cũng kết nối hạ tầng đó.

| Nội dung | Loader hiện tại | Builder hiện tại |
| --- | --- | --- |
| Chọn flow | `ACTIVE_PLATFORM_KEY` trong `src/config/platform-registry.ts` | `ACTIVE_BUILDER_FLOW_KEY` trong `src/config/builder/registry.ts` |
| Flow đang chọn | `threads-source-post-no-cookie` | `threads-source-post-no-cookie` |
| Đầu vào do test tạo | Document trong Solr `identity` | JSON/raw message trong RabbitMQ input |
| Cách chạy service | Process automation trong Pod có sẵn | Pod tạm từ Deployment template |
| Code service | Module có trong image Pod được chọn | Image ghim trong registry: `1.0.45-a.5` |
| Kết quả chính | Message nguồn và Redis Set chống trùng | `sources` và `batch` chứa thông tin request |
| Cô lập | Run ID trong fixture, query filter, queue, Redis Set và process marker | Run ID trong queue, Pod labels/UID và artifact; identity chưa riêng hoàn toàn từng case |
| Tài nguyên vẫn dùng chung | Pod CPU/RAM và các cluster testing | Các cluster testing, cấu hình hạ tầng kế thừa từ template |

Loader No-Cookie hiện tìm Pod theo pattern
`^ynmpdp-6166-tr-hashtag-keyword-testing-ynm-crawler-empty-` và dùng module dưới
`/app/services/crawling-loader`. Không áp dụng mô tả cũ “flow này luôn chạy trong
Pod Loader riêng” cho registry hiện tại.

## 3. Đọc source theo trách nhiệm

Cấu trúc mới giữ các layer kỹ thuật, rồi chia `loader/`, `builder/`, `pusher/`
bên trong. Đây là thay đổi tổ chức file; không có nghĩa lifecycle hoặc contract
của các service đã được hợp nhất.

| Muốn tìm gì? | Loader | Builder |
| --- | --- | --- |
| Flow, queue, module/image | [platform-registry.ts](../../../../automation-crawler-pipeline/src/config/platform-registry.ts) | [registry.ts](../../../../automation-crawler-pipeline/src/config/builder/registry.ts) |
| Setup, điều phối, cleanup | [testContext.ts](../../../../automation-crawler-pipeline/src/harness/loader/testContext.ts), [suiteContext.ts](../../../../automation-crawler-pipeline/src/harness/loader/suiteContext.ts) | [testContext.ts](../../../../automation-crawler-pipeline/src/harness/builder/testContext.ts) |
| Start/stop service | [runner.ts](../../../../automation-crawler-pipeline/src/k8s/loader/runner.ts), [pod-loader.cjs](../../../../automation-crawler-pipeline/scripts/loader/pod-loader.cjs) | [runner.ts](../../../../automation-crawler-pipeline/src/k8s/builder/runner.ts) |
| Dữ liệu mẫu | [fixtures/loader](../../../../automation-crawler-pipeline/src/infra/fixtures/loader) | [fixtures/builder](../../../../automation-crawler-pipeline/src/infra/fixtures/builder) |
| Nhận và kiểm tra kết quả | [infra/loader](../../../../automation-crawler-pipeline/src/infra/loader) | [infra/builder](../../../../automation-crawler-pipeline/src/infra/builder) |
| Assertion nghiệp vụ | [tests/loader/suites](../../../../automation-crawler-pipeline/tests/loader/suites) | [tc-builder-core.test.ts](../../../../automation-crawler-pipeline/tests/builder/tc-builder-core.test.ts) |
| Báo cáo | [service-reporter.ts](../../../../automation-crawler-pipeline/scripts/service-reporter.ts) | [builder/reporter.ts](../../../../automation-crawler-pipeline/scripts/builder/reporter.ts) |

Phần dùng chung hiện có K8s client, log/redaction, kiểu runtime handle và các
tiện ích lock/report. Loader dùng `KubernetesServiceProcessRunner`; Builder có
runner quản lý Pod riêng. Hai cách khởi động khác nhau là có lý do, nhưng cách
trả lỗi, ghi evidence và cleanup vẫn nên thống nhất.

## 4. Loader chạy như thế nào?

1. **Đọc registry và tạo run ID.** Context tạo queue có suffix
   `.automation.<runId>` và Redis Set có run ID để tách lần chạy.
2. **Kết nối và lấy lock.** Harness kết nối RabbitMQ/Redis, chuẩn bị Solr client,
   lấy Redis lock theo flow và chuẩn bị queue automation. Lock này điều phối
   automation; Redis Set nghiệp vụ là phần khác, dùng chống publish trùng.
3. **Đăng ký scenario và seed Solr.** Mỗi nhóm assertion có fixture/expected ID
   riêng. Các document cùng collection được seed chung, rồi query đếm lại.
4. **Khởi động process trong Pod.** Runner upload bootstrap script, đặt ENV cho
   flow/queue/run ID và lịch chạy 5 giây một cycle. Không tạo Pod Loader mới.
5. **Bootstrap implementation thật.** Script lấy Loader qua NestJS, bọc truy vấn
   để chỉ tìm ID chứa run ID, đổi Redis cache/config key và chờ marker
   `LOADER_AUTOMATION_READY`.
6. **Nhận message và assert.** Harness kiểm schema, gán output về scenario theo
   expected ID và kiểm tra số lượng, mapping, filter, queue, Redis dedup.
7. **Quan sát thêm.** Standard suite quan sát queue chính thêm 20 giây và wrong
   queue 12 giây. Đây là kiểm tra trong cửa sổ hữu hạn, không chứng minh tuyệt
   đối rằng không bao giờ có output muộn hơn.
8. **Cleanup.** Khi còn giữ lock, context cố gắng dừng process, lưu message,
   xóa fixture/Redis Set/queue, release lock và đóng kết nối. Các lỗi được gom
   thành `AggregateError`; các nhánh setup/mất lock còn khoảng trống ở mục 8.

Ba suite được tách theo nhu cầu runtime:

| Suite | Mục đích | Vì sao tách? |
| --- | --- | --- |
| Standard | TC001–007, TC009–011, TC013: count, schema, mapping, filter, dedup… | Các scenario có thể seed trước và dùng chung process. |
| Batch/Priority | TC008: batch size, priority, tie-break và overflow | Cần override batch size bằng 5. |
| Lifecycle | TC012: idle rồi thêm nguồn hợp lệ | Cần seed bổ sung sau khi Loader đã khởi động. |

Số assertion thay đổi theo fixture/capability. Flow No-Cookie hiện đặt
`supportsTimeEligibility=false`; bốn assertion TC009 bị skip. Không dùng số
“41 fast / 48 full” trong tài liệu cũ làm kết quả mặc định của mọi flow.

Wrapper giữ logic xử lý thật nhưng có can thiệp boundary để cô lập dữ liệu và
rút ngắn chu kỳ. Kết quả này không kiểm chứng nguyên trạng toàn bộ deployment
hoặc lưu lượng production.

## 5. Builder chạy như thế nào?

1. **Bật live test.** Chỉ chạy khi `RUN_BUILDER_E2E=true`. Thiếu cờ này sẽ skip
   cả file; cảnh báo `punycode` không phải nguyên nhân skip.
2. **Tạo context và queue.** Harness tạo input/output/next-page queue có
   `_test_<runId>`, loại durable quorum. Mode mặc định là `ephemeral`; Redis
   lock dành cho adapter `existing`, không phải dependency lock bắt buộc của
   ephemeral.
3. **Tạo Pod Builder riêng.** Đọc Deployment template, dùng image ghim trong
   registry, bật Builder và tắt Crawler/Resolver; override queue sang queue của
   run. Chờ Pod/container Ready.
4. **Publish input của từng case.** Happy path kiểm schema trước khi gửi.
   Negative case dùng đường unchecked/raw để dữ liệu sai đi tới service thật.
   Publisher confirm xác nhận broker nhận message; chưa chứng minh Builder đã
   xử lý hay ACK input.
5. **Nhận và kiểm tra output.** Matcher tìm theo identity trong `sources`, sau
   đó verifier kiểm schema, mapping, nội dung request và snapshot. Một output
   của flow này chứa hai phần tử `batch`; không đồng nghĩa có hai message.
6. **Negative case có follow-up.** Sau input sai, test gửi input đúng để kiểm tra
   Builder còn xử lý được. TC007/008 kiểm thêm log validation.
7. **Lưu evidence và cleanup.** Ghi input, receipt, output, rejected output,
   diagnostics, log và `cleanup.json`; dừng/xóa Pod rồi xóa queue và đóng client.
   Cleanup trả report; hook hiện chưa biến lỗi trong report thành lỗi suite.

Queue riêng và Pod riêng giúp giảm ảnh hưởng tới workload chung. Tuy nhiên,
Builder vẫn kế thừa kết nối hạ tầng từ template; Pod mới không đồng nghĩa toàn
bộ database/Redis/RabbitMQ cũng mới.

## 6. Vì sao Builder chưa tiếp nối Loader?

Test độc lập cho phép chủ động tạo input lỗi mà Loader bình thường không sinh
ra. Nó cũng giúp phân biệt lỗi Builder với lỗi Loader và tránh phải seed Solr
cho mọi testcase Builder. Vì vậy nên giữ standalone suite.

Phần còn thiếu là kiểm tra điểm nối. Hiện hai schema riêng chưa bảo đảm cùng
một contract:

| Field | Schema output Loader No-Cookie | Schema input Builder No-Cookie |
| --- | --- | --- |
| `username` | Không bắt buộc; cho phép chuỗi rỗng | Bắt buộc, chuỗi không rỗng |
| `type`, `category` | Không khai báo/bắt buộc; cho phép field bổ sung | Bắt buộc |
| `createdBy` | Chuỗi không rỗng | Phải đúng `ThreadsSourcePostNoCookieCrawlingLoader` |

Đây là khác biệt xác minh từ source. Baseline ngày 16/09 còn ghi nhận 354/354
message Loader thiếu `type/category`; đó là evidence lịch sử, chưa được chạy
lại trong lượt viết tài liệu này. Cần chốt contract với Dev trước khi kết luận
service nào chịu trách nhiệm sửa; không thêm field vào payload chỉ để test xanh.

Hướng bổ sung được đề xuất, **chưa triển khai**:

1. **Compatibility test:** lấy payload output Loader nguyên trạng để kiểm tra
   các yêu cầu input Builder theo contract đã chốt, có ghi version/image.
2. **Integration smoke cùng flow:** seed Solr → Loader → queue nối riêng →
   Builder → kiểm tra output cuối. Consumer của harness không được consume/ACK
   mất message trên queue mà Builder đang cần nhận.

Chạy lần lượt `test:loader` rồi `test:builder` chỉ là chạy hai suite độc lập.
Muốn nối thật còn phải thống nhất queue name/prefix/vhost/arguments, ownership,
lifecycle và cách truy vết message. Không ghép auto-crisis sang No-Cookie khi
chưa xác minh contract riêng của flow đó.

## 7. Kết quả nào đã có bằng chứng?

| Kiểm tra | Kết quả | Giới hạn |
| --- | --- | --- |
| Builder live 23/09, source `564f580`, run `run-builder-mudxjkrc-ca5tez` | **6 PASS / 2 FAIL / 3 N/A / 1 DEFERRED**, khoảng 53,8 giây | Image cấu hình `1.0.45-a.5`; không kiểm tra pipeline nối Loader. |
| Cleanup của run Builder trên | `failures: []`; kiểm tra Pod trả `NotFound` | Queue cleanup thành công theo report; không thay thế test fault cleanup. |
| Loader fast 22/09, evidence tại `54d556f`, run `run-mucilybm-vefmf4` | **36 PASS / 4 SKIP**, 287,15 giây | Evidence lịch sử trước refactor thư mục; không phải full suite hay run mới tại `564f580`. |
| Builder config/fixture unit, chạy lại 23/09 tại `564f580` | **9 PASS / 1 FAIL** | Lỗi truy cập `queueName` của flow auto-crisis không tồn tại. |
| Typecheck toàn repo, chạy lại 23/09 tại workspace này | **FAIL** | TS2307 thiếu `mongodb`, kèm TS18046 ở Pusher verifier. Package và lockfile đã khai báo dependency, nhưng `npm ls mongodb --depth=0` trả empty. |

Không dùng kết quả cũ “100 unit PASS” hoặc “typecheck PASS trên máy khác” thay
cho trạng thái local hiện tại. Lượt viết tài liệu chỉ chạy typecheck và unit
config/fixture Builder; không chạy lại live suite, không cài dependency.

Chi tiết hai service defect vừa tái hiện:

- **TC007:** thiếu `username` nhưng vẫn phát output thiếu `sources[0].username`.
- **TC008:** `is_first_crawled: "true"` vẫn được đưa sang output dưới dạng chuỗi.
- Không tìm thấy log validation tương ứng trong log đã thu. Follow-up hợp lệ
  vẫn được xử lý. Hai lỗi được báo FAIL thật, không đổi thành expected failure.

Nguồn: [Builder live debug](evidence/builder-live-debug-2026-09-23.md),
[Loader pipeline debug](../../../../automation-crawler-pipeline/docs/automation/evidence/loader-threads-no-cookie-pipeline-ynmpdp-6166-2026-09-22.md),
[kiểm tra local cho tài liệu này](evidence/loader-builder-source-review-2026-09-23.md).

## 8. Những chỗ cần cải thiện

**P1:** xử lý trước khi dùng kết quả làm điều kiện nghiệm thu đáng tin cậy.
**P2:** cải thiện khả năng vận hành, mở rộng và giải thích kết quả.
“Đọc source” nghĩa là xác định đường lỗi/rủi ro, chưa cố tình tái hiện trên hạ
tầng chung. Các tiêu chí hoàn thành dưới đây là đề xuất, chưa phải thay đổi đã làm.

### B01 — Cleanup lỗi nhưng Builder suite có thể không báo lỗi đó · P1

- **Bằng chứng đọc source:** [Builder context](../../../../automation-crawler-pipeline/src/harness/builder/testContext.ts)
  gom lỗi vào `cleanupReport.failures`; `afterAll` của
  [suite](../../../../automation-crawler-pipeline/tests/builder/tc-builder-core.test.ts) chỉ await `cleanup()` và
  bỏ qua report. `runBuilderScenario()` có kiểm tra report nhưng suite không dùng.
- **Ảnh hưởng:** assertion có thể PASS dù Pod/queue chưa dọn xong. Run live vừa
  rồi cleanup thành công nên chưa tái hiện tình huống này.
- **Cần làm:** hook báo lỗi cleanup cho Vitest, lưu cả lỗi testcase và lỗi dọn.
- **Đạt khi:** giả lập lỗi xóa Pod/queue làm suite báo lỗi; các bước cleanup còn
  lại vẫn được thử và lỗi nghiệp vụ ban đầu không bị mất.

### B02 — Output thừa và dữ liệu từ case trước có thể bị bỏ sót · P1

- **Bằng chứng đọc source:** [consumer](../../../../automation-crawler-pipeline/src/infra/builder/rabbitmqConsumer.ts)
  dừng khi đủ expected count; happy path không quan sát thêm. Message không
  khớp matcher bị ACK/bỏ qua. TC001 và TC012 dùng cùng happy-path identity và
  chung queue cho cả file.
- **Ảnh hưởng:** Builder phát hai output, test lấy một rồi PASS; output còn dư
  có thể bị bỏ qua hoặc được case có cùng identity nhận nhầm.
- **Cần làm:** identity riêng từng case, lưu message không khớp thành evidence,
  kiểm tra output thừa theo case/run. Việc đổi identity cần giữ đúng contract.
- **Đạt khi:** duplicate, output trễ và output case trước đều bị phát hiện; chạy
  riêng một case và chạy cả file không dùng nhầm dữ liệu của nhau.

### B03 — Negative test chưa chứng minh đầy đủ ACK/discard · P1

- **Bằng chứng đọc source:** TC007–009 quan sát 5 giây và gửi follow-up, chưa
  kiểm input ready/unacked hoặc redelivery. TC009 gửi malformed JSON nhưng lại
  dùng happy-path identity để match output. Matcher chạy trước schema validator.
- **Ảnh hưởng:** output JSON có identity khác/thiếu `sources` có thể bị bỏ qua;
  follow-up PASS chưa đủ kết luận input lỗi đã ACK/discard.
- **Cần làm:** theo dõi mọi output trong phạm vi negative case, health và bằng
  chứng trạng thái input; log gắn với khoảng thời gian/source của case.
- **Đạt khi:** message lỗi còn treo, bị gửi lại hoặc sinh output bất kỳ đều được
  phân loại; không suy luận ACK chỉ từ queue output im lặng.

### B04 — Builder thiếu validation đầu vào · P1, đã tái hiện live

- **Bằng chứng:** TC007/008 và rejected-output artifact trong run ở mục 7.
- **Ảnh hưởng:** request thiếu dữ liệu hoặc sai kiểu được chuyển tới bước sau.
- **Cần làm:** Dev service xử lý validation theo contract; QC giữ assertion và
  chạy lại trên image sửa lỗi. Harness không tự sửa input invalid.
- **Đạt khi:** không có output lỗi, có log phù hợp, có bằng chứng discard theo
  policy, và input đúng tiếp theo vẫn xử lý được.

### L01 — Setup Loader lỗi trước khi trả context chưa có rollback đầy đủ · P1

- **Bằng chứng đọc source:** [LoaderSuiteContext.create()](../../../../automation-crawler-pipeline/src/harness/loader/suiteContext.ts)
  mở context, acquire lock và purge queue rồi mới return; không có catch cleanup
  quanh acquire/purge. Test gán `suite = await create()`, nên khi create ném lỗi,
  `afterAll` chưa có `suite` để dọn. Extra seeder được đăng ký sau khi seed thành công.
- **Ảnh hưởng:** có thể còn connection/lock hoặc dữ liệu seed một phần khi
  setup thất bại. Chưa tái hiện bằng fault injection trong lượt này.
- **Cần làm:** rollback tại factory và đăng ký ownership tài nguyên trước thao
  tác có thể tạo state một phần; cleanup từng client độc lập.
- **Đạt khi:** lỗi acquire/purge/seed giữa chừng không để sót tài nguyên của run;
  giữ được cả lỗi setup và lỗi rollback.

### L02 — Optimized Loader chưa bật heartbeat; cleanup lệ thuộc cờ lock · P1

- **Bằng chứng đọc source:** [TestLock](../../../../automation-crawler-pipeline/src/harness/testLock.ts) có TTL 600
  giây và hàm heartbeat, nhưng optimized suite/context chưa gọi hàm này.
  [Cleanup](../../../../automation-crawler-pipeline/src/harness/loader/testContext.ts) chỉ dọn state khi `isHeld=true`.
- **Ảnh hưởng:** run kéo dài có thể hết TTL mà vẫn chạy; nếu renew phát hiện
  mất owner và đổi `isHeld=false`, nhánh dọn process/data/queue bị bỏ qua.
- **Cần làm:** quản lý heartbeat trong lifecycle, dừng xử lý khi mất lock, tách
  quyền lock khỏi ownership của từng tài nguyên run. Không xóa state của run khác.
- **Đạt khi:** mô phỏng mất lock khiến run dừng có kiểm soát; tài nguyên thuộc
  run vẫn được xử lý theo ownership và khóa của owner mới được giữ nguyên.

### C01 — Contract hai đầu chưa có phép kiểm tra chung · P1

- **Bằng chứng:** so sánh schema ở mục 6 và baseline Loader lịch sử.
- **Ảnh hưởng:** fixture Builder hợp lệ không chứng minh output Loader là input
  hợp lệ; hai suite có thể PASS riêng nhưng giao tiếp thất bại.
- **Cần làm:** Dev/QC chốt field bắt buộc, default hợp lệ và phiên bản contract;
  thêm compatibility test, sau đó đề xuất integration smoke cùng flow.
- **Đạt khi:** output Loader nguyên trạng được kiểm theo contract đã thống nhất;
  field mismatch báo rõ lỗi ở đâu, không được âm thầm thêm/bỏ field.

### C02 — Regression local chưa xanh sau đồng bộ source · P1

- **Bằng chứng chạy local:** thiếu dependency `mongodb`; unit
  [config-fixtures.test.ts](../../../../automation-crawler-pipeline/tests/unit/builder/config-fixtures.test.ts)
  truy cập key auto-crisis không được khai báo trong Loader registry hiện tại.
- **Ảnh hưởng:** typecheck và unit gate có thể đỏ dù Builder live chạy được.
- **Cần làm:** đồng bộ dependency theo lockfile; thống nhất flow còn hỗ trợ và
  sửa config test theo quyết định đó. Không tự thêm flow không tồn tại để test PASS.
- **Đạt khi:** typecheck chạy lại và config test PASS; sau đó mới xác minh full
  unit suite trên cùng workspace/commit. Chưa kết luận TS18046 hết trước khi chạy lại.

### B05 — Pod Ready chưa đồng nghĩa Builder consumer đã sẵn sàng · P2

- **Bằng chứng:** runner chỉ kiểm trạng thái Pod/container và khoảng ổn định.
  Run debug báo Ready khoảng 16:58:11; log consumer bắt đầu khoảng 16:58:45,
  case đầu mất 34,2 giây. Đây là chênh lệch readiness đã quan sát, không phải
  bằng chứng service mất message.
- **Cần làm:** chờ consumer gắn đúng queue của run hoặc marker service phù hợp;
  ghi duration setup và processing riêng. Loader cũng cần ngân sách timeout
  bao phủ startup + consume + quiet-window, không chỉ riêng startup.
- **Đạt khi:** lỗi consumer chưa attach được báo ở setup; thời gian khởi động
  không bị hiểu nhầm là thời gian xử lý nghiệp vụ.

### C03 — Image, coverage và tên assertion cần phản ánh đúng phạm vi · P2

- Builder [registry](../../../../automation-crawler-pipeline/src/config/builder/registry.ts) ghim `1.0.45-a.5` và
  runner ghi đè image template. Cần lựa chọn rõ “baseline” hoặc “bản deploy”,
  lưu image/digest thực tế trong report để biết đang kiểm bản nào.
- TC005 có tên giữ correlation nhưng chỉ assert correlation ở publish input;
  output của run live không có `correlationId`. Cần đổi mô tả cho đúng, hoặc thêm
  assertion passthrough nếu đó là yêu cầu đã chốt.
- Loader `wrong_language` đã bỏ khỏi negative matrix theo compiled code; time
  eligibility đang tắt theo capability. Cần ghi rõ đây là phạm vi quan sát và
  xác nhận yêu cầu với BA/Dev, không lấy implementation làm tiêu chuẩn duy nhất.
- Cần tách test có assertion thật với test chỉ log, và lưu version fixture/
  schema/capability cùng report. Đạt khi người đọc không nhầm SKIP/N/A/DEFERRED
  với PASS và không suy rộng kết quả một flow sang toàn bộ platform.

### C04 — Chia sẻ framework mới ở mức từng phần · P2

- **Bằng chứng đọc source:** context, consumer và runner vẫn khác interface;
  `TestLock` của Loader và `OwnedRedisLock` dùng cho Builder vẫn là hai lớp với
  logic tương tự. Loader queue cleanup chỉ kiểm dấu `.automation.run-`, trong
  khi Builder kiểm suffix run ID cụ thể; Loader purge chưa có guard tương ứng.
- **Cần làm:** dùng chung các primitive đã ổn định: ownership, error stage,
  diagnostics, artifact và lock. Queue mutation cần đối chiếu đúng run hiện tại.
  Giữ adapter riêng cho cách start process/Pod và contract nghiệp vụ.
- **Đạt khi:** truyền queue của run khác bị từ chối; shared API có cùng ý nghĩa
  lỗi/cleanup, mà không phải ép mọi service dùng bootstrap giống Loader.

## 9. Chạy và đọc kết quả

Các lệnh sau dùng trên macOS/Linux, tại root repository. Chuẩn bị dependency
theo lockfile, `.env` và kubeconfig đúng môi trường testing trước khi chạy live.
Không in nội dung `.env`/credential ra log.

```bash
# Kiểm tra local, không khởi động service
npm run typecheck
npx vitest run tests/unit/builder/config-fixtures.test.ts --reporter=dot

# Loader: chạy trực tiếp live theo ACTIVE_PLATFORM_KEY
npm run test:loader:fast
npm run test:loader:full

# Builder: phải bật cờ live
RUN_BUILDER_E2E=true BUILDER_RUNNER_MODE=ephemeral npm run test:builder

# Chạy riêng happy path để debug startup/output
RUN_BUILDER_E2E=true BUILDER_RUNNER_MODE=ephemeral npm run test:builder -- -t TC_BUILDER_001
```

Chạy riêng một case sẽ lọc các case khác; kết quả đó không thay thế full suite.
Với PowerShell, đặt `$env:RUN_BUILDER_E2E = "true"` và
`$env:BUILDER_RUNNER_MODE = "ephemeral"` trước `npm run test:builder`.
Adapter `test:builder:existing` có patch/scale Deployment; không dùng như cách
khắc phục SKIP trên workload shared.

| Dấu hiệu | Cách hiểu / kiểm tra tiếp |
| --- | --- |
| Builder có 12 skipped, không setup error | Kiểm tra `RUN_BUILDER_E2E` có đúng chuỗi `true` trong môi trường chạy. |
| Suite failed ở `beforeAll`, case bị skipped | Setup đã lỗi; đọc lỗi gốc, không chỉ nhìn số skipped. |
| `punycode` deprecation warning | Run live đã đi tiếp qua warning này; không phải nguyên nhân 12 skipped. |
| `connect EPERM` | Run trong sandbox trước đây bị chặn mạng; phân biệt quyền thực thi với lỗi broker/service. |
| Pod Ready nhưng chưa nhận output | Kiểm consumer attach, queue/vhost/prefix và log startup. |
| TC007/008 FAIL như run ngày 23/09 | Đọc rejected-output artifact; là validation defect đã tái hiện. |
| Typecheck báo thiếu `mongodb` | Kiểm dependency local của repo sau merge Pusher, không suy ra Builder live bị hỏng. |

Loader lưu `loader_test_report.md`, log/message theo run trong `artifacts/loader/`.
Builder lưu `builder_test_report.md` và thư mục `artifacts/builder/<runId>/`.
Report tên cố định có thể bị ghi đè bởi lần chạy sau; nên lưu snapshot theo run
khi dùng để bàn giao lỗi. Trong lượt này có thể xem
[report Builder](../../../../automation-crawler-pipeline/builder_test_report.md) và
[cleanup của run live](../../../../automation-crawler-pipeline/artifacts/builder/run-builder-mudxjkrc-ca5tez/cleanup.json).

## 10. Thứ tự cải thiện được đề xuất

| Bước | Việc làm | Người phụ trách phù hợp | Kết quả cần đạt |
| --- | --- | --- | --- |
| 1 | C02: dependency local và unit registry | Dev automation/QC | Chạy lại typecheck, config test rồi full unit trên cùng baseline. |
| 2 | B01–03, L01–02: độ tin cậy của kết quả và cleanup | Dev automation/QC | Các lỗi giả lập lifecycle, duplicate, negative output đều bị phát hiện. |
| 3 | B04 và C01: validation, contract | Dev service + QC; BA khi cần chốt expected | Image sửa lỗi được xác minh; output/input có compatibility evidence. |
| 4 | B05, C03–04; đề xuất integration smoke | Dev automation/QC | Readiness đúng nghĩa, report truy vết được image/run, primitive chung ổn định. |

Không cần chờ full pipeline mới sửa các lỗi framework ở bước 1–2. Integration
smoke là đề xuất tiếp theo, chưa được triển khai trong tài liệu này.

## 11. Gợi ý trình bày trong 5 phút

1. **1 phút — Mục tiêu:** Loader chọn nguồn; Builder dựng request. Automation
   điều khiển service thật và hạ tầng testing, có dữ liệu riêng theo run.
2. **1 phút — Hai luồng:** dùng hình ở mục 2, chỉ rõ chúng đang chạy độc lập;
   một bên start process, một bên tạo Pod tạm.
3. **1 phút — Bằng chứng:** Builder chạy được, còn hai validation defect;
   Loader fast có evidence lịch sử, không khẳng định full suite mới đã PASS.
4. **1 phút — Rủi ro chính:** cleanup bị bỏ qua, output thừa, setup/lock và
   contract chưa nối. Nói rõ lỗi live khác với rủi ro đọc source.
5. **1 phút — Việc tiếp theo:** làm kết quả test đáng tin cậy, thống nhất
   contract, rồi bổ sung smoke nối hai service khi triển khai bước tiếp theo.

## 12. Nguồn tham chiếu và tình trạng bàn giao

- [Baseline Builder 16/09](builder-layer2-baseline.md): chỉ dùng làm lịch sử.
- [Traceability Builder](builder-traceability.md): case nào đã triển khai/N/A/Deferred.
- [Known defects](builder-known-defects.md): hai validation defect và cách tái hiện.
- [Evidence refactor thư mục](../../../../automation-crawler-pipeline/docs/automation/evidence/repository-scope-folder-refactor-2026-09-23.md).
- [Biên bản kiến trúc](../../../../automation-crawler-pipeline/docs/automation/evidence/architecture-meeting-2026-09-18.md): hướng thảo luận,
  không coi mọi đề xuất là quyết định đã được duyệt.

Lượt này cập nhật tài liệu và chạy kiểm tra local nêu ở mục 7; không sửa logic,
không chạy lại live hoặc thay đổi Deployment. Các khuyến nghị ở mục 8 còn là
công việc cần làm. Bản phân tích và evidence của việc rà soát được lưu trong
`YNM-testing/qa/analysis/automation-crawler-pipeline/`. Các link source và evidence
live trỏ về repo `automation-crawler-pipeline` nằm cùng thư mục cha; cần giữ bố
cục hai repo này để mở link tương đối. Chưa commit/push.

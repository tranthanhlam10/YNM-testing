# Traceability Builder standalone

Nguồn testcase: sheet `Test case - Builder` trong `Test case - [Loader - Builder].xlsx`.
Flow được chọn: `threads-source-post-no-cookie`.

Cập nhật 23/09/2026, source `564f580`: run ephemeral
`run-builder-mudxjkrc-ca5tez` có 6 PASS / 2 FAIL / 3 N/A / 1 DEFERRED;
cleanup report không có lỗi, Pod đã xóa. TC007/008 vẫn FAIL validation.
[Evidence live](evidence/builder-live-debug-2026-09-23.md) và
[phân tích source dễ đọc](LOADER_BUILDER_SOURCE_REVIEW.md).
PASS trong bảng là kết quả các assertion đã triển khai, không chứng minh mọi
yêu cầu ACK/discard, correlation passthrough hoặc pipeline integration.

Bug handoff cho service: [builder-known-defects.md](builder-known-defects.md).

Suite hỗ trợ hai adapter nhưng workload `ynm-cl-tr-source-post-no-cookie-service-testing` là tài nguyên dùng chung với tester/flow khác. Vì vậy lựa chọn an toàn mặc định là Pod ephemeral; không patch/scale Deployment dùng chung. Adapter `existing` chỉ giữ cho môi trường đã cấp quyền exclusive rõ ràng và bị chặn nếu chưa đặt `BUILDER_ALLOW_SHARED_WORKLOAD_MUTATION=true`. Harness publish/consume tên runtime có prefix `testing.`; ENV trong Pod giữ tên base không prefix vì RabbitService tự thêm `testing.` khi `NODE_ENV=testing`. Queue được khai báo durable quorum không có `x-expires`, vì Builder service thực tế yêu cầu `x-queue-type=quorum` nhưng không truyền TTL; cleanup explicit theo run ID. Chỉ chạy E2E khi đã có kết nối RabbitMQ/Kubernetes an toàn.

| Excel case | Automated test | Phạm vi | Trạng thái |
| --- | --- | --- | --- |
| TC_BUILDER_001 | `tests/builder/tc-builder-core.test.ts` | Hai request No-Cookie, form body, header, friendly name và document ID | Implemented — PASS live |
| TC_BUILDER_002 | `it.skip` trong suite Builder | Workload không hỗ trợ Cookie switching/API-WEB | N/A |
| TC_BUILDER_003 | `tests/builder/tc-builder-core.test.ts` | Output schema và số phần tử `batch` theo capability | Implemented — PASS live |
| TC_BUILDER_004 | `tests/builder/tc-builder-core.test.ts` | Passthrough source field và GraphQL `userID` | Implemented — PASS live |
| TC_BUILDER_005 | `tests/builder/tc-builder-core.test.ts` | Input/output queue, routing key và publish correlation | Implemented — PASS live |
| TC_BUILDER_006 | `it.skip` trong suite Builder | Paging bị tắt, Builder không dùng `next_cursor` ở flow này | N/A |
| TC_BUILDER_007 | Test thường trong suite Builder | Thiếu `username`: không output lỗi, có log và xử lý input hợp lệ kế tiếp; chưa quan sát trực tiếp ACK/discard | FAIL live 23/09 — vẫn sinh output thiếu field; không dùng `it.fails` |
| TC_BUILDER_008 | Test thường trong suite Builder | `is_first_crawled` sai kiểu: không output lỗi, có log và xử lý input hợp lệ kế tiếp; chưa quan sát trực tiếp ACK/discard | FAIL live 23/09 — vẫn passthrough chuỗi; không dùng `it.fails` |
| TC_BUILDER_009 | `tests/builder/tc-builder-core.test.ts` | Malformed JSON có log transform, không output khớp matcher trong cửa sổ kiểm tra và xử lý input hợp lệ tiếp theo | Implemented — PASS live; chưa đủ chứng minh đầy đủ ACK/discard |
| TC_BUILDER_010 | `it.skip` trong suite Builder | Fault injection outage/recovery RabbitMQ | Deferred — web UI chưa có API bật/tắt được cấp phép |
| TC_BUILDER_011 | `it.skip` trong suite Builder | Workload không phục vụ flow keyword/hashtag | N/A |
| TC_BUILDER_012 | `tests/builder/tc-builder-core.test.ts` | Snapshot output ổn định theo baseline image `1.0.45-a.5` | Implemented — PASS live |

Các case `Core automated` không dùng mock Builder; chỉ dependency hạ tầng của harness được khởi tạo khi bật cờ E2E. Case N/A không thuộc capability của workload; case Deferred không được tính là pass.

Payload runtime từ image `1.0.45-a.5` dùng trường `batch` (không phải `reqOptions`) và Builder bổ sung các field vận hành động trong `sources` như `retries`, `delay_time_rules`, `from_date`, `to_date`. TC_BUILDER_012 chỉ snapshot các field ổn định và toàn bộ `batch`, không khóa timestamp do service tự sinh.

Chế độ `existing` có Redis lock `automation:lock:builder-threads-source-post-no-cookie`, nhưng lock này chỉ bảo vệ các run automation và không chứng minh tester/flow bên ngoài đã dừng. Nếu môi trường cấp exclusive và cho phép dùng adapter này, setup/testcase lỗi vẫn cố gắng scale Deployment về `0` và khôi phục ENV ban đầu; nếu rollback thất bại phải dừng và xử lý thủ công trước run tiếp theo.

Field có trong Loader nhưng Builder bỏ qua, hoặc Builder yêu cầu nhưng Loader không phát, được xem là bug contract cần bắt. Harness không tự thêm/bỏ field để làm testcase pass.

## Thành phần dùng chung với Loader

Builder dùng lại các primitive hạ tầng đã chuẩn hóa trong Loader mà không thay
đổi contract của service Builder:

- `OwnedRedisLock` cung cấp owner-token, release an toàn và heartbeat TTL;
  `BuilderRunLock` chỉ giữ adapter cho key/TTL của Deployment cố định.
- `BuilderTestContext` bật heartbeat sau khi acquire lock và dừng heartbeat
  trước cleanup/release, tránh lock hết hạn giữa run dài.
- Reporter dùng chung các hàm chuẩn hóa lỗi và escape ô Markdown; phân loại
  riêng `KNOWN DEFECT`, `N/A` và `DEFERRED` của Builder vẫn được giữ nguyên.
- `retryAsync` là primitive retry có phân loại dành cho thao tác hạ tầng; chưa
  tự động retry assertion nghiệp vụ hoặc thay đổi số lần publish của Builder.

Lifecycle K8s của Builder vẫn giữ adapter riêng (`BuilderRunner` cho Pod
ephemeral và `ExistingBuilderRunner` cho Deployment có sẵn), vì hai chế độ này
không có bootstrap script/marker giống Loader. Do đó refactor chỉ chia sẻ
runtime/diagnostic/lock/report primitive, không can thiệp image hay source
service Builder.

Mỗi lần chạy ghi `builder_test_report.md`. Output malformed hoặc sai schema được
lưu riêng theo prefix case ID/phase trong `artifacts/builder/<runId>/`; reporter tách
pass, fail, N/A, deferred Layer 3 và lỗi suite/hook/runner. Lỗi input validation
được báo FAIL trực tiếp để không che khuất defect của service.

Contract negative đã ghi nhận không có DLQ: input không hợp lệ phải được
ACK/discard, ghi WARN/ERROR và không publish output rác. Đây là kỳ vọng;
assertion hiện tại chưa trực tiếp quan sát toàn bộ trạng thái ACK/discard.
Baseline trước đây là 6 pass, 2 known defect, 3 N/A và 1 deferred Layer 3.
TC_BUILDER_007/008 hiện chạy như test bình thường; nếu image còn lỗi schema thì
report phải hiển thị FAIL và suite kết thúc với exit code khác 0.

## Đồng bộ với Loader trong Pod pipeline — source ngày 23/09/2026

Loader `threads-source-post-no-cookie` hiện chạy process automation trong Pod
pipeline theo pattern `^ynmpdp-6166-tr-hashtag-keyword-testing-ynm-crawler-empty-`,
module dưới `/app/services/crawling-loader`. Registry hiện tại không khai báo
flow `threads-source-post-auto-crisis-no-cookie`; unit test Builder vẫn tham
chiếu key này và đang FAIL. File schema auto-crisis còn trên đĩa không có nghĩa
flow đó đang được đăng ký hoặc có runtime đã xác minh.

Loader và Builder hiện có cùng flow No-Cookie và base queue nguồn, nhưng queue
automation vẫn được tạo riêng bởi từng context. Builder publish fixture riêng;
chưa có orchestrator nối Loader output sang Builder input. Không thể coi chạy
hai suite liên tiếp là integration.

Schema Builder yêu cầu `username`, `type`, `category`; schema Loader chưa bảo
đảm các field đó theo cùng yêu cầu. Cần chốt contract và thêm compatibility test
trước khi nghiệm thu điểm nối. Integration smoke chỉ là đề xuất; không nối chéo
auto-crisis với No-Cookie hoặc tự thêm/bỏ field để PASS.

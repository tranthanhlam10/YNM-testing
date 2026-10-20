# Evidence — Viết lại tài liệu phân tích Loader và Builder

- Ngày: 23/09/2026, Asia/Ho_Chi_Minh.
- Branch: `feature/builder-testcases`; HEAD source: `564f580`.
- Trước task: `WORKING_STATE.md` đã modified từ lượt Builder live debug;
  giữ nguyên evidence đó. File live-debug mới và artifacts nằm trong đường dẫn
  bị ignore. Không đọc/in credential để viết tài liệu.
- Phạm vi: giải thích source, đối chiếu evidence, chỉ ra cải thiện; chỉ sửa
  Markdown, không sửa logic/service/dependency hoặc chạy lại live.

## Nguồn đã đối chiếu

- Registry Loader/Builder; context và suite của hai scope; bootstrap Loader;
  runner process/Pod; lock; RabbitMQ consumer/publisher; schema và fixtures.
- `tests/loader/suites/`, `tests/builder/tc-builder-core.test.ts`, unit Builder
  config/fixture, package scripts.
- Evidence Loader 22/09 (source `54d556f`, fast 36 PASS / 4 SKIP) và Builder
  live 23/09 (source `564f580`, 6 PASS / 2 FAIL / 3 N/A / 1 DEFERRED).
- Artifact Builder `run-builder-mudxjkrc-ca5tez`: log, schema rejection và
  `cleanup.json` có `failures: []`. Không thay thế run mới hoặc live full Loader.
- `.gitignore` có `/docs/`; file tài liệu mới chưa tự xuất hiện trong diff tracked.

## Kiểm tra mới trong task này

| Command | Kết quả |
| --- | --- |
| `npm run typecheck` | FAIL: TS2307 không tìm thấy `mongodb` trong Mongo/Pusher modules và test; kèm TS18046 ở `src/infra/pusher/mongoVerifier.ts` dòng 47/54. |
| `npm ls mongodb --depth=0` | `(empty)`; `package.json` và lockfile có khai báo dependency. Chưa cài lại, chưa kết luận TS18046 có còn sau khi đồng bộ dependency. |
| `./node_modules/.bin/vitest run tests/unit/builder/config-fixtures.test.ts --reporter=dot` | 9 PASS / 1 FAIL. `platformRegistry["threads-source-post-auto-crisis-no-cookie"]` trả undefined; truy cập `queueName` tại dòng 95 gây TypeError. |

Các kiểm tra trên là local, không có setup/publish/service/cleanup live mới.
Failure unit là config/assertion setup cục bộ; không suy ra Builder service chết.
Kết quả full unit 125 PASS / 1 FAIL trong evidence refactor là lịch sử trên môi
trường trước, không được dùng làm kết quả mới của task này.

Kiểm tra tài liệu sau khi viết: `git diff --check` PASS. Bộ kiểm tra local link
và code fence trên tài liệu chính, evidence này và ba tài liệu Builder xác nhận
41 link nội bộ có đích tồn tại, không có code fence thiếu đóng. Link README tới
tài liệu chính đã được đối chiếu. Không dùng các kiểm tra Markdown này để suy
ra test nghiệp vụ PASS.

## Các kết luận và giới hạn

- Builder chạy được khi bật cờ live; TC007/008 là defect đã tái hiện, không
  được chuyển thành PASS/expected failure.
- Rủi ro B01–03, L01–02, C04 trong tài liệu được xác định từ đường code; không
  chạy fault injection để chứng minh trên hạ tầng shared.
- Khác biệt schema Loader/Builder được xác minh trực tiếp; con số 354 Loader
  messages là ghi nhận trong baseline 16/09, chưa tái kiểm artifact tại đây.
- Pod Ready đến trước consumer start trong run debug là quan sát thời gian;
  chưa suy luận mất message hay throughput của service từ đó.
- Tài liệu chỉ đề xuất compatibility/integration, chưa triển khai hoặc mở scope
  live ngoài standalone.

## Artifact và bàn giao

- Tài liệu chính: [LOADER_BUILDER_SOURCE_REVIEW.md](../LOADER_BUILDER_SOURCE_REVIEW.md).
- Đồng bộ README, Builder traceability/known-defects và lời dẫn baseline;
  cập nhật `WORKING_STATE.md`, `DECISIONS.md` và evidence này.
- Ngày 24/09/2026, theo yêu cầu người dùng, tài liệu phân tích và evidence này
  đã chuyển từ repo automation sang `YNM-testing/qa/analysis/automation-crawler-pipeline/`.
  Evidence test bên trên vẫn thuộc ngày 23/09; việc chuyển file không chạy lại test.
  Chưa commit/push hoặc stage.
- Next action: xử lý dependency/config unit, sau đó cải thiện cleanup/isolation;
  các khuyến nghị chưa được thực hiện trong task tài liệu.

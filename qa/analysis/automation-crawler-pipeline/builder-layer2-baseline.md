# Baseline Builder Layer 2

Ngày xác minh: 16/09/2026 (Asia/Ho_Chi_Minh)

Tài liệu này giữ baseline lịch sử. Trạng thái mới xem
[Builder live debug 23/09](evidence/builder-live-debug-2026-09-23.md)
và [phân tích Loader/Builder](LOADER_BUILDER_SOURCE_REVIEW.md);
không dùng các câu “chưa chạy lại live” bên dưới làm kết luận cho source hiện tại.

## Phạm vi và trạng thái repo

| Hạng mục | Evidence | Kết quả |
| --- | --- | --- |
| Branch | `feature/builder-testcases` | Đúng branch dự kiến |
| HEAD | `3a35410 test(builder): report input validation defects as real failures` | HEAD đi trước `origin/feature/builder-testcases` một commit |
| Working tree | `README_ALLURE.md`, `README_HEAD.md` là untracked | Giữ nguyên, không sửa/discard |
| Hướng dẫn repo | Không tìm thấy `AGENTS.md` trong repo | Không có hướng dẫn bổ sung |
| Service Builder | Không có source service trong repo automation | Chỉ đọc image/Deployment khi cần; không sửa/build/push service |
| Workload ownership | Người dùng xác nhận Pod/Deployment Builder dùng chung với tester/flow khác | Không patch/scale/restart mặc định; ưu tiên Pod ephemeral |

## Kết quả kiểm tra trước refactor

| Kiểm tra | Command / evidence | Kết quả |
| --- | --- | --- |
| Type-check | `npm run typecheck` | PASS |
| Unit framework | `npx vitest run tests/unit --reporter=default` | 11 file, 88 test PASS |
| Unit trong sandbox | Lần chạy đầu | Bị Windows `spawn EPERM` khi Vite khởi động esbuild; chạy lại ngoài sandbox thì PASS |
| Builder live historical artifact | `artifacts/builder/run-builder-mu3s5iz5-jseyo9` | 6 PASS / 2 FAIL / 3 N/A / 1 DEFERRED; cleanup failures = 0 |
| Builder defect evidence | `tc-builder-007/008-invalid.rejected-output.json`, `builder.log` | Service vẫn phát output sai schema và thiếu log validation tương ứng |
| Correlation evidence | `tc-builder-001.output.json` | Output metadata không có `correlationId`; chưa được phép suy luận service giữ correlation |

Artifact trên là evidence lịch sử của image `1.0.45-a.5`, không thay thế một run sau refactor.

## Bảng baseline trước refactor

| Yêu cầu | Implementation hiện tại | Evidence | Gap / quyết định |
| --- | --- | --- | --- |
| Queue cô lập theo run | `buildBuilderRunQueues`, `assertOwnedBuilderQueue`, queue quorum durable | `run.json`, publish receipt | Giữ nguyên; cần tiếp tục bảo vệ cleanup theo ownership |
| Role Builder cô lập | `buildBuilderRoleEnv` đặt Builder=true, Crawler/Resolver=false | Deployment template read-only; runner override trong manifest/patch | Không mặc định role template hiện tại là trạng thái test; chỉ coi override của runner là contract |
| Runner ephemeral | `BuilderRunner` tạo Pod có labels/UID ownership | Unit `builder-runner.test.ts` | Giữ adapter riêng |
| Runner Deployment | `ExistingBuilderRunner` patch/scale/restore Deployment | Historical `runnerMode=existing`, unit lifecycle tests | Startup fail sau patch có thể để sót Deployment mutation nếu chưa attach được Pod; adapter này không được dùng với workload shared |
| Runtime interface | Loader có `ServiceProcessRunner`; Builder có `BuilderRunnerPort` riêng | `src/serviceRuntime.ts`, `src/harness/builder/testContext.ts` | Hai interface chưa thống nhất đầy đủ `start/waitReady/assertHealthy/readLog/stop` và runtime handle |
| Ownership handle | Ephemeral kiểm tra component/run/managed labels; existing kiểm tra name/namespace/run label/UID | `assertOwnedBuilderPod`, `assertExistingBuilderPod` | Baseline thiếu runtime handle chuẩn và ownership marker nhất quán |
| Cleanup idempotent | `BuilderTestContext.cleanup` cache report; runner `stop()` có no-op trước start | Unit cleanup tests | Cần bảo đảm startup một phần vẫn được cleanup; failure cleanup không được che primary error |
| Per-test isolation | Mỗi testcase tự publish input và có artifact scope; output queue dùng chung trong một run | Builder suite và artifacts theo case | Baseline từng có fallback artifact quá rộng và matcher chưa áp dụng khi output có cùng run correlation |
| Contract Loader → Builder | Loader schema và Builder input schema riêng | 354 Loader messages artifact thực tế | 354/354 message không có `type/category`, trong khi Builder input schema bắt buộc hai field; đây là defect contract cần bắt, không tự nới schema |
| AMQP tracing | Publisher gắn correlation/header; output artifact không có correlation | `publish-receipt.json`, output metadata | Chỉ kiểm tra publish-side; không khẳng định passthrough output |
| Negative validation | TC007/008 là test thường, không dùng `it.fails` | `builder_test_report.md`, defects doc | Giữ FAIL thật; không sửa service |
| Paging | Flow registry đặt `pagination=false` | TC006 N/A | Không dùng workload này nghiệm thu paging |

## Kết quả sau refactor

- Runner mặc định là `ephemeral`; `ExistingBuilderRunner` bị chặn bằng config nếu
  chưa có cờ phê duyệt exclusive. Không patch/scale Deployment shared trong live
  regression.
- Runtime artifact ghi `runId`, service, flow, mode, namespace, Pod UID và danh
  sách tài nguyên runner sở hữu. Startup failure vẫn giữ handle để rollback.
- Consumer match theo payload của testcase ngay cả khi output có correlation cùng
  run; artifact output dùng offset của testcase hiện tại.
- Lỗi được phân loại theo stage `publish`, `service` và `assertion`; cleanup có
  report riêng và không thay thế lỗi chính.

## Phân tích độc lập testcase

- Mỗi testcase tạo input riêng và gọi publisher riêng; không đọc output do testcase trước chủ động tạo.
- Suite live hiện khởi tạo một context, một runner và một queue output cho cả file. Đây là chia sẻ runtime có chủ đích, không phải bằng chứng testcase độc lập hoàn toàn.
- Nếu testcase trước fail trước khi consume hết output, queue và `receivedMessages` có thể còn state ảnh hưởng testcase sau. Hai fixture happy-path `TC_BUILDER_001` và `TC_BUILDER_012` còn dùng cùng identity cơ sở, nên cần matcher và artifact offset chặt hơn.
- Chạy riêng một testcase vẫn tự tạo context, queue, runner và input của nó khi `RUN_BUILDER_E2E=true`; chưa chạy lại live sau baseline vì probe yêu cầu side effect trên Deployment hiện hữu bị từ chối.

## Phạm vi giữ nguyên và thay đổi

Giữ nguyên: contract nghiệp vụ đã quan sát của Builder image, fixture/snapshot, publisher confirm, queue quorum, lock Redis, phân loại N/A/Deferred và defect TC007/008.

Refactor an toàn: chuẩn hóa runtime handle/lifecycle, ownership khi startup một phần, payload matcher theo testcase và artifact theo offset; bổ sung unit regression tương ứng. Adapter `existing` bị guard vì workload shared; không dùng Redis lock như bằng chứng exclusive.

Không làm: sửa source/build/push image Builder, scale/restart workload shared, chạy fault injection RabbitMQ dùng chung, hoặc tuyên bố Loader → Builder tương thích khi chưa có evidence. TC_BUILDER_010 tiếp tục Deferred vì web UI chưa có API fault injection được cấp phép. Các service sau Builder nằm ngoài phạm vi hiện tại.

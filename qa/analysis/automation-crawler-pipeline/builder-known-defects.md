# Known defects — Builder input validation

Phạm vi: workload `ynm-cl-tr-source-post-no-cookie-service-testing`, image
`1.0.45-a.5`, flow `Threads Source Post No-Cookie`.

Trạng thái: Open — chuyển team Dev service. Repo/image service là read-only đối
với automation; không sửa service trong repo này.

## BUG-BUILDER-VALIDATION-001 — Thiếu username vẫn sinh output

- Testcase: `TC_BUILDER_007`.
- Input: payload hợp lệ về JSON nhưng thiếu field bắt buộc `username`.
- Kỳ vọng: service ghi WARN/ERROR, ACK/discard input và không publish output.
- Thực tế: service publish một message có `sources[0]` thiếu `username`;
  output không qua JSON Schema. Không tìm thấy WARN/ERROR validation gắn với
  source/field, nhưng service vẫn xử lý được input hợp lệ kế tiếp.
- Lỗi verifier: `/sources/0 must have required property 'username'`.

## BUG-BUILDER-VALIDATION-002 — Sai kiểu is_first_crawled bị passthrough

- Testcase: `TC_BUILDER_008`.
- Input: chỉ sai kiểu `is_first_crawled`, gửi chuỗi `"true"` thay vì boolean.
- Kỳ vọng: service ghi WARN/ERROR, ACK/discard input và không publish output.
- Thực tế: service passthrough chuỗi `"true"` vào output; output không qua
  JSON Schema. Không tìm thấy WARN/ERROR validation gắn với source/field,
  nhưng service vẫn xử lý được input hợp lệ kế tiếp.
- Lỗi verifier: `/sources/0/is_first_crawled must be boolean`.

## Bằng chứng và cách tái hiện

Run baseline lịch sử: `run-builder-mu0scl0f-cp8zkx`.

Đã tái hiện ngày 23/09/2026 trên branch `feature/builder-testcases`, source
`564f580`, run `run-builder-mudxjkrc-ca5tez`, mode `ephemeral`. Kết quả: 6 PASS,
2 FAIL (TC007/008), 3 N/A, 1 DEFERRED; cleanup report không có lỗi và Pod đã xóa.
Chi tiết: [Builder live debug](evidence/builder-live-debug-2026-09-23.md).

- `artifacts/builder/<runId>/tc-builder-007-invalid.rejected-output.json`
- `artifacts/builder/<runId>/tc-builder-008-invalid.rejected-output.json`
- `artifacts/builder/<runId>/builder.log`
- `builder_test_report.md`

Chạy lại trên macOS/Linux bằng Pod ephemeral:

```bash
RUN_BUILDER_E2E=true BUILDER_RUNNER_MODE=ephemeral npm run test:builder
```

TC007/008 là test bình thường, không dùng `it.fails`; nếu defect còn tồn tại
thì exit code và report phải là FAIL. Adapter `existing` patch/scale Deployment
và không phải lựa chọn mặc định cho workload dùng chung. Không biến lỗi service
thành trạng thái xanh. Xem [phân tích source Loader/Builder](LOADER_BUILDER_SOURCE_REVIEW.md)
để phân biệt hai defect này với những khoảng trống trong harness.

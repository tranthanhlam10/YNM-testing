# Evidence — Builder live debug

- Ngày: 2026-09-23 (Asia/Ho_Chi_Minh)
- Branch: `feature/builder-testcases`
- HEAD: `564f580 docs: record builder pusher branch merge`
- Runner: `ephemeral`
- Flow: `threads-source-post-no-cookie`
- Run ID: `run-builder-mudxjkrc-ca5tez`

## Command và setup

```bash
RUN_BUILDER_E2E=true BUILDER_RUNNER_MODE=ephemeral npm run test:builder
```

Lần chạy trong sandbox bị chặn trước khi tạo Pod với `connect EPERM` tới
RabbitMQ. Chạy lại cùng command với quyền kết nối hạ tầng được cấp cho lượt
debug thì kết nối RabbitMQ, Kubernetes và Builder Pod đều thành công.

## Kết quả

| Hạng mục | Kết quả |
| --- | --- |
| RabbitMQ publisher/consumer | PASS |
| Tạo Pod ephemeral | PASS |
| Pod Ready | PASS |
| Builder happy path | PASS: 6 case |
| N/A | 3 case |
| Deferred | 1 case |
| Negative validation | FAIL: TC_BUILDER_007, TC_BUILDER_008 |
| Cleanup | PASS, `failures: []` |
| Pod sau cleanup | Không còn, Kubernetes trả `NotFound` |

## Lỗi quan sát được

TC_BUILDER_007 gửi input thiếu `username`. Builder vẫn publish output thiếu
`sources[0].username`; verifier bắt lỗi schema:

```text
/sources/0 must have required property 'username'
```

TC_BUILDER_008 gửi `is_first_crawled` là chuỗi `"true"`. Builder vẫn
passthrough chuỗi này; verifier bắt lỗi schema:

```text
/sources/0/is_first_crawled must be boolean
```

Builder log không có WARN/ERROR gắn với `username` hoặc
`is_first_crawled`. Log chỉ có lỗi transform cho TC_BUILDER_009 malformed JSON,
và case đó xử lý được input hợp lệ tiếp theo.

Đây là defect của image Builder `1.0.45-a.5`, không phải lỗi kết nối hoặc
cleanup của harness.

## Artifacts

- `artifacts/builder/run-builder-mudxjkrc-ca5tez/run.json`
- `artifacts/builder/run-builder-mudxjkrc-ca5tez/builder.log`
- `artifacts/builder/run-builder-mudxjkrc-ca5tez/tc-builder-007-invalid.rejected-output.json`
- `artifacts/builder/run-builder-mudxjkrc-ca5tez/tc-builder-008-invalid.rejected-output.json`
- `artifacts/builder/run-builder-mudxjkrc-ca5tez/cleanup.json`
- `builder_test_report.md`

Không sửa source service hoặc làm thay đổi Deployment dùng chung trong lượt
debug này. Chưa chạy Loader → Builder integration.

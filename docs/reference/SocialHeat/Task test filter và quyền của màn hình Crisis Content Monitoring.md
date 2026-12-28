# Task Test Filter và Quyền Màn hình Crisis Content Monitoring

## 1. ID tham khảo

- `6849`
- `6850`

## 2. Tài khoản test phân quyền

| Quyền | Email | Mật khẩu | User ID |
| --- | --- | --- | --- |
| Full quyền | `Lam_Test_Full_Crisis_Content_Monitoring@younetgroup.com` | `Lam@12345` | — |
| Quyền PIC | `Lam_Test_PIC_Crisis_Content_Monitoring@younetgroup.com` | `Lam@12345` | `6862` |
| Không có quyền | `Lam_Test_No_Crisis_Content_Monitoring@younetgroup.com` | `Lam@12345` | `6863` |

## 3. Access Token (đã redact JWT hết hạn)

- Account **Không có quyền** (`userId: 6863`): `<JWT_ACCESS_TOKEN_NO_PERMISSION_REDACTED>`
- Account **Quyền PIC** (`userId: 6862`): `<JWT_ACCESS_TOKEN_PIC_REDACTED>`

## 4. Ghi chú lệnh Git commit liên quan

```bash
git commit -m "$(cat <<'EOF'
feat(ynm-qc-jira-bugs): hỗ trợ log bug từ chat và exploratory không cần test case
Chuẩn hóa một template/label taxonomy, thêm input tối thiểu cho tester, default selection ready.
EOF
)"
```

# Script Migration QU (Identity Qualification — Dead Accounts & Agency Seeding)

Tổng hợp logic của 3 cronjob migration cho luồng Identity Qualification (QU).

---

## 1. Script 1 — Tài khoản chết → Solr `identity` + Redis `identity`

- **CronJob:** `https://k8s.ynm.local/#/cronjob/sl-testing/data-migrate-iq-dead-accounts-testing?namespace=sl-testing`
- **Nguồn CSV:** `facebook_identities.csv` + `tiktok_identities.csv`
- **Mapping cột:**
  - `identity_id` → `id` của identity cần update (tìm trong Solr và Redis)
  - `is_alive` (`True`/`False`) → chọn nhánh xử lý bên dưới
  - `verified_at`, `last_dead_detected_date`: không dùng

### Nhánh `is_alive = False`

- **Solr:**
  - `is_alive = false`
  - `qualified_status = 2`
  - `unqualified_criterion_codes`: thêm `DEAD_ACCOUNT` (giữ các code đang có, `add-distinct`)
  - `last_dead_detected_date = now()`
  - `last_qualified_checked_date = now()`
- **Redis:**
  - `is_alive = false`
  - `qualified_status = 2`
  - `last_dead_detected_date = now()`
  - `last_qualified_checked_date = now()`
  - `unqualified_criterion_codes`: chép nguyên giá trị của Solr sau khi update

### Nhánh `is_alive = True`

- **Solr:**
  - `is_alive = true`
  - `last_qualified_checked_date = now()`
  - `qualified_status`, `unqualified_criterion_codes`, `last_dead_detected_date`: giữ nguyên, không update
- **Redis:**
  - `is_alive = true`
  - `last_qualified_checked_date = now()`
  - `unqualified_criterion_codes`: chép nguyên giá trị của Solr (nếu Solr không có code → xóa field này khỏi Redis)
  - `qualified_status`, `last_dead_detected_date`: giữ nguyên, không update

---

## 2. Script 2 — Agency Seeding → Solr `identity` + Redis `identity`

- **CronJob:** `https://k8s.ynm.local/#/cronjob/sl-testing/data-migrate-iq-agency-identity-testing?namespace=sl-testing`
- **Nguồn CSV:** `agency_seeding.csv`
- **Mapping cột:**
  - `ID` → `id` của identity cần update (tìm trong Solr và Redis)
  - `Platform ID`: không dùng ở script này (dùng ở Script 3)

### Cập nhật

- **Solr:**
  - `qualified_status = 2`
  - `unqualified_criterion_codes`: thêm `AGENCY_SEEDING` (giữ các code đang có, `add-distinct`)
  - `last_qualified_checked_date = now()`
  - `is_alive`, `last_dead_detected_date`: giữ nguyên, không update
- **Redis:**
  - `qualified_status = 2`
  - `last_qualified_checked_date = now()`
  - `unqualified_criterion_codes`: chép nguyên giá trị của Solr sau khi update
  - `is_alive`, `last_dead_detected_date`: giữ nguyên, không update

---

## 3. Script 3 — Agency Seeding → ClickHouse `socialheat.user_violation_history`

- **CronJob:** `https://k8s.ynm.local/#/cronjob/sl-testing/data-migrate-iq-agency-clickhouse-testing?namespace=sl-testing`
- **Nguồn CSV:** `agency_seeding.csv`
- **Quy tắc insert:**
  - Mỗi ID insert 1 dòng (ID trùng trong file chỉ insert 1 lần):
    - `log_id` = UUID v4 (sinh mới)
    - `identity_id` = cột `ID`
    - `platform_id` = cột `Platform ID`
    - `criterion_code` = `AGENCY_SEEDING`
    - `verdict` = `Unqualified`
    - `marked_by` = `SYSTEM`
    - `penalty_point` = `100`
    - `marked_at` = `now()`
  - ID đã có dòng `AGENCY_SEEDING` trong bảng → bỏ qua (chạy lại không bị trùng dòng).
  - Script 3 không đọc hay ghi Solr/Redis.

---

## 4. Quy tắc đồng bộ Solr ↔ Redis (Script 1 & 2)

| Trạng thái | Hành vi xử lý |
| --- | --- |
| Có ở Solr, có ở Redis | Update Solr. Redis đọc JSON hiện tại, chỉ ghi đè các field liệt kê ở trên, các field khác giữ nguyên. |
| Có ở Solr, không có ở Redis | Update Solr, sau đó tạo key Redis mới từ document Solr sau khi update (gồm 19 field bên dưới). |
| Không có ở Solr, có ở Redis | Bỏ qua, ghi log. |
| Không có ở Solr, không có ở Redis | Bỏ qua, ghi log. |

### Danh sách 19 field khi tạo mới key Redis từ Solr

- **5 field qualified:** `qualified_status`, `is_alive`, `last_dead_detected_date`, `last_qualified_checked_date`, `unqualified_criterion_codes`
- **14 field lấy từ Solr:** `fullname`, `gender`, `birthday_year`, `fb_user_type`, `id_city`, `phone`, `job_level`, `education_level`, `commercial_rate`, `category`, `created_date`, `subscriber_count`, `country_code`, `identity_join_date`
- **Lưu ý:**
  - Chỉ bỏ field `null` / rỗng; Solr có giá trị là lấy, kể cả `0` hoặc `false` (ví dụ `gender = 0`).
  - Solr không có `is_alive` → Redis đặt `is_alive = true` (đúng default của Solr).
  - `unqualified_criterion_codes` ở Redis luôn giống hệt Solr.
  - `now()` là thời điểm chạy script (không lấy ngày trong CSV); mọi dòng trong cùng 1 lần chạy dùng chung 1 giá trị nên Solr và Redis có cùng mốc giờ.

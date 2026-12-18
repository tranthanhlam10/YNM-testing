Dạ đây là thông tin phần migration.

1) Script 1 – Tài khoản chết → Solr identity + Redis identity
Job: https://k8s.ynm.local/#/cronjob/sl-testing/data-migrate-iq-dead-accounts-testing?namespace=sl-testing
Nguồn: facebook_identities.csv + tiktok_identities.csv
• Cột identity_id → id của identity cần update (tìm trong Solr và Redis)
• Cột is_alive (True/False) → chọn nhánh xử lý bên dưới
• Cột verified_at, last_dead_detected_date: không dùng
- is_alive = False:
Solr:
    • is_alive = false
    • qualified_status = 2
    • unqualified_criterion_codes: thêm DEAD_ACCOUNT (giữ các code đang có, add-distinct)
    • last_dead_detected_date = now()
    • last_qualified_checked_date = now()
Redis:
    • is_alive = false
    • qualified_status = 2
    • last_dead_detected_date = now()
    • last_qualified_checked_date = now()
    • unqualified_criterion_codes = chép nguyên giá trị của Solr sau khi update
- is_alive = True:
Solr:
    • is_alive = true
    • last_qualified_checked_date = now()
    • qualified_status, unqualified_criterion_codes, last_dead_detected_date: giữ nguyên, không update
Redis:
    • is_alive = true
    • last_qualified_checked_date = now()
    • unqualified_criterion_codes = chép nguyên giá trị của Solr (Solr không có code → xoá field này khỏi Redis)
    • qualified_status, last_dead_detected_date: giữ nguyên, không update

2) Script 2 – Agency seeding → Solr identity + Redis identity
Job: https://k8s.ynm.local/#/cronjob/sl-testing/data-migrate-iq-agency-identity-testing?namespace=sl-testing
Nguồn: agency_seeding.csv
• Cột ID → id của identity cần update (tìm trong Solr và Redis)
• Cột Platform ID: không dùng ở script này (dùng ở Script 3)
Solr:
    • qualified_status = 2
    • unqualified_criterion_codes: thêm AGENCY_SEEDING (giữ các code đang có, add-distinct)
    • last_qualified_checked_date = now()
    • is_alive, last_dead_detected_date: giữ nguyên, không update
Redis:
    • qualified_status = 2
    • last_qualified_checked_date = now()
    • unqualified_criterion_codes = chép nguyên giá trị của Solr sau khi update
    • is_alive, last_dead_detected_date: giữ nguyên, không update

3) Script 3 – Agency seeding → ClickHouse socialheat.user_violation_history
Script: https://k8s.ynm.local/#/cronjob/sl-testing/data-migrate-iq-agency-clickhouse-testing?namespace=sl-testing
Nguồn: agency_seeding.csv
• Mỗi ID insert 1 dòng (ID trùng trong file chỉ insert 1 lần):
    • log_id = UUID v4 (sinh mới)
    • identity_id = cột ID
    • platform_id = cột Platform ID
    • criterion_code = AGENCY_SEEDING
    • verdict = Unqualified
    • marked_by = SYSTEM
    • penalty_point = 100
    • marked_at = now()
• ID đã có dòng AGENCY_SEEDING trong bảng → bỏ qua (chạy lại không bị trùng dòng)
• Script 3 không đọc hay ghi Solr/Redis

Quy tắc Solr ↔ Redis (Script 1 & 2)
- Có ở Solr, có ở Redis: update Solr. Redis đọc JSON hiện tại, chỉ ghi đè các field liệt kê ở trên, các field khác giữ nguyên.
- Có ở Solr, không có ở Redis: update Solr, rồi tạo key Redis mới từ document Solr sau khi update, gồm 19 field:
    • 5 field qualified: qualified_status, is_alive, last_dead_detected_date, last_qualified_checked_date, unqualified_criterion_codes
    • 14 field lấy từ Solr: fullname, gender, birthday_year, fb_user_type, id_city, phone, job_level, education_level, commercial_rate, category, created_date, subscriber_count, country_code, identity_join_date
    • Chỉ bỏ field null / rỗng. Solr có giá trị là lấy, kể cả 0 hoặc false (vd gender = 0)
    • Solr không có is_alive → Redis is_alive = true (đúng default của Solr)
- Không có ở Solr, có ở Redis: bỏ qua, ghi log
- Không có ở Solr, không có ở Redis: bỏ qua, ghi log
- unqualified_criterion_codes ở Redis luôn giống hệt Solr

now(): thời điểm chạy script, không lấy ngày trong CSV. Mọi dòng trong cùng một lần chạy dùng chung một giá trị, nên Solr và Redis có cùng mốc giờ.
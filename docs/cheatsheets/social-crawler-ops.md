# Cheatsheet: Vận hành Social Crawler, K8s, Redis, Mongo, BigQuery & Newman

Tổng hợp các câu lệnh vận hành thực tế khi test luồng Social Crawler, SocialHeat, copy dữ liệu Solr → Topic, Redis, MongoDB, BigQuery và Postman/Newman.

---

## Mục lục

1. [Kubernetes (`kubectl`) & Teleport (`tsh`)](#1-kubernetes-kubectl--teleport-tsh)
2. [Copy bài viết từ Solr sang Topic (`sl-testing` / `sl-staging`)](#2-copy-bài-viết-từ-solr-sang-topic-sl-testing--sl-staging)
3. [Quy trình test crawl comment Instagram](#3-quy-trình-test-crawl-comment-instagram)
4. [MySQL Crawler (`monitor_keywords_v2`, `tokens`, `topic`)](#4-mysql-crawler-monitor_keywords_v2-tokens-topic)
5. [Solr `fq` hỗ trợ task Monthly (Sentiment / Noisy)](#5-solr-fq-hỗ-trợ-task-monthly-sentiment--noisy)
6. [MongoDB Terminal (`mongosh`)](#6-mongodb-terminal-mongosh)
7. [Redis CLI](#7-redis-cli)
8. [BigQuery API qua Postman & Google Cloud CLI](#8-bigquery-api-qua-postman--google-cloud-cli)
9. [Chạy Postman bằng Newman CLI](#9-chạy-postman-bằng-newman-cli)
10. [Cấu hình DNS YNM Local (`/etc/resolv.conf`)](#10-cấu-hình-dns-ynm-local-etcresolvconf)
11. [Tài khoản test Social Suite](#11-tài-khoản-test-social-suite)

---

## 1. Kubernetes (`kubectl`) & Teleport (`tsh`)

### Chọn context & tìm pod trên K8s Local (`crawler-testing`)

```bash
# Chuyển context local
kubectl config use-context lamtt-k8s-local

# Liệt kê tất cả pod trong namespace crawler-testing
kubectl get pods -n crawler-testing

# Lọc pod theo platform/keyword
kubectl get pods -n crawler-testing | grep instagram
kubectl get pods -n crawler-testing | grep tiktok
```

### Exec vào pod & kiểm tra tiến trình / biến môi trường

```bash
# Exec vào pod cụ thể
kubectl exec -it <pod_name> -n <namespace> -- sh
# Ví dụ:
kubectl exec -it ynmpdp-4514-threads-keyword-post-testing-ynm-crawler-empty4txnj -n crawler-testing -- sh

# Kiểm tra biến môi trường trong pod (Mongo / Solr / MySQL)
env | grep MONGO

# Chạy script crawl Instagram comment trong pod
IG_API_ENDPOINT=http://graph-instagram-api-testing.ynm.local \
  node scripts/instagram/get_latest_post_comments.js :M6jaSinmnB@192.168.1.103:6380
```

### Kiểm tra process & port trong container Linux

```bash
# Xem script / process đang chạy
ps aux

# Kill process theo PID
kill -9 <pid>

# Kiểm tra các port đang lắng nghe trên Linux
netstat -tuln
netstat -tulnp
```

### Đăng nhập K8s Staging bằng Teleport (`tsh`)

```bash
tsh logout --proxy=portal.younetmedia.com --user=lamtt
tsh kube ls
tsh kube login ynm-k8s-ovh
```

> [!NOTE]
> **K8s Dashboard Token (`default:lamtt`):** Các JWT token cũ của cụm OVH và cụm local đã được ẩn (`<K8S_SERVICE_ACCOUNT_JWT_TOKEN>`) để tránh lưu token dài/hết hạn trong Git. Khi cần đăng nhập Dashboard, lấy lại token mới từ `kubectl` hoặc kubeconfig local.

---

## 2. Copy bài viết từ Solr sang Topic (`sl-testing` / `sl-staging`)

### Bước 1: Chuẩn bị DB (nếu cần chạy copy tới)

- Database: `monitoring_app` → Table: `app_topics`
- Cập nhật các field trước khi chạy script `<1>`:

```sql
solr_range_from = '2025-10-14 03:27:33',
solr_range_to = NULL,
solr_core_segment = NULL,
solr_range_offset = '*'
```

### Bước 2: Exec vào pod `copy-data`

**Môi trường Testing (`sl-testing`):**

```bash
kubectl config use-context k8s-local
# hoặc: kubectl config use-context linhhnm-k8s-local
kubectl get pods -n sl-testing | grep copy-data
kubectl exec -it <pod_name> -n sl-testing -- sh
```

**Môi trường Staging (`sl-staging`):**

```bash
kubectl config use-context lamtt-k8s-ovh
kubectl get pods -n sl-staging | grep copy-data
kubectl exec -it socialheat-copy-data-staging-dev-6fbbfbd674-xvglb -n sl-staging -- sh
```

### Bước 3: Chạy script copy (ví dụ topic ID `109647`)

```bash
# <1> Next post thread
node scripts/sentiment/copy_docs_belong_topic.js -i 109647

# <2> Next comment thread
node scripts/sentiment/copy_comments_to_topic.js -i <id_topic>

# Previous post thread
node scripts/sentiment/copy_old_docs_to_topic.js -i 109647

# <3> Previous comment thread
node scripts/sentiment/copy_comments_to_topic_old.js -i <id_topic>

# <4> & <5> Chạy cho tất cả topic
node scripts/sentiment/copy_docs_belong_topic.js
node scripts/sentiment/copy_comments_to_topic.js
```

---

## 3. Quy trình test crawl comment Instagram

1. Vào collection **Instagram Post**.
2. Lấy 1 record, chỉnh lại `id_social` (lấy `id_social` của user từ URL).
3. Chuyển đổi `id_source` từ URL thành số, sau đó thêm tiền tố `ig_` vào trước dãy số đó.
4. Update record vừa chỉnh sửa vào Instagram `is_to_topic`.

---

## 4. MySQL Crawler (`monitor_keywords_v2`, `tokens`, `topic`)

### Kiểm tra keyword trên `monitor_keywords_v2`

```sql
SELECT *
FROM `monitor_keywords_v2`
WHERE keyword LIKE "%Lam%"
  AND platform = "TIKTOK"
ORDER BY `id` ASC;
```

### Lọc hashtag đủ điều kiện đem đi crawl

> Nếu `updated_date_hashtag` thỏa mãn điều kiện bên dưới thì các hashtag tương ứng đủ điều kiện được loader lấy đi crawl.

```sql
SELECT *
FROM monitor_keywords_v2
WHERE status = 'IDLE'
  AND platform = 'TIKTOK'
  AND (
    (type = 'BRAND_TRACKING' AND (updated_date_hashtag < NOW() - INTERVAL 4 HOUR OR updated_date_hashtag IS NULL))
    OR (type = 'CAMPAIGN_TRACKING' AND (updated_date_hashtag < NOW() - INTERVAL 2 HOUR OR updated_date_hashtag IS NULL))
    OR (type = 'CRISIS_TRACKING' AND (updated_date_hashtag < NOW() - INTERVAL 30 MINUTE OR updated_date_hashtag IS NULL))
  )
  AND expiry_date > NOW()
  AND keyword IS NOT NULL
  AND keyword != ' ';
```

### Lọc keyword đủ điều kiện đem đi crawl

```sql
SELECT *
FROM monitor_keywords_v2
WHERE status = 'IDLE'
  AND platform = 'TIKTOK'
  AND (
    (type = 'BRAND_TRACKING' AND updated_date_keyword < NOW() - INTERVAL 4 HOUR)
    OR (type = 'CAMPAIGN_TRACKING' AND updated_date_keyword < NOW() - INTERVAL 2 HOUR)
    OR (type = 'CRISIS_TRACKING' AND updated_date_keyword < NOW() - INTERVAL 30 MINUTE)
    OR updated_date_keyword IS NULL
  )
  AND expiry_date > NOW()
  AND keyword IS NOT NULL;
```

### Kiểm tra bảng `tokens` & `topic`

```sql
SELECT *
FROM `tokens`
WHERE `crawler_type` LIKE 'TR_KEYWORD_POST_CRAWLER'
ORDER BY `crawler_type` DESC;

SELECT id, is_active
FROM topic
WHERE is_active = 1;
```

---

## 5. Solr `fq` hỗ trợ task Monthly (Sentiment / Noisy)

```text
# So sánh sentiment_rule khác sentiment
fq={!frange l=0 u=0}if(eq(sentiment_rule, sentiment), 1, 0)

# So sánh sentiment_auto khác sentiment
fq={!frange l=0 u=0}if(eq(sentiment_auto, sentiment), 1, 0)

# Chưa có sentiment_rule
fq=-sentiment_rule:[* TO *]

# Các tổ hợp sentiment_auto, is_noisy và is_ignore
fq=sentiment_auto:-10 AND is_noisy:1
fq=(-sentiment_auto:-10 AND is_noisy:1) OR (sentiment_auto:-10 AND is_noisy:0)
fq=(sentiment_auto:-10 AND is_noisy:1 AND is_ignore:1)
```

---

## 6. MongoDB Terminal (`mongosh`)

```bash
# Kết nối MongoDB socialheat_testing
mongosh "mongodb://qc_lamtt:hk233ASNOFe4ahs@192.168.1.108:27017/socialheat_testing?authSource=socialheat_testing"
```

```javascript
// Query find cơ bản
db.identity_last_mentions.find().limit(5).pretty()

// Aggregation đếm theo platform
db.identity_last_mentions.aggregate([
  { $group: { _id: "$platform", count: { $sum: 1 } } }
])

// Điều kiện phân trang: đếm bản ghi platform = 7 chưa có last_crawl_followers
db.identity_last_mentions.find({
  last_crawl_followers: { $exists: false },
  platform: 7
}).count()

// Filter & Sort dùng trên Mongo Compass
// Filter:
{ platform: 7, last_crawl_followers: { $exists: false } }
// Sort:
{ last_mention_in_topic: -1 }
```

---

## 7. Redis CLI

### Xóa toàn bộ key trong DB 2 theo pattern bằng `redis-cli`

```bash
redis-cli -h 192.168.1.103 -p 6390 \
  --user "data_ynm_crawler_use_news_mongo" \
  --pass "EQ2Sh6DqxWde" \
  -n 2 --scan --pattern '*' \
| xargs -I {} redis-cli -h 192.168.1.103 -p 6390 \
  --user "data_ynm_crawler_use_news_mongo" \
  --pass "EQ2Sh6DqxWde" \
  -n 2 del {}
```

### Xóa key theo prefix trực tiếp trong Redis CLI (Lua `EVAL`)

```redis
# Chọn DB
SELECT 1

# Kiểm tra key theo prefix
KEYS Threads*

# Xóa toàn bộ key khớp Threads*
EVAL "for _,k in ipairs(redis.call('keys','Threads*')) do redis.call('del',k) end" 0
```

---

## 8. BigQuery API qua Postman & Google Cloud CLI

1. Cài đặt **Google Cloud CLI (`gcloud`)**.
2. Đăng nhập tài khoản Google:
   ```bash
   gcloud auth login
   ```
3. Chọn project muốn truy cập (ví dụ `eci-testing`):
   ```bash
   gcloud config set project eci-testing
   ```
4. Lấy Bearer access token mới nhất:
   ```bash
   gcloud auth print-access-token
   ```
5. Import câu lệnh cURL bên dưới vào Postman và thay `<GCLOUD_ACCESS_TOKEN>` bằng token vừa lấy:

```bash
curl --location 'https://bigquery.googleapis.com/bigquery/v2/projects/eci-testing/queries' \
  --header 'Authorization: Bearer <GCLOUD_ACCESS_TOKEN>' \
  --header 'Content-Type: application/json' \
  --data '{
    "query": "SELECT * FROM `eci-testing.Socialheat_Monitoring.local_monthly_action_topics` LIMIT 1000",
    "useLegacySql": false
  }'
```

---

## 9. Chạy Postman bằng Newman CLI

### Chạy 1 luồng

```bash
newman run "SH - Script calculate monthly topic.postman_collection.json" \
  -e "SH - Script calculate monthly topic.postman_environment.json" \
  -n 5000
```

### Chạy 3 luồng song song theo folder

> Lưu ý: Postman V6 không còn hỗ trợ kiểu chạy trực tiếp cũ với số iteration lớn, cần chỉ định `--iteration-data` và `--folder`, chạy song song bằng `&` và `wait`.

```bash
newman run "SH - Script calculate monthly topic.postman_collection.json" \
  -e "SH - Script calculate monthly topic.postman_environment.json" \
  --iteration-data "data.json" \
  --folder "Topic" \
  -n 10000 &

newman run "SH - Script calculate monthly topic.postman_collection.json" \
  -e "SH - Script calculate monthly topic.postman_environment.json" \
  --iteration-data "data.json" \
  --folder "Topic" \
  -n 10000 &

newman run "SH - Script calculate monthly topic.postman_collection.json" \
  -e "SH - Script calculate monthly topic.postman_environment.json" \
  --iteration-data "data.json" \
  --folder "Tên Topic" \
  -n 10000 &

wait
```

---

## 10. Cấu hình DNS YNM Local (`/etc/resolv.conf`)

Mở file cấu hình DNS:

```bash
sudo vim /etc/resolv.conf
```

Nội dung cấu hình:

```text
nameserver 192.168.1.101
nameserver 8.8.8.8
options edns0 trust-ad
search YNM.LOCAL
```

---

## 11. Tài khoản test Social Suite

| Vai trò | Email | Mật khẩu |
| --- | --- | --- |
| System Admin | `lamtt@younetgroup.com` | `Lam@12345` |
| Account Admin | `lamtt_AccountAdmin@younetgroup.com` | `Lam@12345` |
| Editor | `lamtt_Editor@younetgroup.com` | `Lam@12345` |
| User | `lamtt_User@younetgroup.com` | `Lam@12345` |
| Observer | `lamtt_Observer@younetgroup.com` | `Lam@12345` |
| Tài khoản khác | `nguyennp@younetgroup.com` | `123456789q` |

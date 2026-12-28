# Tóm tắt các Task Engagement (Scale & Vận hành trên K8s)

## 1. Các bước scale luồng Engagement (Threads — Testing)

1. **Enable Loader:**
   - Tìm deployment `ynm-cl-tr-crawling-loader-service-testing`.
   - Tìm biến môi trường `POST_ENGAGEMENT_BY_TOPIC_CRAWLING_LOADER_ENABLE`, chỉnh giá trị thành `true`.
   - Scale pod lên.
2. **Enable Crawler:**
   - Tìm deployment `ynm-cl-tr-post-engagement-by-topic-service-testing`.
   - Scale pod lên.
3. **Enable Updater:**
   - Tìm deployment `ynm-cl-tr-source-updater-service-testing`.
   - Scale pod lên.

**Lưu ý:**
- Để kiểm tra proxy và token, tìm kiếm theo `crawler_type`: `TR_POST_ENGAGEMENT_BY_TOPIC_CRAWLER`.
- Để kiểm tra luồng có đang crawl hay không, xem log tại pod Crawler.

---

## 2. Các bước bật Engagement cho Facebook, TikTok, YouTube (Testing)

1. Vào K8s, chọn namespace `sl-testing`.
2. Tìm và scale các deployment tương ứng theo platform cần chạy:
   - **Facebook:**
     - `ynm-utilities-testing-fb-engagement-testing`
   - **TikTok:**
     - `crawler-testing-tiktok-update-engagement-loader`
     - `crawler-testing-tiktok-update-engagement-crawler`
   - **YouTube:**
     - `crawler-testing-youtube-update-engagement-loader`
     - `crawler-testing-youtube-update-engagement-crawler`

---

## 3. Luồng Engagement trên Staging (Threads)

1. **Enable Loader:**
   - Tìm deployment `ynm-cl-tr-crawling-loader-service-testing` (kiểm tra đúng deployment staging nếu có thay đổi).
   - Chỉnh `POST_ENGAGEMENT_BY_TOPIC_CRAWLING_LOADER_ENABLE=true` và scale.
2. **Enable Crawler:**
   - Tìm deployment `ynm-cl-tr-post-engagement-by-topic-service-staging` và scale.
3. **Enable Updater:**
   - Tìm deployment `ynm-cl-tr-source-updater-service-testing` và scale.

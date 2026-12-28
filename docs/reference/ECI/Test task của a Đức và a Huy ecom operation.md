# Test task của a Đức và a Huy

## Câu lệnh chạy loader

product_item_mobile_crawling|cl.eca.shopee_product_item_mobile_raw_response|eca.tiktok_product_item_mobile_raw_response|eca.lazada_product_item_mobile_raw_response|cl.eca.product_item_vouchers_finish_sources|cl.eca.product_variant_items

K8s Local Deployment:

https://k8s.ynm.local/#/deployment/crawler-testing/shopee-ynm-cl-eca-crawling-loader-service-testing?namespace=crawler-testing
https://k8s.ynm.local/#/deployment/crawler-testing/tiktok-ynm-cl-eca-crawling-loader-service-testing?namespace=crawler-testing
https://k8s.ynm.local/#/deployment/crawler-testing/lazada-ynm-cl-eca-crawling-loader-service-testing?namespace=crawler-testing

ShopeeProductItemVouchersCrawlingLoader

192.168.1.103:6391

Env cần quan tâm:

PRODUCT_ITEM_VOUCHERS_CRAWLING_LOADER_ENABLE=true
PRODUCT_ITEM_VOUCHERS_CRAWLING_LOADER_OUTPUT_QUEUE=product_item_mobile_crawling
PRODUCT_ITEM_VOUCHERS_CRAWLING_LOADER_OUTPUT_QUEUE_TYPE=quorum
PRODUCT_ITEM_VOUCHERS_CRAWLING_LOADER_MAX_MSG_IN_QUEUE=100
PRODUCT_ITEM_VOUCHERS_CRAWLING_LOADER_DELAY_SECOND=60
PRODUCT_ITEM_VOUCHERS_CRAWLING_LOADER_MAX_WAITING_MESSAGE_IN_QUEUE_CHECK=10
PRODUCT_ITEM_VOUCHERS_CRAWLING_LOADER_DATA_LOAD_BATCH_SIZE=1
PRODUCT_ITEM_VOUCHERS_CRAWLING_LOADER_DELAY_TIME_RULE={"expiryHour":16,"delay":0}

SHOPEE_PRODUCT_ITEM_VOUCHERS_CRAWLING_LOADER

-- Shopee VN

```sql
SELECT id, source_id, country_code, is_crawling_active,
       next_crawl_time, crawler_type
FROM product_item_vouchers
WHERE source_id = 'shopee.vn'
  AND country_code = 'vn'
  AND is_crawling_active = 1
  AND next_crawl_time <= UTC_TIMESTAMP()
ORDER BY next_crawl_time ASC, id ASC
LIMIT 200;
```

-- Lazada VN

```sql
SELECT id, source_id, country_code, is_crawling_active,
       next_crawl_time, crawler_type
FROM product_item_vouchers
WHERE source_id = 'lazada.vn'
  AND country_code = 'vn'
  AND is_crawling_active = 1
  AND next_crawl_time <= UTC_TIMESTAMP()
ORDER BY next_crawl_time ASC, id ASC
LIMIT 200;
```

-- TikTok VN: source_id là tiktok.com

```sql
SELECT id, source_id, country_code, is_crawling_active,
       next_crawl_time, crawler_type
FROM product_item_vouchers
WHERE source_id = 'tiktok.com'
  AND country_code = 'vn'
  AND is_crawling_active = 1
  AND next_crawl_time <= UTC_TIMESTAMP()
ORDER BY next_crawl_time ASC, id ASC
LIMIT 200;
```

## Câu lệnh chạy crawler

K8s Local crawler:

https://k8s.ynm.local/#/deployment/crawler-testing/eci-testing-crawler-crawl-lazada-pi-vouchers?namespace=crawler-testing
https://k8s.ynm.local/#/deployment/crawler-testing/eci-testing-crawler-crawl-tiktok-pi-vouchers?namespace=crawler-testing
https://k8s.ynm.local/#/deployment/crawler-testing/eci-testing-crawler-crawl-shopee-pi-vouchers?namespace=crawler-testing

Env:

PUBLIC_MOBILE_API_SERVICE_URL: http://mobile-request-forwarder.crawler-testing.svc.cluster.local:3000
PUBLIC_MOBILE_API_SERVICE_USERNAME: api
PUBLIC_MOBILE_API_SERVICE_PASSWORD: api

PUBLIC_MOBILE_API_ENABLE_DIRECT_REQUEST: 0

ECA_CRAWLER_RELAY_CONSUMER_MANAGER_SHOW_INFO_INTERVAL_MS: 15000
PRODUCT_ITEM_MOBILE_CONSUMER_MANAGER_DEVICE_LOAD_LIMIT: 1000

PRODUCT_ITEM_MOBILE_PROCESSOR_SHOPEE_BASE_CRAWL_TIME: 3600000
PRODUCT_ITEM_MOBILE_PROCESSOR_LAZADA_BASE_CRAWL_TIME: 3600000
PRODUCT_ITEM_MOBILE_PROCESSOR_TIKTOK_BASE_CRAWL_TIME: 3600000

PRODUCT_ITEM_MOBILE_PROCESSOR_SHOPEE_BASE_CRAWL_TIME_WHEN_ERROR: 3600000
PRODUCT_ITEM_MOBILE_PROCESSOR_LAZADA_BASE_CRAWL_TIME_WHEN_ERROR: 3600000
PRODUCT_ITEM_MOBILE_PROCESSOR_TIKTOK_BASE_CRAWL_TIME_WHEN_ERROR: 3600000

## Câu lệnh chạy pusher

Data pusher testing:

https://k8s.ynm.local/#/deployment/crawler-testing/cl-team-ynm-cl-eca-data-pusher-service-testing?namespace=crawler-testing

cl-team-variant-ynm-cl-eca-data-pusher-service-testing

Cấu hình biến môi trường:
PRODUCT_ITEM_VOUCHERS_PUSHER_ENABLE=true
PRODUCT_ITEM_VOUCHERS_PUSHER_INPUT_EXCHANGE=product_items
PRODUCT_ITEM_VOUCHERS_PUSHER_ROUTING_KEY=product_item_vouchers
PRODUCT_ITEM_VOUCHERS_PUSHER_INPUT_QUEUE=product_item_vouchers
PRODUCT_ITEM_VOUCHERS_PUSHER_INPUT_QUEUE_TYPE=quorum
PRODUCT_ITEM_VOUCHERS_PUSHER_DEAD_LETTER_ROUTING_KEY=product_item_vouchers.errors
PRODUCT_ITEM_VOUCHERS_PUSHER_BATCH_SIZE=100
PRODUCT_ITEM_VOUCHERS_PUSHER_BATCH_TIMEOUT=1
PRODUCT_ITEM_VOUCHERS_PUSHER_PREFETCH_MESSAGES=1000
PRODUCT_ITEM_VOUCHERS_PUSHER_CONCURRENCY=1
PRODUCT_ITEM_VOUCHERS_PUSHER_MAX_RETRIES=10
PRODUCT_ITEM_VOUCHERS_PUSHER_IGNORE_MAPPING=false
PRODUCT_ITEM_VOUCHERS_PUSHER_RETRY_TIME=90000

eca.tiktok_product_item_mobile_raw_response
eca.lazada_product_item_mobile_raw_response

tail -f -n 1000 shopee_crawl_pi_mobile.0-device-iPhone-QC.log
tail -f -n 1000 lazada_crawl_pi_mobile.0-device-iPhone-QC.log

tail -f -n 1000 shopee_crawl_pi_mobile.0-device-iPhone-P14.log

## Phần transform của anh Huy

1. Deployment transform
cl-team-variant-ynm-cl-eca-data-transformer-service-testing

2. Deployment data pusher
cl-team-variant-ynm-cl-eca-data-pusher-service-testing

3. Updater
cl-team-ynm-cl-eca-source-updater-service-testing

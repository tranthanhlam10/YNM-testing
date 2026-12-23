# Test task mới của a Đức về việc tách luồng PI vouchers và PI variant cho Shopee


product_item_mobile_crawling|cl.eca.shopee_product_item_mobile_raw_response|eca.tiktok_product_item_mobile_raw_response|eca.lazada_product_item_mobile_raw_response|cl.eca.product_item_vouchers_finish_sources|cl.eca.product_variant_items|eca_shopee_product_item_voucher_seller_crawling




Service loader:

+ Này là luồng loader

shopee-ynm-cl-eca-crawling-loader-service-testing

shopee-pi-voucher-ynm-cl-eca-crawling-loader-service-testing


ShopeeProductItemVouchersCrawlingLoader


+ Này là luồng crawler

eci-testing-crawler-shopee-pi-vouchers-seller-api







SELECT id, source_id, country_code, is_crawling_active,
       next_crawl_time, crawler_type
FROM product_item_vouchers
WHERE source_id = 'shopee.vn'
  AND country_code = 'vn'
  AND crawler_type = 'PI_VOUCHER'
  AND is_crawling_active = 1
  AND next_crawl_time <= UTC_TIMESTAMP()
ORDER BY next_crawl_time ASC, id ASC
LIMIT 200;


+ Luồng Shopee crawl PI voucher dùng seller api.


K8s testing: eci-testing-crawler-shopee-pi-vouchers-seller-api
Queue input: eca_shopee_product_item_voucher_seller_crawling

Bổ sung deployment:

Script: node scripts/eca-crawl-sources/shopeeCrawlPIVoucherUsingSocketIO_UsingAgent.js

Env:

ECA_QUEUE_SHOPEE_PRODUCT_ITEM_MOBILE_CRAWLING: eca_shopee_product_item_voucher_seller_crawling
EXTENSION_ECA_DELAY_TIME_BEFORE_REQUEST_URL_PI_VOUCHER: 90000
Có bật endpoint health check.

Có bật endpoint metrics.

Có gắn sub-domain: http://vn-shopee-pi-vouchers-seller-api-testing.ynm.local/


+ Transform và data pusher


cl-team-variant-ynm-cl-eca-data-transformer-service-testing

cl-team-variant-ynm-cl-eca-data-pusher-service-testing

cl-team-ynm-cl-eca-data-pusher-service-testing

cl-team-ynm-cl-eca-source-updater-service-testing








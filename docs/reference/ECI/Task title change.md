# Task title change

1. Luồng chạy của data

Thông tin deployment:

cl-team-timescaledb-ynm-cl-eca-data-pusher-service

Redis:

http://redisinsight.ynm.local/instance/3d32c5a4-6489-4d34-ab4e-e84caf9fe81f/browser/?db=1&key=tiki_211295196_1&search=%2A

2. Tính năng test bên app

Thông tin deployment:

eca-detect-title-changes-testing

app.eci.sync_title_changed|app.eci.sync_title_miss|eca.product_item_histories

3. Message dùng để test

```json
[
  {
    "social_id": 25254600016,
    "title": "Núm bọc cần Analog tay cầm PS4/P4PLUS/PS5/XBOX/Pro Controller Silicone Bảo vệ Cover Controller nắp dạ quang 2 đầu",
    "link": "https://shopee.vn/i-i.923088255.25254600016",
    "sold": 315,
    "temporary_sold": 24,
    "price_1": 16000,
    "price_2": 20000,
    "sell_price_1": 8000,
    "sell_price_2": 10000,
    "location": "Tỉnh Bắc Ninh",
    "shop_social_id": 923088255,
    "shop_name": "MC.PC",
    "shop_link": "https://shopee.vn/shop/923088255",
    "shop_status": null,
    "official": 0,
    "category_level_1": 100634,
    "raw_brand_1": null,
    "total_rating": 319,
    "rating_score": 4.987460815047022,
    "is_ads": 0,
    "is_flash_sale": 0,
    "favorite_store": 0,
    "favorite_plus_store": 0,
    "liked_count": 1806,
    "stock_status": 1,
    "stock_count": 1,
    "upcoming_flash_sale": null,
    "thumbnail": "https://down-vn.img.susercontent.com/file/vn-11134207-7r98o-lpltfsc71zu7f5_tn",
    "product_created_at": "2023-12-23T04:41:33.000Z",
    "crawled_date": "2026-06-05T02:25:48.366Z",
    "is_kw_gift": 0,
    "is_crawling_active": 1,
    "shard": "20251002",
    "product_item_daily_id": "20251002!shopee!25254600016",
    "product_item_id": "shopee_25254600016",
    "ranking_product_item_id": null,
    "source_id": "shopee.vn",
    "latest_sold": 315,
    "shop_id": "shopee!923088255",
    "sell_price": 9000,
    "price": 18000,
    "domain": "vn",
    "crawler_type": "PI_BY_SHOP",
    "platform": "shopee",
    "latest_price": 18000,
    "latest_sell_price": 9000,
    "city_id": 11,
    "country_id": 1
  }
]
```

```json
[
  {
    "social_id": 25254600018,
    "title": "LamTT_2",
    "link": "https://shopee.vn/i-i.923088255.25254600016",
    "sold": 315,
    "temporary_sold": 24,
    "price_1": 16000,
    "price_2": 20000,
    "sell_price_1": 8000,
    "sell_price_2": 10000,
    "location": "Tỉnh Bắc Ninh",
    "shop_social_id": 923088255,
    "shop_name": "MC.PC",
    "shop_link": "https://shopee.vn/shop/923088255",
    "shop_status": null,
    "official": 0,
    "category_level_1": 100634,
    "raw_brand_1": null,
    "total_rating": 319,
    "rating_score": 4.987460815047022,
    "is_ads": 0,
    "is_flash_sale": 0,
    "favorite_store": 0,
    "favorite_plus_store": 0,
    "liked_count": 1806,
    "stock_status": 1,
    "stock_count": 1,
    "upcoming_flash_sale": null,
    "thumbnail": "https://down-vn.img.susercontent.com/file/vn-11134207-7r98o-lpltfsc71zu7f5_tn",
    "product_created_at": "2023-12-23T04:41:33.000Z",
    "crawled_date": "2026-06-17T02:25:48.366Z",
    "is_kw_gift": 0,
    "is_crawling_active": 1,
    "shard": "20251002",
    "product_item_daily_id": "20251002!shopee!25254600016",
    "product_item_id": "shopee_25254600018",
    "ranking_product_item_id": null,
    "source_id": "shopee.vn",
    "latest_sold": 315,
    "shop_id": "shopee!923088255",
    "sell_price": 9000,
    "price": 18000,
    "domain": "vn",
    "crawler_type": "PI_BY_SHOP",
    "platform": "shopee",
    "latest_price": 18000,
    "latest_sell_price": 9000,
    "city_id": 11,
    "country_id": 1
  }
]
```

```json
[{
    "social_id": 11460625027,
    "title": "Sản phẩm đến từ trung hoa dân quốc - hẹ hẹ",
    "link": "https://shopee.vn/i-i.923088255.25254600016",
    "sold": 315,
    "temporary_sold": 24,
    "price_1": 16000,
    "price_2": 20000,
    "sell_price_1": 8000,
    "sell_price_2": 10000,
    "location": "Tỉnh Bắc Ninh",
    "shop_social_id": 923088255,
    "shop_name": "MC.PC",
    "shop_link": "https://shopee.vn/shop/923088255",
    "shop_status": null,
    "official": 0,
    "category_level_1": 100634,
    "raw_brand_1": null,
    "total_rating": 319,
    "rating_score": 4.987460815047022,
    "is_ads": 0,
    "is_flash_sale": 0,
    "favorite_store": 0,
    "favorite_plus_store": 0,
    "liked_count": 1806,
    "stock_status": 1,
    "stock_count": 1,
    "upcoming_flash_sale": null,
    "thumbnail": "https://down-vn.img.susercontent.com/file/vn-11134207-7r98o-lpltfsc71zu7f5_tn",
    "product_created_at": "2023-12-23T04:41:33.000Z",
    "crawled_date": "2026-06-22T11:25:48.366Z",
    "is_kw_gift": 0,
    "is_crawling_active": 1,
    "shard": "20251002",
    "product_item_daily_id": "20251002!shopee!25254600016",
    "product_item_id": "shopee_11460625027",
    "ranking_product_item_id": null,
    "source_id": "shopee.vn",
    "latest_sold": 315,
    "shop_id": "shopee!923088255",
    "sell_price": 9000,
    "price": 18000,
    "domain": "vn",
    "crawler_type": "PI_BY_SHOP",
    "platform": "shopee",
    "latest_price": 18000,
    "latest_sell_price": 9000,
    "city_id": 11,
    "country_id": 1
  }]
```

```json
  [{
    "social_id": 9818054441,
    "title": "(Date 2026) Vitamin C Healthy Care 500 viên Của Úc",
    "link": "https://shopee.vn/i-i.923088255.25254600016",
    "sold": 315,
    "temporary_sold": 24,
    "price_1": 16000,
    "price_2": 20000,
    "sell_price_1": 8000,
    "sell_price_2": 10000,
    "location": "Tỉnh Bắc Ninh",
    "shop_social_id": 923088255,
    "shop_name": "MC.PC",
    "shop_link": "https://shopee.vn/shop/923088255",
    "shop_status": null,
    "official": 0,
    "category_level_1": 100634,
    "raw_brand_1": null,
    "total_rating": 319,
    "rating_score": 4.987460815047022,
    "is_ads": 0,
    "is_flash_sale": 0,
    "favorite_store": 0,
    "favorite_plus_store": 0,
    "liked_count": 1806,
    "stock_status": 1,
    "stock_count": 1,
    "upcoming_flash_sale": null,
    "thumbnail": "https://down-vn.img.susercontent.com/file/vn-11134207-7r98o-lpltfsc71zu7f5_tn",
    "product_created_at": "2023-12-23T04:41:33.000Z",
    "crawled_date": "2025-05-02T02:25:48.366Z",
    "is_kw_gift": 0,
    "is_crawling_active": 1,
    "shard": "20251002",
    "product_item_daily_id": "20251002!shopee!25254600016",
    "product_item_id": "shopee_9818054441",
    "ranking_product_item_id": null,
    "source_id": "shopee.vn",
    "latest_sold": 315,
    "shop_id": "shopee!923088255",
    "sell_price": 9000,
    "price": 18000,
    "domain": "vn",
    "crawler_type": "PI_BY_SHOP",
    "platform": "shopee",
    "latest_price": 18000,
    "latest_sell_price": 9000,
    "city_id": 11,
    "country_id": 1
  }]
```

  ## Message ở title changed

```json
  [
  {
    "product_item_id": "shopee_3260581694",
    "crawled_date": "2026-06-17T02:25:48.366Z",
    "crawler_type": "PI_BY_SHOP",
    "source_id": "shopee.vn",
    "social_id": 25254600018,
    "category_level_1": 100634,
    "shop_id": "shopee!923088255",
    "link": "https://shopee.vn/i-i.923088255.25254600016",
    "title": "( Hộp 10 ống) Collagen Dạng Nước - Beauty Collagen Shot Nature’s Way",
    "thumbnail": "https://down-vn.img.susercontent.com/file/vn-11134207-7r98o-lpltfsc71zu7f5_tn",
    "location": "Tỉnh Bắc Ninh",
    "official": false,
    "liked_count": 1806,
    "stock_count": 1,
    "stock_status": true,
    "favorite_store": false,
    "favorite_plus_store": false,
    "rating_score": 4.987460815047022,
    "total_rating": 400,
    "is_ads": false,
    "is_flash_sale": false,
    "title_hash": "cd2d4d5e6b81118f"
  }
]
```

```json
[
  {
    "product_item_id": "tiki_279278386_30787",
    "crawled_date": "2026-06-22T04:25:48.366Z",
    "crawler_type": "PI_BY_SHOP",
    "source_id": "shopee.vn",
    "social_id": 25254600018,
    "category_level_1": 100634,
    "shop_id": "shopee!923088255",
    "link": "https://shopee.vn/i-i.923088255.25254600016",
    "title": "( Hộp 10 ống) Collagen Dạng Nước - Beauty Collagen Shot Nature’s Way 👧",
    "thumbnail": "https://down-vn.img.susercontent.com/file/vn-11134207-7r98o-lpltfsc71zu7f5_tn",
    "location": "Tỉnh Bắc Ninh",
    "official": false,
    "liked_count": 1806,
    "stock_count": 1,
    "stock_status": true,
    "favorite_store": false,
    "favorite_plus_store": false,
    "rating_score": 4.987460815047022,
    "total_rating": 400,
    "is_ads": false,
    "is_flash_sale": false,
    "title_hash": "cd2d4d5e6b81118f"
  }
]
```

```json
[
  {
    "product_item_id": "tiki_1640153_1",
    "crawled_date": "2025-06-22T02:25:48.366Z",
    "crawler_type": "PI_BY_SHOP",
    "source_id": "shopee.vn",
    "social_id": 25254600018,
    "category_level_1": 100634,
    "shop_id": "shopee!923088255",
    "link": "https://shopee.vn/i-i.923088255.25254600016",
    "title": "Son dưỡng có màu ✊ tự nhiên LipIce Sheer Color Q Strawberry Tea (Trà dâu) 2.4g       TanVD LamTT       ",
    "thumbnail": "https://down-vn.img.susercontent.com/file/vn-11134207-7r98o-lpltfsc71zu7f5_tn",
    "location": "Tỉnh Bắc Ninh",
    "official": false,
    "liked_count": 1806,
    "stock_count": 1,
    "stock_status": true,
    "favorite_store": false,
    "favorite_plus_store": false,
    "rating_score": 4.987460815047022,
    "total_rating": 400,
    "is_ads": false,
    "is_flash_sale": false,
    "title_hash": "a646074c33d8046b"
  }
]
```

```json
[
  {
    "product_item_id": "tiki_1640153_1111",
    "crawled_date": "2026-06-22T01:25:48.366Z",
    "crawler_type": "PI_BY_SHOP",
    "source_id": "shopee.vn",
    "social_id": 25254600018,
    "category_level_1": 100634,
    "shop_id": "shopee!923088255",
    "link": "https://shopee.vn/i-i.923088255.25254600016",
    "title": "Son dưỡng có màu tự nhiên LipIce Sheer Color Q Strawberry Tea (Trà dâu) 2.4g - LamTT",
    "thumbnail": "https://down-vn.img.susercontent.com/file/vn-11134207-7r98o-lpltfsc71zu7f5_tn",
    "location": "Tỉnh Bắc Ninh",
    "official": false,
    "liked_count": 1806,
    "stock_count": 1,
    "stock_status": true,
    "favorite_store": false,
    "favorite_plus_store": false,
    "rating_score": 4.987460815047022,
    "total_rating": 400,
    "is_ads": false,
    "is_flash_sale": false,
    "title_hash": "a646074c33d8046b"
  }
]
```

## Những case cần check lại ở Staging

1. Data
cl-team-timescaledb-ynm-cl-eca-data-pusher-service

2. App
eca-detect-title-changes

3. Note
Bật loader luồng crawl của tiki

tiki-ynm-cl-eca-crawling-loader-service

Vào statefulset để kím các pod của tiki eci

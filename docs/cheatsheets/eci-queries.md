# Cheatsheet: ECI Queries (MySQL, Solr, MongoDB & API)

Tổng hợp các câu truy vấn MySQL, Solr (query, facet, atomic update, admin shard), MongoDB và payload API phục vụ kiểm thử hệ thống **ECI (EcomHeat / ECA)**.

---

## Mục lục

1. [MySQL Queries](#1-mysql-queries)
2. [Solr Queries & JSON Facets](#2-solr-queries--json-facets)
3. [Solr Atomic Updates & Admin Shard](#3-solr-atomic-updates--admin-shard)
4. [MongoDB Queries](#4-mongodb-queries)
5. [Payload API & Tham số kiểm thử](#5-payload-api--tham-số-kiểm-thử)
6. [Thông tin kết nối & ID tham khảo nội bộ](#6-thông-tin-kết-nối--id-tham-khảo-nội-bộ)

---

## 1. MySQL Queries

### Model Management

```sql
-- Lọc theo industry + display_name
SELECT DISTINCT *
FROM `models` AS m
INNER JOIN product_lines AS pl ON m.product_line_id = pl.id
INNER JOIN industries AS i ON pl.industry_id = i.id
WHERE i.id = 1
  AND m.deleted_at IS NULL
  AND m.display_name LIKE "%Iphone%"
ORDER BY m.display_name ASC;

-- Lọc theo nhiều industry, brand và có query (query IS NOT NULL)
SELECT DISTINCT *
FROM `models` AS m
INNER JOIN product_lines AS pl ON m.product_line_id = pl.id
INNER JOIN industries AS i ON pl.industry_id = i.id
WHERE i.id IN (1, 2, 3, 4, 5)
  AND m.deleted_at IS NULL
  AND query IS NOT NULL
  AND brand_id IN (1, 2, 10, 351)
ORDER BY m.display_name ASC;

-- Lọc theo nhiều industry, brand, product_line và chưa có query (query IS NULL)
SELECT DISTINCT *
FROM `models` AS m
INNER JOIN product_lines AS pl ON m.product_line_id = pl.id
INNER JOIN industries AS i ON pl.industry_id = i.id
WHERE i.id IN (1, 2, 3, 4, 5)
  AND m.deleted_at IS NULL
  AND query IS NULL
  AND brand_id IN (1, 2, 10, 351)
  AND m.product_line_id IN (1, 2)
ORDER BY m.display_name ASC;
```

### Brand & Manufacturer Management

```sql
-- Brand theo industry
SELECT *
FROM `brands` AS b
INNER JOIN product_lines AS pl ON b.id = pl.brand_id
WHERE pl.industry_id = 1
  AND b.deleted_at IS NULL;

-- Tìm brand theo view_industries_brands
SELECT *
FROM `view_industries_brands`
WHERE industry_id = 2
  AND name LIKE "%Pediasure%";

-- Task Brand and Manufacturer (group theo tên brand)
SELECT brands.name
FROM `brands`
INNER JOIN product_lines ON brands.id = product_lines.brand_id
WHERE product_lines.industry_id IN (1, 2)
  AND brands.deleted_at IS NULL
GROUP BY brands.name;

-- Danh sách brand thuộc industry = 1 (không filter deleted_at)
SELECT *
FROM brands
INNER JOIN product_lines ON brands.id = product_lines.brand_id
WHERE product_lines.industry_id = 1;

-- Brand active nhưng chưa có manufacturer_id
SELECT *
FROM `brands`
WHERE manufacturer_id IS NULL
  AND deleted_at IS NULL
  AND is_active = 1;

-- Brand active chưa có manufacturer_id theo industry = 1
SELECT brands.name
FROM `brands`
INNER JOIN product_lines ON brands.id = product_lines.brand_id
WHERE product_lines.industry_id = 1
  AND manufacturer_id IS NULL
  AND brands.deleted_at IS NULL
  AND is_active = 1
GROUP BY brands.name;
```

### Groups & Jobs (`ECA`)

```sql
-- Sort group theo expired_date giảm dần
SELECT *
FROM `groups`
WHERE project = "ECA"
  AND deleted_at IS NULL
ORDER BY expired_date DESC;

-- Filter group theo khoảng expired_date
SELECT *
FROM `groups`
WHERE project = "ECA"
  AND deleted_at IS NULL
  AND expired_date BETWEEN "2023-10-11 00:00:00" AND "2023-10-11 23:59:59";

-- Xóa job tính toán PI weekly theo ngày
DELETE FROM jobs
WHERE type = "WEEKLY_CALCULATE_PI_TW"
  AND date = "2023-07-30";
```

---

## 2. Solr Queries & JSON Facets

### Filter cơ bản

```text
# Lọc theo tỷ lệ rating / latest_sold
total_rating_per_latest_sold: [0.03 TO *]

# Filter Brand (rỗng hoặc brand_id = 1)
(*:* -brand_id:[1 TO *]) OR brand_id:1

# Filter theo end_date (template Postman)
[* TO {{end_date}}]
```

### JSON Facet tính Sold / GMV & Sort trong Market Insights

```json
// Tổng GMV & tổng Sold
json.facet={"total_gmv":"sum(gmv)", "total_sold_items":"sum(sold)"}

// Theo model_id (kèm avg_discount)
json.facet={"model_id":{"type":"terms","field":"model_id","limit":100,"facet":{"total_sold_items":"sum(sold)","total_gmv_items":"sum(gmv)","avg_discount":"avg(avg_discount)"},"sort":{"total_sold_items":"desc"}}}

// Theo standard_category_id
json.facet={"standard_category_id":{"type":"terms","field":"standard_category_id","limit":100000,"facet":{"total_sold_items":"sum(sold)","total_gmv_items":"sum(gmv)"},"sort":{"total_sold_items":"desc"}}}

// Theo brand_id
json.facet={"brand_id":{"type":"terms","field":"brand_id","limit":100000,"facet":{"total_sold_items":"sum(sold)","total_gmv_items":"sum(gmv)"},"sort":{"total_sold_items":"desc"}}}

// Theo shop_id
json.facet={"shop_id":{"type":"terms","field":"shop_id","limit":100,"facet":{"total_sold_items":"sum(sold)","total_gmv_items":"sum(gmv)"},"sort":{"total_sold_items":"desc"}}}

// Theo product_item_id (kèm avg_discount)
json.facet={"product_item_id":{"type":"terms","field":"product_item_id","limit":100,"facet":{"total_sold_items":"sum(sold)","total_gmv_items":"sum(gmv)","avg_discount":"avg(avg_discount)"},"sort":{"total_sold_items":"desc"}}}

// Theo sell_price
json.facet={"sell_price":{"type":"terms","field":"sell_price","limit":100000,"facet":{"total_sold_items":"sum(sold)","total_gmv_items":"sum(gmv)"},"sort":{"total_sold_items":"desc"}}}

// Công thức đếm số shop duy nhất (HyperLogLog)
{"total_shop":"hll(shop_id)"}
```

### Query theo khoảng ngày (test Brand & Category)

```text
["2024-01-01T17:00:00.000Z" TO "2024-01-31T16:59:59.000Z"]
["2024-01-27T17:00:00.000Z" TO "2024-06-02T16:59:59.000Z"]
["2024-01-10T17:00:00.000Z" TO "2024-05-27T16:59:59.999999Z"]
["2024-06-02T17:00:00.000Z" TO "2024-06-09T16:59:59.999999Z"]

approval_date:["2024-03-05T17:00:00Z" TO "2024-05-27T16:59:59Z"]
ai_cate_retraining_date:["2024-05-12T17:00:00.000Z" TO "2024-05-19T16:59:59.000Z"]
```

### Query tính API Metric trên Production

```text
# Category metric (category 404 / 438)
ai_cate_retraining_date:["2024-06-02T17:00:00.000Z" TO "2024-06-09T16:59:59.999999Z"] AND manual_standard_category_id:[1 TO *] AND -manual_standard_category_id:404 AND standard_category_id:404

ai_cate_retraining_date:["2024-06-02T17:00:00.000Z" TO "2024-06-09T16:59:59.999999Z"] AND manual_standard_category_id:438 AND standard_category_id:438 AND is_approved:1

ai_cate_retraining_date:["2024-06-02T17:00:00.000Z" TO "2024-06-09T16:59:59.999999Z"] AND manual_standard_category_id:438 AND is_approved:1

ai_cate_retraining_date:["2024-06-02T17:00:00.000Z" TO "2024-06-09T16:59:59.999999Z"] AND manual_standard_category_id:438 AND -standard_category_id:438 AND -is_approved:1

ai_cate_retraining_date:["2024-06-02T17:00:00.000Z" TO "2024-06-09T16:59:59.999999Z"] AND manual_standard_category_id:[1 TO *] AND -manual_standard_category_id:438 AND standard_category_id:438

created_date:["2024-01-02T17:00:00.000Z" TO "2024-06-09T16:59:59.999999Z"] AND standard_category_id:438

# Brand metric (brand_id 337066)
brand_id:337066 AND ai_brand_id:337066 AND industry_id:5 AND approval_date:["2024-06-02T17:00:00.000Z" TO "2024-06-09T16:59:59.999999Z"] AND is_approved:1

brand_id:337066 AND industry_id:5 AND approval_date:["2024-06-02T17:00:00.000Z" TO "2024-06-09T16:59:59.999999Z"] AND is_approved:1

ai_brand_id:337066 AND -brand_id:337066 AND approval_date:["2024-06-02T17:00:00.000Z" TO "2024-06-09T16:59:59.999999Z"] AND is_approved:1 AND standard_category_id:(626)
```

### Query JSON tìm PI chưa có `model_id` theo `ai_brand_id_first`

```json
{
  "$params": {
    "df": "title"
  },
  "$search": "ai_brand_id_first: (5020 5021)",
  "-model_id": "[* TO *]",
  "source_id": {
    "$in": ["lazada.vn"]
  }
}
```

---

## 3. Solr Atomic Updates & Admin Shard

### Tạo shard mới cho collection `product_item_weekly`

```text
solr/admin/collections?action=CREATESHARD&collection=product_item_weekly&shard=202629
```

### Mẫu Atomic Update document

```json
// Cập nhật shop link & status
{
  "id": "shopee!34970992",
  "link": { "set": "https://shopee.vn/shop/34970992aaaaaaa" },
  "shop_status": { "set": 1 }
}

// Cập nhật ngày retraining / created / approval
{
  "ai_cate_retraining_date": { "set": "2024-05-14T17:00:00.000Z" },
  "created_date": { "set": "2024-05-14T16:59:59.000Z" },
  "manual_standard_category_id": { "set": -1 },
  "is_approved": { "set": 1 },
  "approval_date": { "set": "2024-05-14T17:00:00.000Z" }
}
```

Các tổ hợp mẫu hay dùng để tạo test data cho Brand / AI Brand / Standard Category:

```json
// Case 1: brand_id != ai_brand_id (543 vs 517, cate 4)
{
  "brand_id": { "set": 543 },
  "ai_brand_id": { "set": 517 },
  "is_approved": { "set": 1 },
  "approval_date": { "set": "2024-05-14T17:00:00.000Z" },
  "standard_category_id": { "set": 4 }
}

// Case 2: brand_id == ai_brand_id (543, cate 382)
{
  "brand_id": { "set": 543 },
  "ai_brand_id": { "set": 543 },
  "is_approved": { "set": 1 },
  "approval_date": { "set": "2024-05-14T17:00:00.000Z" },
  "standard_category_id": { "set": 382 }
}

// Case 3: brand_id != ai_brand_id (522 vs 543, cate 594 hoặc 4)
{
  "brand_id": { "set": 522 },
  "ai_brand_id": { "set": 543 },
  "is_approved": { "set": 1 },
  "approval_date": { "set": "2024-05-14T17:00:00.000Z" },
  "standard_category_id": { "set": 594 }
}

// Case 4: brand_id == ai_brand_id (516, cate 691)
{
  "brand_id": { "set": 516 },
  "ai_brand_id": { "set": 516 },
  "is_approved": { "set": 1 },
  "approval_date": { "set": "2024-05-14T17:00:00.000Z" },
  "standard_category_id": { "set": 691 }
}
```

---

## 4. MongoDB Queries

### Update `detail_crawled_date`

```json
// Dạng filter/update/options
{
  "filter": { "id": "lazada_1258648486" },
  "update": { "$set": { "detail_crawled_date": "2024-05-14T17:00:00.000+00:00" } },
  "options": { "multi": true }
}

// Dạng $set ISODate trên Compass
{
  "$set": {
    "detail_crawled_date": { "$date": "2024-05-14T17:00:00.000+00:00" }
  }
}
```

### Search Regex trên MongoDB Compass

```javascript
// Tìm title chứa "Điện" trên tiki.vn
{ $and: [{ title: { "$regex": "Điện", "$options": "i" } }, { source_id: "tiki.vn" }] }

// Search LIKE trên 2 field brand_id hoặc brand_name
{
  $or: [
    { brand_id: { $regex: 'lam1', $options: 'i' } },
    { brand_name: { $regex: 'lam1', $options: 'i' } }
  ],
  version: 1717475270056,
  relationship_type: "product_item"
}

// Search kèm shard và industry_id
{
  $or: [
    { brand_id: { $regex: '3', $options: 'i' } },
    { brand_name: { $regex: '3', $options: 'i' } }
  ],
  version: 1718333789685,
  relationship_type: "product_item",
  shard: "202401",
  industry_id: 1
}
```

### Query Industry Brand & Brand Extraction

```javascript
// Industry Brand
{ version: 1718176177604, industry_id: 1, is_active: 0 }

{
  $or: [
    { brand_id: { $regex: 'lam1', $options: 'i' } },
    { brand_name: { $regex: 'lam1', $options: 'i' } }
  ],
  version: 1718176177604,
  industry_id: 1,
  is_active: 0,
  relationship_type: "product_item"
}

// Tính số lượng Brand Extraction theo pi_coverage
{ version: 1720407541844, manual_standard_category_id: 14, brand_id: "2", pi_coverage: { "$gte": 70 } }
{ version: 1721071030903, manual_standard_category_id: 2, pi_coverage: { "$gte": 70 }, is_active: 0, brand_id: "2", is_variant: true }
{ version: 1721071030903, manual_standard_category_id: 97, pi_coverage: { "$gte": 40 }, brand_id: "5727" }
```

---

## 5. Payload API & Tham số kiểm thử

### Payload tạo Brand (Postman)

```json
{
  "name": "{{brand_name}}",
  "manufacturer_id": "{{manu_id}}"
}
```

```json
[
  {
    "name": "{{brand_name}}",
    "manufacturer_id": "{{manu_id}}",
    "is_active": 0
  },
  {
    "name": "{{brand_name_update}}",
    "manufacturer_id": "{{manu_id}}",
    "is_active": 1
  },
  {
    "name": "{{brand_name_clone}}",
    "manufacturer_id": "{{manu_id3}}",
    "is_active": 0
  }
]
```

### Ghi chú bộ lọc `gift` / `abnormal` / `country_id`

- `-gift: 1`
- `-abnormal: 1` (nếu chọn thêm option thì `abnormal` mới có thêm param `%`)
- `-country_id: 0`

---

## 6. Thông tin kết nối & ID tham khảo nội bộ

- **DB/Server ghi chú:**
  - Host/Port: `54.39.243.62` / `30495` (`root` / `qF1ASZOudv`)
  - Mongo host/port: `15.235.83.111` / `27017`
- **Sample IDs / Versions đã dùng:**
  - ObjectId mẫu: `66515463b4b69800103eb0e8`
  - Version mẫu: `1717475270056`

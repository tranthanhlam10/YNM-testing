# Tổng hợp Schema các Collection / Core chính

Tài liệu tập hợp danh sách field (schema) của các collection/core chính phục vụ đối chiếu data mapping khi kiểm thử Social Crawler, SocialHeat và ECI.

---

## Mục lục

1. [Mentions Schema](#1-mentions-schema)
2. [Topic Schema (Solr)](#2-topic-schema-solr)
3. [Identity Schema](#3-identity-schema)
4. [Instagram Post Schema](#4-instagram-post-schema)
5. [YouTube Posts Schema](#5-youtube-posts-schema)
6. [Article Post Schema (News)](#6-article-post-schema-news)
7. [Product Items Schema (ECI)](#7-product-items-schema-eci)

---

## 1. Mentions Schema

```text
id
link
platform
domain
shard
id_social
id_source
id_reference
id_parent_comment
identity
identity_name
mention_type
mention_type_details
source_type
source_category
post_format
views
likes
comments
shares
haha
sad
angry
wow
heart
reaction
rating_score
engagement_total
engagement_s_c
title
search_text
search_text_exactly
sound
sound_exactly
effect
effect_exactly
attachment
link_shared
link_shared_id
link_shared_domain
created_date
updated_at
is_noisy
id_seeder
is_admin_creator
is_to_topic
closed_group
is_kol
language
country_code
```

---

## 2. Topic Schema (Solr)

### Bản đầy đủ (có `date_gmt7`, `tags`, `brand_mention`, `flag`)

```text
id
id_source
source_name
domain
id_reference
id_parent_comment
id_table
identity
identity_name
identity_gender
identity_city
identity_birthday_year
identity_job_level
identity_education_level
identity_commercial_rate
platform
mention_type
mention_type_details
man_updated_at
source_type
source_category
views
likes
comments
shares
haha
sad
angry
wow
heart
reaction
rating_score
engagement_total
engagement_s_c
title
search_text
search_text_exactly
sound
sound_exactly
effect
effect_exactly
link
link_shared
link_shared_domain
attachment
sentiment
category
categories
sentiment_auto
negative_level
created_date
date_gmt7
is_noisy
is_ignore
is_relevance
is_approved
tags
mention_tags
mention_attributes
tags_auto
tags_confident_score
competitors
updated_at
engagement_date
copied_at
last_activity
last_sentiment
flag
brand_mention
confident_score
is_sample
image
identity_created_date
cluster_id
rnd_cluster_processing_time
_version_
```

### Bản Solr Topic mới (có thêm `hidden_tags`, `sentiment_rule`, `language`, `country_code`)

```text
id
id_source
source_name
domain
id_reference
id_parent_comment
identity
identity_name
identity_gender
identity_city
identity_birthday_year
identity_job_level
identity_education_level
platform
mention_type
mention_type_details
man_updated_at
source_type
source_category
views
likes
comments
shares
haha
sad
angry
wow
heart
reaction
rating_score
engagement_total
engagement_s_c
title
search_text
search_text_exactly
sound
sound_exactly
effect
effect_exactly
link
link_shared
link_shared_domain
attachment
sentiment
categories
sentiment_auto
negative_level
created_date
is_noisy
is_ignore
is_relevance
is_approved
mention_tags
mention_attributes
hidden_tags
competitors
updated_at
engagement_date
copied_at
last_activity
last_sentiment
is_sample
image
identity_created_date
cluster_id
rnd_cluster_processing_time
sentiment_rule
language
country_code
```

---

## 3. Identity Schema

### Bản mới nhất (bao gồm no-cookie & các trường mở rộng)

```text
id
id_social
mapping_id
is_personal
page_id
platform
link
shard
domain
is_kol
fullname
first_name
middle_name
last_name
gender
fb_user_type
category
friend_count
subscriber_count
birthday_day
birthday_month
birthday_year
id_city
current_city
fb_account
hometown
phone
email
address
interested
country
zip_code
relationship_status
job_level
education_level
industry
closed_group
is_private
language
avatar
post_updated_at
post_last_date
post_no_cookie_last_date
reply_updated_at
reply_last_date
reply_no_cookie_last_date
repost_updated_at
repost_last_date
repost_no_cookie_last_date
engagement_updated_at
info_updated_at
last_crawl_followers
next_crawl_time
reply_next_crawl_time
repost_next_crawl_time
priority
created_date
updated_at
last_status
error_message
commercial_rate
tt_user_id
tt_shop_id
last_active_date
identity_join_date
last_crisis_alert_date
```

### Bản Staging (danh sách 1 dòng dùng cho tham số `fl=` của Solr)

```text
id id_social mapping_id is_personal page_id platform link shard domain is_kol fullname first_name middle_name last_name gender fb_user_type category friend_count subscriber_count birthday_day birthday_month birthday_year id_city current_city fb_account hometown phone email address interested country zip_code relationship_status job_level education_level industry closed_group is_private language avatar post_updated_at post_last_date reply_updated_at reply_last_date repost_updated_at repost_last_date engagement_updated_at info_updated_at last_crawl_followers next_crawl_time reply_next_crawl_time repost_next_crawl_time priority created_date updated_at last_status error_message commercial_rate tt_user_id
```

---

## 4. Instagram Post Schema

```text
id
id_social
title
id_source
comment_updated_at
priority
source_type
crawled_date
created_date
comment_last_date
cursor
is_kol
likes
comments
shares
views
engagement_updated_at
next_crawl_time
last_status
error_message
_version_
```

---

## 5. YouTube Posts Schema

```text
id
id_social
title
id_source
comment_updated_at
priority
source_type
crawled_date
created_date
comment_last_date
cursor
last_status
error_message
video_id
is_kol
engagement_updated_at
next_crawl_time
likes
comments
shares
views
```

---

## 6. Article Post Schema (News)

```text
id
id_category
id_social
title
id_source
country_code
id_channel
updated_date
platform
shard
link
status
state
count_failed
curr_page
options
published_date
last_have_data_date
end_page
state_reach
reach_updated_date
views_count
views_lasted
priority
likes_count
likes_lasted
shares_count
shares_lasted
comments_count
next_time_crawl
caption
```

---

## 7. Product Items Schema (ECI)

```text
abnormal
ai_brand_id
ai_brand_id_first
ai_brand_id_list
ai_brand_id_list_count
ai_category_id
ai_retraining_date
ai_cate_retraining_date
ai_count_failed
ai_failed_type
brand_id
category_id
category_level_1
city_id
count_failed
country_id
crawled_date
crawled_history
created_date
description
detail_crawled_date
failed_type
favorite_plus_store
favorite_store
gift
is_kw_gift
id
industry_id
is_ads
is_approved
approval_date
is_archive
is_crawling_active
is_flash_sale
is_manual_matched
labels
language
last_change_social_category_id
last_change_title
latest_price
latest_sell_price
latest_sold
liked_count
link
location
manual_category_id
manual_updated
missing_sold
in_buff_doubt
model_id
next_crawl_time
official
priority
product_id
product_line_id
product_status
rating_score
raw_brand_1
raw_brand_2
search_text
search_text_exactly
shop_id
shop_link
shop_name
shop_zone
social_category_id
social_id
sold_history
estimated_sold_history
sold_type
source_from
source_id
standard_category_id
manual_standard_category_id
status
stock_count
stock_status
tags
thumbnail
title
title_exactly
normalized_title
normalized_title_exactly
total_rating
tracking_id
trusted_store
updated_at
updated_by
manual_updated_at
manual_updated_by
volume_uom
volume
product_created_at
```

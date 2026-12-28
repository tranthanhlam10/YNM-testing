# Luồng crawl X hashtag:keyword to detail (reply)

ynm-cl-x-post-from-reply-serivce-testing

ynm-cl-x-keyword-post-web-non-crs-srv-testing

ynm-cl-x-keyword-post-web-crit-srv-testing

ynm-cl-x-keyword-post-web-crs-srv-testing

ynm-cl-x-keyword-post-comm-web-non-crs-srv-testing

ynm-cl-x-keyword-post-comm-web-crit-srv-testing

ynm-cl-x-keyword-post-comm-web-crs-srv-testing

ynm-cl-x-hashtag-post-web-non-crs-srv-testing

ynm-cl-x-hashtag-post-web-crit-srv-testing

ynm-cl-x-hashtag-post-web-crs-srv-testing

ynm-cl-x-hashtag-post-comm-web-non-crs-srv-testing

ynm-cl-x-hashtag-post-comm-web-crit-srv-testing

ynm-cl-x-hashtag-post-comm-web-crs-srv-testing

ynm-cl-x-post-service-testing

ynm-cl-x-user-identity-country-service-testing

ynm-cl-x-crawling-loader-service-testing

Câu regex

^(?:(?:dev|testing|staging|production)\.)?cl\.(?:x\.(?:hashtag_posts_.*|keyword_posts_.*|posts_(?:crawling_sources|crawling_requests|crawled_sources)|posts_from_reply_by_cookie_(?:crawled|crawling).*|identity_countries|invalid_data_crawling_sources)|(?:mentions_2_solr_mentions|posts_2_solr_x_posts|posts_2_mongo_x_posts|replies_2_mongo_x_replies|identities_2_solr_identities|identities_2_redis_identities|identities_finished_sources)(?:_LamTT)?)$|cl.x.identity_countries

Câu query của X:

token
platform = "x" AND status = "ACTIVE" AND country = "VN"

proxy
crawler_type = "LamTT_X"

- name: RESOLVER_IS_DETECT_COUNTRY
              value: 'true'

Data test:

```json
{
    "delay_time_rules": [
      {
        "lte": 72,
        "delay": 18
      },
      {
        "lte": 144,
        "delay": 24
      },
      {
        "lte": 999999999,
        "delay": 48
      }
    ],
    "retries": 0,
    "id": "2081374730418794496",
    "type": 1,
    "last_data_date": "2025-08-24T06:47:16.952Z",
    "default_data_duration": "2025-08-24T06:47:16.952Z",
    "platform": 11,
    "country_code": "VN",
    "from_date": "1756018036",
    "to_date": "1787554036",
    "createdBy": "XPostCrawlingLoader"
  }
```

```json
  {
    "delay_time_rules": [
      {
        "lte": 72,
        "delay": 18
      },
      {
        "lte": 144,
        "delay": 24
      },
      {
        "lte": 999999999,
        "delay": 48
      }
    ],
    "retries": 0,
    "id": "2573450536",
    "type": 1,
    "last_data_date": "2025-08-24T06:47:16.952Z",
    "default_data_duration": "2025-08-24T06:47:16.952Z",
    "platform": 11,
    "country_code": "VN",
    "from_date": "1756018036",
    "to_date": "1787554036",
    "createdBy": "XPostCrawlingLoader"
  }
```

```json
{
  "id_keyword": 43028,
  "keyword": "messi",
  "id_platform": 11,
  "id_process": 3433,
  "is_critical": 1,
  "is_analyze": 0,
  "crawling_type": "crisis_tracking",
  "source": "graph",
  "is_first_crawl": 0,
  "last_data_date": "2026-10-09T06:39:00.000Z",
  "id_last_crawling": 136668,
  "tag_id": null,
  "country": "VN"
}
```

```json
{
  "id_keyword": 43028,
  "keyword": "ronaldo",
  "id_platform": 11,
  "id_process": 3433,
  "is_critical": 1,
  "is_analyze": 0,
  "crawling_type": "crisis_tracking",
  "source": "graph",
  "is_first_crawl": 0,
  "last_data_date": "2026-10-07T06:39:00.000Z",
  "id_last_crawling": 136668,
  "tag_id": null,
  "country": "VN"
}
```

  {"id_keyword":42676,"keyword":"","id_platform":11,"id_process":3459,"is_critical":0,"is_analyze":0,"crawling_type":"crisis_tracking","source":"graph","is_first_crawl":0,"last_data_date":"2026-08-11T03:39:00.000Z","id_last_crawling":136006,"tag_id":null,"country":"VN"}

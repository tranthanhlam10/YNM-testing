# Luồng Thread Post Engagement của Huy


## Scope

- Hiện tại lần này thì crawl các thông tin engagement theo batch để tiết kiệm token, thay vì việc crawl từng cái như trước


- Những service cần test: Builder/Crawler/Resolver


## Câu lệnh chạy


1. RabbitMQ

(dev|testing|staging|production).cl.tr.posts_finished_sources$|(dev|testing|staging|production)(_+)?.cl.tr.post_engagements_socialtrend_(crawled|crawling)|app.socialheat.topic_posts_engagement$|app.socialheat.topic_posts_engagement_LamTT

2. K8s


ynmpdp-6367-testing-ynm-crawler-empty

kubectl get pods -n crawler-testing | grep ynmpdp-6367-testing-ynm-crawler-empty

kubectl exec -it ynmpdp-6367-testing-ynm-crawler-empty-798b449f95-fvwjr -n crawler-testing -- sh



kubectl get pods -n crawler-testing | grep ynmpdp-6356-testing-ynm-crawler-empty


ynmpdp-6356-testing-ynm-crawler-empty-5877f5c6c5-2kndx



ynmpdp-6356-testing-ynm-crawler-empty-6b58bd648f-x67gm

kubectl exec -it ynmpdp-6356-testing-ynm-crawler-empty-6b58bd648f-x67gm -n crawler-testing -- sh


export TIKTOK_USER_MONTHLY_PROFILE_CRAWLING_LOADER_ENABLE=true
export THREADS_IDENTITY_CRAWLING_LOADER_ENABLE=true
export THREADS_FOLLOWERS_CRAWLING_LOADER_ENABLE=true

yarn start --scope=@ynm/cl-crawling-loader-service

3. Câu lệnh chạy

export HTTP_PORT=9999

export lOG_LEVEL=debug

 export FACEBOOK_MODULE_ENABLED=true

export PAGE_COMMENT_CRAWLING_LOADER_ENABLE=true
export PAGE_PRIORITY_COMMENT_CRAWLING_LOADER_ENABLE=false
export PAGE_HIGH_PRIORITY_COMMENT_CRAWLING_LOADER_ENABLE=false

yarn start --scope=@ynm/cl-crawling-loader-service


- Loader


export NODE_ENV=testing
   
export HTTP_PORT=9998
export GRPC_PORT=9011
 
export THREAD_MODULE_ENABLED=true
export THREADS_POST_ENGAGEMENT_SOCIALTREND_CRAWLING_LOADER_ENABLE=true
 
export LOG_LEVEL=debug
    
export RABBIT_HEARTBEAT=10
      
yarn start --scope=@ynm/cl-crawling-loader-service


- Crawler


export NODE_ENV=testing
   
export HTTP_PORT=9999
export GRPC_PORT=9011
  
export PROXY_MANAGER_SERVICE_PORT=9011
export TOKEN_MANAGER_SERVICE_PORT=9011
  
export CRAWLER_CONFIG_CRAWLING_SOURCE_QUEUE=cl.tr.post_engagements_socialtrend_crawling_sources
export CRAWLER_CONFIG_CRAWLING_REQUEST_QUEUE=cl.tr.post_engagements_socialtrend_crawling_requests
export CRAWLER_CONFIG_CRAWLED_SOURCE_EXCHANGE=cl.tr.crawled_source
export CRAWLER_CONFIG_CRAWLED_SOURCE_QUEUE=cl.tr.post_engagements_socialtrend_crawled_sources
export CRAWLER_CONFIG_CRAWLED_SOURCE_ROUTING_KEY=cl.10.*.*.post_engagements_socialtrend
export CRAWLER_CONFIG_RESOLVED_SOURCE_EXCHANGE=cl.resolved_source
export CRAWLER_CONFIG_RESOLVED_SOURCE_ROUTING_KEY=cl.10.*.*.post_engagements_socialtrend
export CRAWLER_CONFIG_RESOLVED_DATA_EXCHANGE=cl.resolved_data
export CRAWLER_CONFIG_PROXY_CRAWLER_TYPE=LamTT_TR
export CRAWLER_CONFIG_TOKEN_CRAWLER_TYPE=TR_IDENTITY_CRAWLER
  
export BUILDER_BATCH_SIZE=10
export BUILDER_CONCURRENCY=5
export BUILDER_WAIT_FOR_BATCH=true
export BUILDER_ENABLE=true
          
export CRAWLER_BATCH_SIZE=1
export CRAWLER_CONCURRENCY=1
export CRAWLER_ENABLE=false
         
export RESOLVER_BATCH_SIZE=1
export RESOLVER_CONCURRENCY=1
export RESOLVER_MAX_RETRIES=3
export RESOLVER_ENABLE=true
  
export LOG_LEVEL=debug
    
export RABBIT_HEARTBEAT=10
      
yarn start --scope=@ynm/cl-tr-post-engagement-crawler-service





4. Các câu query và REDIS


token: crawler_type LIKE "%TR_IDENTITY_CRAWLER%" AND  status = "ACTIVE" AND country = "VN" AND platform = "threads"


proxy: crawler_type = "LamTT_X"

ynm-cl-tr-post-engagement-socialtrend-service
LAMTT_TR
TR_SOURCE_POST_CRAWLER



5. Data test
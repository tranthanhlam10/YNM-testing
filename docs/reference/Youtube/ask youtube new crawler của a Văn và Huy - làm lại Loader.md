# Task youtube new crawler của a Văn và Huy

+ ynm-cl-yt-priority-post-service
+ ynm-cl-yt-post-auto-crisis-service
+ ynm-cl-yt-crawling-loader-service


+ ynm-cl-yt-post-service


YT_POST_FROM_KEYWORD_CRAWLER




YoutubePostAutoCrisisCrawlingLoader
YoutubePostCrawlingLoader
YoutubePriorityPostCrawlingLoader


Câu regex rabbitMQ:

^testing\.cl\.(yt\.posts_(crawling_sources(_next_pages)?|crawling_requests|crawled_sources)|mentions_2_solr_mentions|posts_2_mongo_yt_posts|identities_finished_sources)$|yt.posts_auto_crisis|yt.priority_posts|cl.mentions_2_solr_mentions_LamTT|cl.identities_finished_sources_LamTT|cl.posts_2_mongo_yt_posts_LamTT



Note: 

Hiện tại nếu không có post_last_date ở identity_youtube thì lấy last_data_date = Now - 1 năm




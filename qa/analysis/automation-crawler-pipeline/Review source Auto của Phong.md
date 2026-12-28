
# Review lại bản fix của Phong



1. Data

- Hiện tại vẫn dùng lại logic đăng kí cũ bản team QC -> team QC sẽ handle chỗ này, đã có solution

- Chưa có cơ chế kiểm tra data đã tồn tại trên Database trước khi seed

- ❯ tests/backend-workers.spec.ts (13 tests | 1 failed | 12 skipped) 238126ms
   × Backend Service Suite: [crawler-loader] > [TC_DIRECT_X_POST_001] Seed 5 X Posts into MongoDB, run custom process on K8s Pod and verify 5 messages on fixed testing.* queue 238026ms
     → Timed out after 120000ms waiting for readyLog "LOADER_AUTOMATION_READY".
Log tail:
LOADER_AUTOMATION_BOOTSTRAPPING run-direct-proc-mxipxd9m-4451 {"loaderClassName":"XPostCrawlingLoader","rawLoaderClassPath":"/app/dist/x-loader/core/loaders/post/post.crawling-loader","rawLoaderModulePath":"/app/dist/x-loader/x-crawling-loader.module","envPrefix":"X_POST_CRAWLING_LOADER","sourceBackend":"mongo","sourceCollection":"identity_crawling"}
LOADER_AUTOMATION_DIST_ROOTS ["/app/dist"]


⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯ Failed Tests 1 ⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯

 FAIL  tests/backend-workers.spec.ts > Backend Service Suite: [crawler-loader] > [TC_DIRECT_X_POST_001] Seed 5 X Posts into MongoDB, run custom process on K8s Pod and verify 5 messages on fixed testing.* queue
Error: Timed out after 120000ms waiting for readyLog "LOADER_AUTOMATION_READY".
Log tail:
LOADER_AUTOMATION_BOOTSTRAPPING run-direct-proc-mxipxd9m-4451 {"loaderClassName":"XPostCrawlingLoader","rawLoaderClassPath":"/app/dist/x-loader/core/loaders/post/post.crawling-loader","rawLoaderModulePath":"/app/dist/x-loader/x-crawling-loader.module","envPrefix":"X_POST_CRAWLING_LOADER","sourceBackend":"mongo","sourceCollection":"identity_crawling"}
LOADER_AUTOMATION_DIST_ROOTS ["/app/dist"]


-> Hiện tại chạy 1 case bất kì đã vẫn bị lỗi




2. Frontend

- Chưa có cơ chế retry fail testcases

- Ở test UI cũng chưa có các hàm helper cho cơ chế seed data chủ động

- Vẫn còn 1 số Bug chưa giải quyết -> Ví dụ như cơ chế wait mới thêm đang bị lủng -> Dev cần phải reseach thêm về wait trong testing

- Chưa thể chạy/setup được những cases phức tạp


-> Hiện tại bên Giang đã phát triển 1 Claude skill để test FE -> Chỗ này cần compare giữa 2 skills


3. Điều cần team app làm tiếp theo

- Refactor lại đúng kiến trúc đã define

- Giang sẽ handover và đều chỉnh lại logic đăng kí ở backend và thêm các improve mà team QC đã phát triển trong quá trình chạy thực tế source 

- Về phần FE thì team sẽ review, sau đó nhờ các QC manual khác thêm testcases -> Nếu như kiến trúc đã dựng xong, thì bên QC có thể fix bug đc nhờ AI



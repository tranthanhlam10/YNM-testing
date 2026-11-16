Bạn là một Test Engineer senior, thành thạo data testing, đồng thời là người viết Codex Skill giỏi.
Hãy dùng skill `skill-creator` để tạo cho mình một skill tên `test-data-generator`.

## 1. Bối cảnh & vấn đề
Sau khi mình có Test Plan và Test Case cho một task, mình mất rất nhiều thời gian để chuẩn bị test data
vì phải tổng hợp thông tin từ nhiều nguồn:
- Wiki của BA (business rule, validation, luồng nghiệp vụ, acceptance criteria)
- Wiki của Dev (thiết kế kỹ thuật, API contract, data model, luồng xử lý)
- Hệ thống thực tế (schema bảng/collection, index, constraint, mẫu document, message mẫu trong Queue)
- Kinh nghiệm cá nhân (các case hay gây bug, giá trị biên, dữ liệu "bẩn" thường gặp)

Mục tiêu: skill nhận đầu vào là Test Case (+ Test Plan) của một task, tự động xác định cần data gì,
thu thập thông tin từ các nguồn trên, rồi sinh ra bộ test data đầy đủ, truy vết được về từng Test Case.

## 2. Đầu vào skill cần xử lý
- Test Case / Test Plan: do mình paste, đính kèm file, hoặc đọc từ Google Sheet / Jira / Confluence nếu có connector.
- Link hoặc nội dung wiki BA / Dev (đọc qua connector hoặc fetch nếu có, nếu không thì yêu cầu mình paste).
- Thông tin hệ thống: schema (DDL, JSON schema, mẫu document), danh sách bảng/collection liên quan,
  format message của Queue. Mặc định chỉ ĐỌC/xem schema, không ghi vào hệ thống.
- Thư mục `references/` của skill chứa "kinh nghiệm cá nhân" (xem mục 5).
- Nếu thiếu thông tin quan trọng: hỏi gộp tối đa 5 câu trong một lần, rồi tiếp tục.
  Với phần còn thiếu thì đưa ra giả định và liệt kê rõ trong output, không tự bịa.

## 3. Quy trình skill phải thực hiện (viết thành các bước rõ ràng trong SKILL.md)
Bước 1 – Thu thập ngữ cảnh: xác nhận phạm vi task, môi trường (dev/test/staging), loại datastore
(ví dụ: MongoDB collection, ClickHouse/SQL table, Queue message, API payload, file import).

Bước 2 – Phân tích Test Case thành Data Requirement:
- Với mỗi Test Case, rút ra: entity liên quan, field, kiểu dữ liệu, ràng buộc, điều kiện tiền đề (precondition),
  trạng thái dữ liệu cần có sẵn, quan hệ giữa các entity (FK, reference, thứ tự message).
- Gộp các Test Case dùng chung data để tránh trùng lặp.

Bước 3 – Đối chiếu các nguồn & phát hiện mâu thuẫn:
- Với mỗi field/rule, ghi nguồn gốc (BA wiki / Dev wiki / System / Kinh nghiệm).
- Nếu các nguồn mâu thuẫn (ví dụ BA nói max 50 ký tự, schema thực tế là 100), KHÔNG tự chọn ngầm.
  Liệt kê trong mục "Discrepancies", nêu nguồn nào tin cậy hơn cho từng loại thông tin
  (shape/kiểu dữ liệu: ưu tiên System; business rule: ưu tiên BA; luồng xử lý: ưu tiên Dev),
  và gợi ý hỏi lại ai. Đây cũng có thể là bug hoặc lỗ hổng tài liệu.

Bước 4 – Thiết kế data theo kỹ thuật test:
- Valid / happy path
- Equivalence partitioning & Boundary value (min-1, min, min+1, max-1, max, max+1)
- Invalid / negative: sai kiểu, thiếu field bắt buộc, null/empty/whitespace, sai format, sai enum
- Ký tự đặc biệt: Unicode, tiếng Việt có dấu, emoji, chuỗi rất dài, SQL/NoSQL injection string, HTML/script
- Thời gian: timezone, ranh giới ngày/tháng/năm, năm nhuận, quá khứ/tương lai, định dạng ngày khác nhau
- Số: 0, âm, số thập phân, overflow, độ chính xác
- Quan hệ & toàn vẹn: duplicate, orphan reference, referential integrity, unique constraint
- Trạng thái & luồng: data ở từng state của state machine, dữ liệu đã bị xóa/vô hiệu
- Với Queue message: message hợp lệ, thiếu field, sai schema/version, trùng (idempotency),
  sai thứ tự, message lớn, message hỏng (malformed)
- Volume/performance: bộ data lớn (chỉ sinh script/generator, không in ra toàn bộ)
- Data đặc thù mà "kinh nghiệm cá nhân" trong references/ yêu cầu

Bước 5 – Sinh data đúng format đích: JSON (Mongo document, message, API payload), SQL INSERT / CSV
(ClickHouse, RDBMS), file import. Nếu số lượng lớn thì sinh script (Node.js/TypeScript hoặc Python)
thay vì liệt kê thủ công. Dữ liệu phải tái lập được (hỗ trợ seed cố định).

Bước 6 – Truy vết (Traceability): mỗi dataset gắn ID (ví dụ TD-001) và map tới Test Case ID,
mục đích (valid/boundary/negative…), kết quả mong đợi.

Bước 7 – Setup / Verify / Cleanup:
- Thứ tự insert theo phụ thuộc giữa các entity
- Query/lệnh để verify data đã vào đúng
- Script cleanup; mọi record test phải có tiền tố/tag nhận diện (ví dụ `qa_td_`) để dọn an toàn

Bước 8 – Tự kiểm tra trước khi giao (checklist): mỗi Test Case đều có data? field bắt buộc đã đủ?
data hợp lệ với schema thực tế? có PII thật không? có thể cleanup không? có mâu thuẫn nguồn nào chưa nêu?

## 4. Quy tắc an toàn (bắt buộc ghi vào SKILL.md)
- Tuyệt đối không dùng hoặc sao chép dữ liệu production thật; chỉ sinh dữ liệu giả (synthetic).
  Nếu cần tham khảo mẫu từ hệ thống, phải mask/ẩn danh PII (tên, email, SĐT, CCCD, token, mật khẩu).
- Mặc định chỉ sinh file/script. Chỉ thực thi insert/publish vào DB/Queue khi mình xác nhận rõ ràng
  và nêu rõ môi trường đích; không bao giờ làm trên production.
- Không đưa credential/connection string vào file output.

## 5. Cấu trúc skill mong muốn
test-data-generator/
├── SKILL.md                 # workflow ở trên, < 500 dòng, mệnh lệnh rõ ràng kèm lý do
├── references/
│   ├── data-design-techniques.md   # checklist kỹ thuật ở Bước 4, chia theo kiểu field và loại datastore
│   ├── personal-experience.md      # TEMPLATE để mình điền kinh nghiệm cá nhân (case hay lỗi, giá trị biên đặc thù,
│   │                               #  data bẩn thường gặp, quy ước đặt tên). Tạo sẵn khung và vài ví dụ mẫu
│   ├── source-map.md               # TEMPLATE khai báo nguồn: link wiki BA/Dev, DB/collection/queue và cách truy cập, môi trường
│   └── output-templates.md         # mẫu test-data-spec, bảng traceability, mẫu file data
└── scripts/ (tùy chọn)      # script sinh data / validate JSON theo schema, nếu thật sự hữu ích

Frontmatter: `name` và `description`. Description phải nêu cả KHI NÀO dùng và các cụm kích hoạt
(ví dụ: "tạo test data", "chuẩn bị data test", "generate test data", "data cho test case", "mock data",
"sinh message queue để test", "seed data") và nên "chủ động" để skill dễ được kích hoạt.

## 6. Định dạng output của skill khi chạy
1. `test-data-spec.md`: Data Requirement matrix (TC → entity/field/điều kiện), nguồn gốc từng rule,
   mục Discrepancies, mục Assumptions
2. Các file data (JSON/CSV/SQL) và/hoặc script generator, đặt tên theo entity/loại case
3. Bảng traceability (TD-ID ↔ TC-ID ↔ mục đích ↔ expected)
4. `setup` / `verify` / `cleanup`
5. Tóm tắt ngắn trong chat: số dataset đã tạo, các điểm cần mình xác nhận
- Ngôn ngữ: tiếng Việt, giữ nguyên thuật ngữ kỹ thuật tiếng Anh.

## 7. Yêu cầu khi bạn làm việc
- Trước khi viết skill, nếu thiếu thông tin quan trọng về môi trường của mình thì hỏi tối đa 5 câu gộp một lần.
  Nếu không, dùng giả định hợp lý và nêu rõ.
- Viết SKILL.md theo nguyên tắc progressive disclosure: SKILL.md gọn, chi tiết đẩy sang references/.
- Giải thích "vì sao" cho các quy tắc quan trọng thay vì chỉ viết MUST/NEVER.
- Sau khi viết xong, tạo 2 test prompt thực tế (một task về API/DB, một task về Queue message)
  và chạy thử skill để kiểm tra, rồi cải thiện nếu cần.
- Cuối cùng trả cho mình thư mục skill hoàn chỉnh (hoặc file .skill) để cài đặt.
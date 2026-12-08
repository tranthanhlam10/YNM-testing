# Dynamic Field (EcomHeat) — Tổng hợp tài liệu BA

> Bản gộp nguyên văn từ `product-ai-docs`, nhánh `feature/dynamic-field` (commit `a1f5060c`), thư mục `EcomHeat/specs/07-dynamic-field/` (`business-specs/` và `working-specs/`). Không chỉnh sửa nội dung, chỉ đổi đường dẫn link tương đối sang link GitLab.
> Ngày tổng hợp: 07/12/2026

## Mục lục

- [Phần 1 — PRD-07 Dynamic Field Product Management](#prd-07)
- [Phần 2 — FRD 07-F01 Dynamic Field on Product Management & Sync](#frd-07-f01)
- [Phần 3 — Brainstorm Summary](#brainstorm)
- [Phần 4 — Review PRD-07](#review-prd-07)
- [Phần 5 — Review FRD 07-F01](#review-frd-07-f01)
- [Phần 6 — Cross-review PRD-07](#cross-review)

---

<a id="prd-07"></a>

# Phần 1 — PRD-07

> Nguồn: [business-specs/PRD-07-dynamic-field-product-management.md](https://git.portal.younetmedia.com/YNM/product-ai-docs/-/blob/feature/dynamic-field/EcomHeat/specs/07-dynamic-field/business-specs/PRD-07-dynamic-field-product-management.md)

# PRODUCT REQUIREMENT DOCUMENT (PRD)

## Dynamic Field — Gắn thuộc tính đơn trị cho Product Item bằng field thay cho nhóm label

> YouNet Media · EcomHeat · Product Management

> 🤖 **AI-First Notice**
> PRD này là document duy nhất ở product level — gồm cả Why + Who + What.
> BA cần đảm bảo: (1) Không dùng từ mơ hồ như "tốt", "nhanh", "dễ dùng".
> (2) Mọi term domain phải khớp với **Glossary (S10)** — mục S10 đặt **sau S9**, trước S11. (3) Feature List phải có Feature ID chuẩn.

---

## Thông tin tài liệu

| Field | Value |
|---|---|
| PRD ID | PRD-07 |
| Sản phẩm | EcomHeat |
| PM Owner | NhungNTC |
| BA Owner | NhungNTC |
| Version | 1.11 |
| Status | Ready for Review |
| Ngày cập nhật | 01/12/2026 |
| Context liên quan | [`_brainstorm-dynamic-field-product-management.md`](#brainstorm) — so sánh 3 giải pháp, tiêu chí duyệt TC-1 / TC-2. Đã đồng bộ theo PRD này ngày 09/10/2026; hai file lệch nhau thì lấy theo PRD<br>[`_context/glossary/ecommerce.md`](https://git.portal.younetmedia.com/YNM/product-ai-docs/-/blob/feature/dynamic-field/_context/glossary/ecommerce.md)<br>[PRD-03 QC Duplicate Label](https://git.portal.younetmedia.com/YNM/product-ai-docs/-/blob/feature/dynamic-field/EcomHeat/specs/03-qc-duplicate-label/PRD-03-qc-duplicate-label.md) — kiểm tra trùng label theo prefix (go-live 21/09/2026)<br>[02-F01 Exclude Locked Industries](https://git.portal.younetmedia.com/YNM/product-ai-docs/-/blob/feature/dynamic-field/EcomHeat/specs/02-lock-industry-sync/02-F01-exclude-locked-industries-sync.md) — Sync Mode trên Report Synchronization |
| FRD / Feature Spec | [07-F01 Dynamic Field on Product Management & Sync](#frd-07-f01) — 1.7 Ready for Review (01/12/2026)<br>07-F02 Label Migration & Downstream — chưa có file |
| Prototype | 📑 [dynamic-field-product-management.html](https://git.portal.younetmedia.com/YNM/product-ai-docs/-/blob/feature/dynamic-field/EcomHeat/prototype/07-dynamic-field/dynamic-field-product-management.html) |

---

# PHẦN 1: WHY + WHO (đã confirm 15/09/2026)

---

## S1. Product Vision

ECI Data gắn các thuộc tính đơn trị của Product Item (Pack Size, Base Size, …) bằng **dynamic field** có kiểu dữ liệu riêng, thay cho nhóm label. Mỗi PI giữ đúng **1 value trên 1 field**, nên ECI lọc và QC thẳng theo field thay vì check từng label trong nhóm, và Product xuất report không còn phải convert tên label thành cột.

Product mở field mới khi request đạt 2 tiêu chí duyệt, không phải đi full cycle define → dev → QC → release cho từng field. Hướng tới: mọi thuộc tính đơn trị dùng chung cho khách hàng đều quản lý bằng field, value field đồng bộ xuống record doanh số tuần / tháng qua sync, còn extract data và Looker đọc value field trực tiếp trên PI.

---

## S2. Problem Statement

| # | Câu hỏi | Trả lời |
|---|---|---|
| 1 | **User đang gặp vấn đề gì?** | **ECI Data** dùng **label** để biểu diễn thuộc tính đơn trị (size tã/bỉm, pack size). Hệ thống **không chặn** một PI gắn nhiều label cùng nhóm (vd cùng lúc Size S và Size M) — lỗi xảy ra **không có cảnh báo**. Nhóm lớn nhất là **Pack Size ~900 label**.<br>**Product** khi xuất report phải **convert tên label thành cột đơn trị**. PI gắn > 1 label cùng nhóm làm bước convert **lỗi**.<br>Mỗi đợt xuất report có khoảng **200 PI lỗi / category**, nằm rải rác ở nhiều period. Truy ra data sai mất **1–2 giờ / đợt**. |
| 2 | **Hiện tại họ giải quyết thế nào?** | ECI QC thủ công trên Product Management — khoảng **nửa ngày / nhóm**. Họ bắt buộc check **toàn bộ label** trong nhóm rồi sửa tay từng PI.<br>Product dò lại từng PI lỗi convert trên các period khi xuất report.<br>Từ 21/09/2026 có thêm 03-F01 Label Validation: quét trùng theo prefix tên label **sau khi** đã gắn, xuất file vi phạm để ECI sửa tay. |
| 3 | **Tại sao cách đó chưa đủ?** | (1) Check toàn bộ label trong nhóm và sửa tay → **vẫn sai sót**. Lỗi lọt qua QC đi thẳng xuống report.<br>(2) Mỗi đợt xuất report, Product vẫn phải convert label → cột và mất 1–2 giờ truy lỗi, vì dữ liệu gốc không có ràng buộc 1 PI = 1 value.<br>(3) Label không ép kiểu dữ liệu. Value dạng số (pack size) vẫn là chuỗi tên label, không lọc được theo khoảng giá trị.<br>(4) Mọi cách kiểm tra đều chạy **sau khi** dữ liệu đã lưu — lỗi vẫn phát sinh, chỉ bị phát hiện muộn.<br>(5) Làm field cứng cho từng thuộc tính thì mỗi field đi full cycle define → dev → QC → release. Với nhu cầu dự kiến **2–3 field / quý**, chi phí dev cộng dồn theo từng field. |

---

## S3. Target Users & Personas

Persona lấy từ brainstorm và vận hành ECI Data ở PRD-03 (EcomHeat overview chưa có catalog persona). Không có persona riêng phía extract data / Looker.

Overview EcomHeat ghi team P&R là team phát triển sản phẩm. Trong PRD này, persona Product — P&R là **người dùng Product Management với vai trò quản trị thuộc tính**: duyệt mở field và dùng value field cho report giao khách.

| Persona | Mô tả / Role | Pain Point chính | View trên sản phẩm |
|---|---|---|---|
| ECI Data member | Thành viên ECI Data Team (~11 người, mỗi người phụ trách 1 industry on-track). Verify, mapping và gắn thuộc tính cho PI — từng PI lẫn hàng loạt. | QC mất ~nửa ngày / nhóm, phải check toàn bộ label và sửa tay nên vẫn sót. Gắn nhầm 2 label cùng nhóm không bị cảnh báo. | Thấy toàn bộ PI trên Product Management. Xem hoặc gắn / sửa / gỡ value field tùy quyền được cấp (S9). |
| PM / BA nội bộ (Product — P&R) | Quản lý governance nhóm thuộc tính sản phẩm. Duyệt request mở field mới theo TC-1 / TC-2. Chịu trách nhiệm số liệu extract data và Looker giao khách. | Mỗi đợt xuất report phải convert tên label thành cột đơn trị. PI gắn > 1 label làm convert lỗi (~200 PI / category / đợt), truy lỗi mất 1–2 giờ. Mở field cứng thì chu kỳ dài. | Duyệt request mở field qua ticket, ngoài màn hình. Trên Product Management có view như ECI theo quyền được cấp. |

---

## S4. Value Proposition

| Persona | Before (hiện tại) | After (dùng feature) | Metric đo lường |
|---|---|---|---|
| ECI Data member | QC nhóm Pack Size **~nửa ngày**: check toàn bộ ~900 label, sửa tay từng PI, vẫn sót. PI gắn trùng label cùng nhóm không bị chặn. | Gắn value cho field trên từng PI hoặc hàng loạt. Hệ thống ép kiểu value, mỗi PI chỉ giữ 1 value / field. Lọc thẳng theo field (khoảng giá trị, PI chưa gắn) để QC. | Effort QC: **≤ 1 giờ cho toàn bộ các nhóm thuộc tính** đã chuyển sang field; verify **100%** PI bằng lọc theo field.<br>Tỷ lệ PI có > 1 value trên cùng một field: **0%**.<br>Migrate > 1.000 label của các nhóm thuộc tính go-live sang value field: **100%** đúng mapping trên các PI **chỉ gắn 1 label** của nhóm, có đối chiếu. |
| PM / BA nội bộ (Product — P&R) | Mỗi đợt xuất report convert tên label thành cột đơn trị; ~200 PI lỗi convert / category, truy lỗi **1–2 giờ / đợt**. Mỗi field cứng đi full cycle define → dev → QC → release. | Value field đã là cột đơn trị — xuất report không cần convert label. Field mới mở theo 2 tiêu chí duyệt, dùng được ngay trên Product Management. Extraction và Looker đọc value field trực tiếp trên PI. | **0** PI lỗi convert do gắn > 1 value trên nhóm thuộc tính đã chuyển sang field.<br>Thời gian truy lỗi data mỗi đợt xuất report: **0 giờ**.<br>Product xét duyệt một ticket mở field: **< 2 giờ làm việc** từ lúc nhận ticket.<br>Dev mở field ở database: **< 2 giờ làm việc** từ lúc nhận request đã duyệt — mở xong là dùng được trên Product Management.<br>Đáp ứng nhu cầu mở **2–3 field / quý**. |

---

# PHẦN 2: WHAT

---

## S5. Goals & Success Metrics

| Goal (Business / Product) | Success Metric (đo được) | Target |
|---|---|---|
| Giảm effort QC thuộc tính của ECI | Thời gian ECI QC toàn bộ các nhóm thuộc tính đã chuyển sang field. Đo bằng cách ECI ghi thời gian QC 4 field go-live ở **kỳ QC đầu tiên sau Phase 1**, khi value đã được migrate từ label | **≤ 1 giờ cho toàn bộ các nhóm**; **100%** PI trong phạm vi được verify bằng lọc theo field |
| Enforce 1 PI = 1 value / thuộc tính | Số PI mang > 1 value trên cùng một dynamic field | **0** — ràng buộc nằm ở cấu trúc field, không phụ thuộc QC |
| Bỏ bước convert label → cột khi xuất report | Số PI lỗi convert và thời gian truy lỗi mỗi đợt xuất report, trên nhóm thuộc tính đã chuyển sang field | **0 PI lỗi**, **0 giờ** truy lỗi — đo từ đợt extraction Nestle, Danone và Looker Enfa đầu tiên sau Phase 1, trên dữ liệu từ thời điểm có dynamic field trở đi. Dữ liệu các period trước đó vẫn convert label |
| Mở field theo nhu cầu ECI & khách hàng | Thời gian Product xét duyệt một ticket · thời gian Dev mở field sau khi duyệt · số field mở mỗi quý | Xét duyệt **< 2 giờ làm việc** / ticket · Dev mở field **< 2 giờ làm việc** / request đã duyệt · đáp ứng **2–3 field / quý** |
| Chuyển các thuộc tính go-live khỏi label | Tỷ lệ PI đang gắn label của các nhóm go-live được migrate đúng sang value field | **100%** đúng mapping trên các PI **chỉ gắn 1 label** của nhóm, xác nhận trong **1 tuần** đối chiếu trước khi xóa label. PI gắn > 1 label cùng nhóm hoặc gắn label lỗi không tính vào metric — đi vào danh sách đối chiếu (S6) |

### Non-Goals (Không làm trong scope này)

- Không dùng dynamic field cho thuộc tính **đa trị** (một PI có nhiều giá trị cùng lúc) — vẫn dùng label (TC-2).
- Không mở field chỉ có nghĩa với **một ngành hàng / một khách hàng** (TC-1).
- Không thay label cho mọi nhóm label hiện có — chỉ nhóm thuộc tính đạt TC-1 / TC-2 mới chuyển.
- Không lưu và không hiển thị **đơn vị đo** của value — đơn vị do ECI quy ước theo từng field.
- Không bỏ bước convert label cho dữ liệu các period **trước** thời điểm có dynamic field — các period này vẫn convert label như hiện tại.
- Không chặn gắn trùng label cùng nhóm tại lúc ghi — nhóm label chưa chuyển sang field vẫn QC bằng 03-F01 Label Validation.

---

## S6. Scope

### ✅ IN SCOPE (làm lần này)

- **Quy trình mở field (governance)** — không có màn hình:
  - (1) ECI có nhu cầu mở field → tạo ticket service gửi Product Team.
  - (2) Product Team xét điều kiện mở field theo TC-1 / TC-2, trong **< 2 giờ làm việc** kể từ lúc nhận ticket.
    - Không đạt → trả ticket cho requestor.
    - Đạt → duyệt và đẩy request mở field lên nhóm **ECI - Data request**.
  - (3) Dev Team mở field ở database, trong **< 2 giờ làm việc** kể từ lúc nhận request đã duyệt.
  - (4) Mở xong ở database là field dùng được ngay trên Product Management.
- **4 field go-live đợt đầu:** `Pack Size` (Number) · `Base Size` (Number) · `Bundle` (Number) · `Pack Type` (Text).
- **Kiểu field Number:**
  - Nhận số từ **0 đến 1.000.000**, dùng chung cho mọi field Number. Value `0` hợp lệ và khác với trống.
  - **Không giới hạn số chữ số thập phân** (chốt cập nhật 25/11/2026 theo Phương án 2), nhận mọi số thực trong khoảng 0 – 1.000.000 có dạng `<chữ số>` hoặc `<chữ số>.<chữ số>` (nhận `1.505`, `0.12345`...). Bỏ số 0 thừa ở cuối khi lưu (dạng số tối giản: `1.500` lưu thành `1.5`).
  - Dấu chấm là dấu thập phân duy nhất, phải có chữ số ở **cả hai bên** dấu chấm — `.5` · `5.` **không nhận**. Value có **dấu phẩy** ở bất kỳ vị trí nào thì **không nhận** (`1,5` · `1,500` · `1,500.5`).
  - Value là **giá trị số**, không phải chuỗi đã gõ: `1.5` = `1.50`. Số 0 thừa bị bỏ khi lưu — ở cuối phần thập phân (`1500.50` → `1500.5` · `20.00` → `20`) và ở đầu phần nguyên (`007` nhận, lưu `7`).
  - Hiển thị **đúng như lưu** ở dạng số tối giản, không chèn dấu phân cách hàng nghìn (lưu `1000.3` → hiển thị `1000.3`). Áp cho mọi nơi: màn hình Product Management, PIW / PIM, extraction và Looker.
- **Kiểu field Text:**
  - Hệ thống trim khoảng trắng đầu và cuối, giữ nguyên khoảng trắng giữa các ký tự. Dài tối đa **255 ký tự** sau khi trim, áp cho mọi field Text.
  - Chỉ nhận **chữ cái** (mọi hệ chữ, gồm tiếng Việt có dấu), **chữ số**, **khoảng trắng** và 4 dấu `.` `,` `-` `_`. Đây là **danh sách cho phép**: ký tự không nằm trong danh sách thì không nhận, gồm `/` `\` `"` `'` `*` `;` `?` `[` `]` `~` `!` `$` `{` `}` `<` `>` `#` `@` `&` `|` `+` `=` `:` `%` `(` `)`, emoji, xuống dòng và tab. Áp cho mọi field Text, không cấu hình riêng theo field.
  - **Không nhận value dạng số**, áp cho mọi field Text. Value dạng số là value (sau khi trim) có ít nhất 1 chữ số và chỉ gồm chữ số, `+`, `-`, dấu chấm, dấu phẩy hoặc khoảng trắng (`5` · `-5` · `+5` · `1.5` · `1,000` · `1 000`).
- **Product Management — xem & lọc:** dynamic field là cột bật / tắt được trong danh sách cột (mặc định ẩn). Lọc PI theo field: khoảng min–max với Number, chứa chuỗi với Text, hoặc chỉ PI chưa gắn value.
  - Panel `Filter By` chia lại thành **6 nhóm** thu gọn được (gồm nhóm `Segmentation` mới), thêm ô tìm nhanh control, gom 8 cờ sản phẩm đặc biệt thành 1 multi-select — panel đang chạy xếp ~28 control trong một cột, PO phản hồi quá rối khi thêm field.
  - Dải chip điều kiện phía trên bảng và chấm báo trên nút `Filter` giữ như màn đang chạy.
- **Product Management — gắn value từng PI:** trong Edit Mode, gắn / sửa / gỡ value ngay trên bảng. Value sai kiểu hoặc ngoài giới hạn thì không lưu.
- **Product Management — gắn / gỡ hàng loạt:** chọn nhiều PI, hoặc toàn bộ PI khớp bộ lọc khi tổng ≤ **50.000 PI**.
  - Gắn 1 value cho 1 field — ghi đè value cũ.
  - Gỡ value của 1 hoặc nhiều field, xem trước số PI thật sự mất value — kể cả khi chọn toàn bộ PI khớp bộ lọc.
  - Luồng: tick chọn PI → bấm cập nhật hàng loạt → Confirm.
  - Lượt từ **1.000 PI trở lên** chạy nền. Ô Progress ở góc phải header hiện số job chạy nền chưa kết thúc; user tiếp tục thao tác khác.
  - Lượt chạy nền xong thì báo bằng toast:
    - Thành công → toast **xanh lá**, nêu số PI cập nhật thành công.
    - Thất bại → toast **đỏ nhạt**, nêu **cả** số PI đã cập nhật thành công và số PI cập nhật thất bại. Job dừng giữa chừng vẫn giữ phần đã ghi, không rollback toàn lượt.
- **Chi tiết dynamic field của một PI:** value hiện tại, lịch sử thao tác (thời điểm · người · gắn / gỡ · field · value).
- **Phân quyền:** dùng lại 2 quyền đang có, không định nghĩa quyền mới (S9).
- **Report Synchronization:** thêm Sync Mode thứ 3 `Sync Only Segmentation` — chỉ cập nhật value dynamic field xuống PIW / PIM, không đổi mapping và labels, **có áp Restricted Industries** như `Sync All Fields`. Danh sách sync request có thêm cột `Sync Mode` và lọc được theo mode.
- **Value dynamic field đi cùng luồng ghi PIW / PIM đang chạy:** mọi luồng đang chép thông tin PI xuống record thì chép thêm value dynamic field, để field không phải đi luồng riêng.
  - `Sync All Fields` cập nhật **mọi** field của PI xuống record, nay gồm cả value dynamic field — cùng lượt với mapping và labels.
  - Job tính WS/MS chụp value dynamic field của PI vào record **kỳ mới tính**, cùng lúc chụp Industry, Model, Brand, Label. Tuần được tính lại không chụp lại.
  - Sync industry của Data Team chép cả value dynamic field, qua cách chỉ định field cập nhật đang có.
- **Phase 1 — Label Migration:** migrate label của các nhóm thuộc tính go-live (tổng > 1.000 label, riêng Pack Size ~900) sang value dynamic field tương ứng.
  - **Bảng mapping duyệt trước:** Team Data lập bảng mapping label → value và đánh dấu sẵn label lỗi. ECI duyệt bảng và xử lý label lỗi **trước** lần chạy migration đầu tiên.
  - **Label của field Number:** phần tên label sau prefix nhóm phải là **một số thuần** (`Pack Size 20` → `20`). Còn ký tự khác như đơn vị hoặc chữ (`Base Size 500g` · `Base Size 1.5 kg` · `Bundle 3 gói`) → label lỗi. Migration **không tự quy đổi đơn vị**.
  - **Label lỗi → không migrate**, không tự làm sạch, ghi log vào danh sách đối chiếu. Gồm: label field Number có đơn vị, không phải số thuần hoặc sai quy tắc Number · label field Text có ký tự ngoài danh sách cho phép, là value dạng số hoặc dài quá 255 ký tự. Migration kiểm tra lại khi chạy, kể cả label đã duyệt trong bảng mapping.
  - ECI xử lý danh sách đối chiếu bằng 1 trong 2 cách: gắn value tay trên Product Management, hoặc sửa tên label rồi **chạy lại migration**. Lần chạy lại bỏ qua PI đã có value.
  - PI đang gắn **> 1 label cùng nhóm** → field để **trống**, đưa vào danh sách đối chiếu để ECI gắn tay trong tuần đối chiếu.
  - Migration **không ghi đè** value đã có trên PI. PI đã có value khác với label → đưa vào danh sách đối chiếu.
  - Giữ label cũ **1 tuần tính từ lần chạy migration cuối cùng** của field để ECI đối chiếu; đúng thì xóa label.
  - Xóa label không ảnh hưởng report: label đã lưu trên record PIW / PIM giữ nguyên.
  - Request kiểm tra label của 03-F01 không còn label nào khớp prefix thì không chạy được. ECI xóa các request đó.
  - Label còn nằm trong điều kiện Auto-Labeling thì **phải gỡ khỏi điều kiện trước** khi xóa label — điều kiện bắt buộc, để Auto-Labeling không gắn lại label. ECI quyết định gỡ label hay xóa config Auto-Labeling đó. Hiện 4 nhóm go-live không nằm trong điều kiện Auto-Labeling nào.
  - Migration **chỉ ghi value vào PI**, lấy từ label đang gắn trên PI. **Không ghi** xuống PIW / PIM.
  - Record PIW / PIM các period cũ để **trống** value field. ECI quyết định có tạo sync request `Sync Only Segmentation` cho period cũ hay không. Record industry lock ở period đã chốt chỉ sync được sau khi mở lock industry.
- **Phase 1 — Downstream:** extraction của khách hàng **Nestle**, **Danone** và Looker của khách hàng **Enfa** đọc value dynamic field **trực tiếp trên PI**, không convert label. Downstream không đọc value field từ PIW / PIM.
  - Dữ liệu từ thời điểm có dynamic field trở đi: đọc value field, không convert.
  - Dữ liệu các period trước đó: vẫn convert label như hiện tại.

### ❌ OUT OF SCOPE (không làm lần này)

- Màn hình self-service để tạo / sửa định nghĩa / xóa dynamic field. Với 2–3 field / quý, Dev / Data tạo ở tầng dữ liệu và field dùng được ngay trên Product Management. Xem xét màn hình self-service khi nhu cầu vượt **3 field / tháng**.
- Giới hạn min–max riêng cho từng field Number.
- Thao tác hàng loạt trên > 50.000 PI một lượt — user thu hẹp bộ lọc.
- Sắp xếp danh sách PI theo dynamic field.
- Xem snapshot tuần / tháng trên màn chi tiết PI — màn chỉ hiện value hiện tại và lịch sử thao tác. Snapshot vẫn ghi xuống PIW / PIM như S9.
- Thêm cách chọn PI mới cho Sync Mode mới — giữ `By Specific Product Id`, cách chọn PI duy nhất của Report Synchronization hiện tại.
- Extraction / Looker của khách hàng ngoài Nestle, Danone, Enfa.

---

## S7. Feature List

| Feature ID | Feature Name | Priority | Mục tiêu tính năng | FRD | Status |
|---|---|---|---|---|---|
| 07-F01 | Dynamic Field on Product Management & Sync | P0 | Giúp ECI Data xem, lọc, gắn, sửa và gỡ value dynamic field cho từng PI hoặc hàng loạt tới 50.000 PI — value được ép kiểu, mỗi PI chỉ giữ 1 value trên 1 field, có lịch sử thay đổi — rồi đưa value xuống record doanh số tuần / tháng cùng các luồng đang chạy (job tính WS/MS, `Sync All Fields`), thêm Sync Mode `Sync Only Segmentation` để cập nhật riêng value mà không đụng mapping và labels | [07-F01](#frd-07-f01) | Ready for Review |
| 07-F02 | Label Migration & Downstream | P0 | Giúp Product chuyển label của các nhóm thuộc tính go-live thành value dynamic field tương ứng (ECI đối chiếu đủ 100% mapping trong 1 tuần trước khi xóa label), rồi cho extraction của Nestle, Danone và Looker của Enfa lấy value field trực tiếp, không còn convert tên label thành cột | — | Proposed — Phase 1 |

**Ranh giới FRD** chia theo team sở hữu module, trùng với ranh giới phase (chốt 18/09/2026):
- **07-F01** — team Product Management, làm cả Report Synchronization nên gộp Sync Mode vào cùng FRD.
- **07-F02** — team Data, làm cả migration và pipeline extract data / BigQuery / Looker; thứ tự bắt buộc migrate → đối chiếu 1 tuần → xóa label → downstream đọc value field nằm gọn trong một tài liệu.

### Priority Definition

| Priority | Ý nghĩa | Ghi chú |
|---|---|---|
| P0 | Must-have, launch blocker | Không ship nếu thiếu |
| P1 | Should-have, quan trọng | Ship được nhưng thiếu giá trị |
| P2 | Nice-to-have | Có thể để phase sau |

---

## S8. User Journey (High-Level)

Hai persona có luồng khác nhau: ECI dùng field hằng ngày, Product gác cổng mở field và dùng value cho report.

### ECI Data member — gắn value & QC thuộc tính

1. **Trigger:** Field đã mở (vd Pack Size), ECI cần gắn value cho PI mới hoặc QC nhóm thuộc tính trước kỳ sync.
2. Mở Product Management, bật cột segmentation (dynamic field) cần dùng trong Column picker.
3. Lọc PI theo industry và điều kiện field: PI chưa gắn value, hoặc value nằm ngoài khoảng kỳ vọng.
4. Vào Edit Mode và gắn value:
   - Từng PI → gắn / sửa / gỡ ngay trên bảng.
   - Hàng loạt → chọn PI hoặc toàn bộ PI khớp bộ lọc (≤ 50.000), gắn 1 value hoặc gỡ value hàng loạt.
5. Lượt từ 1.000 PI trở lên chạy nền — ECI làm việc khác, theo dõi ở ô Progress. Xong thì nhận toast: xanh lá nêu số PI thành công; đỏ nhạt nêu số PI thành công và số PI thất bại.
6. Kiểm tra lại bằng bộ lọc field. Cần truy vết thì mở chi tiết PI: value hiện tại, ai đã đổi value lúc nào.
7. Kỳ WS/MS tính sau khi gắn value đã tự mang value. Value đổi sau lúc tính thì tạo sync request với Sync Mode `Sync Only Segmentation` cho các PI và period cần cập nhật — hoặc `Sync All Fields` khi cần cập nhật cả mapping và labels. Record thuộc Restricted Industries ở period đã chốt được giữ nguyên; cần sync lại thì mở lock industry trước.
8. *(Phase 1 — sau migration)* Trong 1 tuần giữ label cũ, đối chiếu value field với label trên PI.
9. **Output:** Mỗi PI trong phạm vi có đúng 1 value / field, value đã đồng bộ xuống record doanh số tuần / tháng.

### PM / BA nội bộ (Product — P&R) — mở field & xuất report

1. **Trigger:** ECI tạo ticket service gửi Product Team, xin mở field cho một thuộc tính mới.
2. Product xét request theo TC-1 (dùng chung mọi khách hàng) và TC-2 (mỗi PI chỉ 1 value), trong < 2 giờ làm việc. Không đạt → trả ticket cho requestor.
3. Đạt → duyệt và đẩy request lên nhóm ECI - Data request. Dev mở field ở database trong < 2 giờ làm việc; mở xong field dùng được ngay trên Product Management.
4. *(Phase 1)* Với thuộc tính đang biểu diễn bằng label: migrate label sang value field. ECI đối chiếu trong 1 tuần; đúng thì xóa label.
5. *(Phase 1)* Xuất extraction Nestle, Danone và Looker Enfa lấy value field trực tiếp trên PI.
6. **Output:** Report có cột thuộc tính đúng 1 value / PI, không phải convert label, không mất thời gian truy lỗi.

---

## S9. Constraints & Dependencies

| Loại | Mô tả |
|---|---|
| Data | Value dynamic field lưu trên Product Item; snapshot xuống PIW / PIM giữ lịch sử theo tuần / tháng. Snapshot ghi theo đúng luồng đang chép thông tin PI xuống record: job tính WS/MS chụp vào record kỳ mới tính; `Sync All Fields` và `Sync Only Segmentation` cập nhật lại record đã có; Sync industry của Data Team chép value khi được chỉ định.<br>Mỗi PI giữ tối đa 1 value / field; gỡ value = trả field về trống. Field mới mở thì trống trên mọi PI cho tới khi ECI gắn hoặc migrate.<br>Number chỉ lưu con số, không lưu đơn vị. Quy tắc nhận value Number / Text ở S6.<br>Mỗi lần value **thực sự đổi** ghi 1 dòng lịch sử: thời điểm · người thao tác · gắn / gỡ · field · value (gỡ lưu `null`).<br>Thao tác hàng loạt chốt tập PI tại lúc user bấm xác nhận — đổi bộ lọc hay bỏ chọn sau đó không làm đổi lượt đang chạy.<br>Label Migration: label cũ giữ nguyên **1 tuần** tính từ lần chạy migration cuối cùng của field để đối chiếu, rồi mới xóa. Migration ghi value bằng **một tài khoản hệ thống riêng**, nên lịch sử thao tác phân biệt được value do migration ghi với value ECI gắn tay. Phát hiện sai mapping thì **xóa value do migration ghi** của field đó rồi migrate lại — value ECI gắn tay giữ nguyên.<br>Migration chỉ ghi value vào PI, không ghi PIW / PIM. Record PIW / PIM các period tính trước khi có field trống value field cho tới khi ECI sync (S6). |
| Phân quyền | Dùng lại quyền đang có, **không** định nghĩa quyền mới:<br>(1) `Can view product item management` — xem cột segmentation, lọc, xem value và chi tiết PI.<br>(2) `Can view product item management` + `Can edit product item` — vào Edit Mode, gắn / sửa / gỡ value từng PI và hàng loạt.<br>Thiếu (2) thì màn hình ở chế độ chỉ xem, nút Edit Mode bị disable.<br>Quyền tạo sync request trên Report Synchronization giữ nguyên như hiện tại.<br>Duyệt mở field là quy trình ticket ngoài hệ thống — không có quyền trên UI. |
| Technical | Trần thao tác hàng loạt **50.000 PI / lượt**, theo trần chọn PI hàng loạt hiện có của Product Management.<br>Lượt từ **1.000 PI trở lên** chạy nền, không khóa màn hình (đúng 1.000 PI cũng chạy nền); dưới 1.000 PI ghi ngay.<br>Số PI mất value ở popup gỡ hàng loạt tính tại lúc chọn field trong popup, trên toàn bộ phạm vi đã chọn.<br>Dev Team mở field ở database cho mỗi request đã duyệt, target **< 2 giờ làm việc** (S5); mở xong là field dùng được trên Product Management, không cần release.<br>Chỉ xóa được một dynamic field khi **không còn PI nào giữ value** ở field đó.<br>`Sync Only Segmentation` không đổi industry, model, brand, product line và labels của record. Mode này áp cổng lock Restricted Industries của 02-F01.<br>`Sync All Fields` ghi value dynamic field cùng lượt với mapping và labels, qua cùng cổng lock — record bị SKIP thì value dynamic field cũng giữ nguyên.<br>Lý do lock khác `Sync Only Labels`: value field đi theo title PI, nên mỗi snapshot tuần / tháng chỉ giữ 1 value theo title lúc đó, và business cần khóa value này ở period đã chốt. Label dùng chung cho nhiều mục đích (ràng dữ liệu, đánh dấu công đoạn đã xử lý), phải cập nhật thường xuyên, nên `Sync Only Labels` không khóa. Cần sync lại period đã chốt thì mở lock industry. |
| Dependency | Product Management (thêm cột, bộ lọc, 2 thao tác hàng loạt, chi tiết PI, dùng ô Progress sẵn có).<br>Report Synchronization và cổng lock của 02-F01 (thêm Sync Mode thứ 3 cạnh `Sync All Fields` / `Sync Only Labels`; `Sync All Fields` ghi thêm value dynamic field).<br>Job tính WS/MS — chụp thêm value dynamic field vào record kỳ mới tính. Job do team **Data Pipeline** sở hữu; phần việc này do App chịu trách nhiệm (S11 #27).<br>Sync industry (Data Team chạy nền theo ticket) — chép cả value dynamic field. Sync adhoc của Data Team đã chỉ định được field cập nhật, nên không phải sửa luồng (S11 #26).<br>Dev / Data Team — tạo field cho từng request đã duyệt.<br>Pipeline extraction Nestle, Danone và Looker Enfa đọc value field trên PI; value field lên Looker Enfa đi qua BigQuery (07-F02).<br>03-F01 Label Validation — tiếp tục QC các nhóm label chưa chuyển sang field. |

---

## S10. Glossary — Domain Terms

Thuật ngữ PI / PIW / PIM / Restricted Industries khớp [`_context/glossary/ecommerce.md`](https://git.portal.younetmedia.com/YNM/product-ai-docs/-/blob/feature/dynamic-field/_context/glossary/ecommerce.md). Các term còn lại là cách hiểu trong PRD này.

| Term | Definition (trong context này) | Ví dụ |
|---|---|---|
| Background job (chạy nền) | Thao tác gắn / gỡ value hàng loạt từ 1.000 PI trở lên được xử lý phía sau; user theo dõi ở ô Progress trên header và vẫn thao tác khác được | Gắn Pack Size = 24 cho 12.000 PI |
| Dynamic field (Segmentation) | Field thuộc tính do Product duyệt mở, gắn trên Product Item, có kiểu dữ liệu cố định. Mỗi PI giữ tối đa 1 value / field. Thay cho nhóm label khi biểu diễn thuộc tính đơn trị. **dynamic field** là tên Dev dùng trong spec kỹ thuật; **Segmentation** là tên chung hiển thị trên UI (nhóm cột, nhóm lọc, nút hàng loạt, Sync Mode). Chỗ nào hiện được tên field thì UI hiện thẳng tên field | Pack Size, Base Size, Bundle, Pack Type |
| ECI Data | Team nội bộ vận hành mapping Brand / Model / Label / Industry trên EcomHeat; user chính gắn value dynamic field | ~11 member, mỗi người 1 industry on-track |
| Field type (Number / Text) | Kiểu dữ liệu của dynamic field, quyết định value nào được nhận (quy tắc đầy đủ ở S6). **Number**: số 0 – 1.000.000, không giới hạn số chữ số thập phân, không có dấu phẩy. **Text**: chuỗi tối đa 255 ký tự, chỉ gồm ký tự trong danh sách cho phép (S6), không nhận value dạng số | Pack Size, Base Size, Bundle = Number; Pack Type = Text |
| Field value | Giá trị một dynamic field trên một PI. Trống = chưa gắn | Pack Size = `20` |
| Label group | Nhóm label cùng biểu diễn một thuộc tính. Với thuộc tính đơn trị, đây là cách làm cũ mà dynamic field thay thế | ~900 label Pack Size |
| Label Migration | Chuyển label của một nhóm thuộc tính sang value dynamic field tương ứng trên từng PI; giữ label cũ 1 tuần để ECI đối chiếu rồi xóa | Label Pack Size 20 → Pack Size = `20` |
| PIW / PIM (WS / MS) | Record doanh số theo tuần / tháng; nhận snapshot value dynamic field khi job tính WS/MS tạo record kỳ mới, và qua sync `Sync All Fields` / `Sync Only Segmentation` / Sync industry | Record tuần W36 · 2026 của một PI |
| Product Item (PI) | Bản ghi sản phẩm hiện tại; nơi lưu value dynamic field mới nhất | Một SKU Shopee |
| Restricted Industries | Industry đang bật cờ lock. Khi sync, record thuộc industry này ở period đã chốt bị bỏ qua, period đang mở vẫn cập nhật. Áp cho `Sync All Fields` và `Sync Only Segmentation` | Industry lock → value field tháng đã chốt giữ nguyên |
| Snapshot | Bản chép value dynamic field của PI tại một tuần / tháng trên PIW / PIM, giữ lịch sử khi value trên PI đổi | W33: Pack Size 20 · W32: Pack Size 1 |
| Sync Mode | Tùy chọn trên sync request quyết định field nào của PI được cập nhật xuống PIW / PIM: `Sync All Fields`, `Sync Only Labels`, `Sync Only Segmentation` | `Sync Only Segmentation` chỉ đổi value segmentation (field) |
| Tiêu chí duyệt field (TC-1 / TC-2) | Điều kiện Product dùng để duyệt mở field. **TC-1**: dùng chung cho mọi khách hàng, không riêng một ngành hàng. **TC-2**: mỗi PI chỉ có đúng 1 value | Pack Size đạt cả 2 |

---

## S11. Open Questions

| # | Câu hỏi | Owner | Status |
|---|---|---|---|
| 1 | Target effort QC của ECI sau khi có dynamic field? | PM | Resolved 15/09/2026 — **≤ 1 giờ cho toàn bộ các nhóm**; baseline ~nửa ngày / nhóm |
| 2 | Sync Mode `Sync Only Segmentation` (trước là `Sync Only Dynamic Fields`) có làm ngay không? | PM | Resolved 15/09/2026 — **bắt buộc**, thuộc Phase 0 |
| 3 | Đợt 1 go-live những field nào? | PM | Resolved 15/09/2026 — `Pack Size`, `Base Size`, `Bundle` (Number) · `Pack Type` (Text) |
| 4 | Field Text gõ tự do hay chọn từ danh sách value cố định? | PM | Resolved 15/09/2026 — **gõ tự do**, trim khoảng trắng đầu / cuối. Bộ ký tự siết lại 23/09/2026 bằng danh sách cho phép (S6) |
| 5 | `Sync Only Segmentation` có áp Restricted Industries không? | PM | Resolved 15/09/2026 — **có áp**. Lý do ghi 10/10/2026: mỗi snapshot chỉ giữ 1 value theo title lúc đó và business cần khóa; label dùng chung nhiều mục đích nên `Sync Only Labels` không khóa (S9) |
| 6 | Field Number nhập quá 2 chữ số thập phân thì chặn hay làm tròn? | PM | Resolved 16/09/2026 — thay bằng #11 |
| 7 | Downstream: report / extraction / Looker nào lấy value field trước? | PM | Resolved 15/09/2026 — extraction **Nestle**, **Danone**; Looker **Enfa** |
| 8 | Sau migration, label cũ xử lý thế nào? | PM | Resolved 15/09/2026 — giữ **1 tuần** để ECI đối chiếu; đúng thì xóa |
| 9 | Chia phase thế nào? | PM | Resolved 15/09/2026 — **Phase 0** làm trước, **Phase 1** release ngay sau |
| 10 | Field Text có chặn value dạng số không? | PM | Resolved 16/09/2026 — **chặn**, áp cho mọi field Text. Định nghĩa "value dạng số" chốt 17/09/2026 (S6) |
| 11 | Nhập quá 2 chữ số thập phân: làm tròn hay không nhận? | PM | Resolved 16/09/2026 — không nhận, không làm tròn. **Điều chỉnh 25/11/2026 (Phương án 2):** **không giới hạn số chữ số thập phân**, nhận mọi số lẻ hợp lệ; chặn dưới là **0** (value `0` hợp lệ) |
| 12 | Label Migration: phát hiện sai mapping trong 1 tuần đối chiếu thì xử lý thế nào? | PM | Resolved 16/09/2026 — xóa value của field đó rồi migrate lại. **Điều chỉnh 05/10/2026:** chỉ xóa **value do migration ghi**, value ECI gắn tay giữ nguyên (S9) |
| 13 | Ngày go-live Phase 0? | PM | Resolved 16/09/2026 — Phase 0 và Phase 1 cùng trong **Q4/2026**, chưa chốt ngày. Không chặn FRD |
| 14 | Field Number xử lý dấu phẩy thế nào (vd `1,5`, `1,500`)? | PM / BA | Resolved 17/09/2026 — **không nhận mọi value có dấu phẩy**, không xét nhóm 3 chữ số. Hiển thị không chèn dấu phân cách hàng nghìn (S6) |
| 15 | Thời gian từ lúc có request mở field đến lúc field dùng được? | BA | Resolved 05/10/2026 — chia 2 chặng, mỗi chặng **< 2 giờ làm việc**: Product xét duyệt ticket · Dev mở field ở database sau khi duyệt (S6). Ngưỡng xem xét màn hình self-service: nhu cầu vượt **3 field / tháng** |
| 16 | Label Migration: label cũ có ký tự ngoài danh sách cho phép của field Text thì loại dòng hay tự làm sạch? | BA | Resolved 05/10/2026 — **không tự làm sạch**: label đó không migrate, đưa vào danh sách đối chiếu cho ECI xử lý tay, cùng luồng với label không quy được về value hợp lệ (S6 Phase 1). Chặn 07-F02 tới khi ghi vào FRD |
| 17 | Phase 1 ghi value field vào record PIW / PIM các period cũ có phải qua cổng lock Restricted Industries không? | PM | Resolved 05/10/2026 — **không qua cổng lock**, là ngoại lệ một lần: chỉ ghi cột dynamic field, không đổi GMV / Sold đã verify, chỉ các period extraction Nestle, Danone và Looker Enfa lấy. **Thay bằng #19 ngày 10/10/2026:** bỏ bước ghi record lịch sử |
| 18 | Label Migration: tên label có kèm đơn vị (vd `500g`, `1.5 kg`) thì quy đổi về đơn vị chuẩn hay báo lỗi? | BA | Resolved 05/10/2026 — **báo lỗi, không quy đổi**: phần tên sau prefix nhóm phải là số thuần, còn ký tự khác thì label vào danh sách đối chiếu. Label lỗi đánh dấu sẵn ở bảng mapping, migration kiểm tra lại khi chạy. ECI gắn tay hoặc sửa label rồi chạy lại; tuần đối chiếu tính từ lần chạy cuối. Không cần chốt đơn vị chuẩn cho field Number (S6 Phase 1) |
| 19 | Label Migration ghi value vào đâu, record PIW / PIM các period cũ xử lý thế nào? | PM | Resolved 10/10/2026 — migration **chỉ ghi vào PI**, lấy value từ label đang gắn trên PI. Record PIW / PIM các period cũ để trống value field; ECI quyết định có sync hay không, record industry lock ở period đã chốt sync được sau khi mở lock (S6 Phase 1, S9) |
| 20 | Downstream Nestle, Danone, Enfa đọc value field từ đâu? | PM | Resolved 10/10/2026 — đọc **trực tiếp trên PI**, không đọc từ PIW / PIM. Chỉ bỏ convert cho dữ liệu từ thời điểm có dynamic field trở đi; các period trước vẫn convert label (S5, S6 Phase 1) |
| 21 | Xóa label 4 nhóm go-live có làm gãy report hay request 03-F01 không? | PM | Resolved 10/10/2026 — report không ảnh hưởng vì label trên record PIW / PIM giữ nguyên. Request 03-F01 không còn label khớp thì không chạy được, ECI xóa request đó (S6 Phase 1) |
| 22 | Label 4 nhóm go-live đang nằm trong điều kiện Auto-Labeling: ai gỡ khỏi điều kiện, có là điều kiện bắt buộc trước khi xóa label không? Hệ thống chặn xóa label còn nằm trong điều kiện tự gắn | PM | Resolved 11/10/2026 — hiện 4 nhóm go-live không nằm trong điều kiện Auto-Labeling nào. Nếu có, **ECI** quyết định gỡ label hay xóa config; gỡ khỏi điều kiện là **bắt buộc** trước khi xóa label, để Auto-Labeling không gắn lại (S6 Phase 1) |
| 23 | Field Number: `1500.50` lưu và hiển thị ra sao? Số 0 ở đầu và value thiếu chữ số một bên dấu chấm xử lý thế nào? | PM | Resolved 11/10/2026 — value là **giá trị số**, hiển thị dạng tối giản: `1500.50` → `1500.5` · `20.00` → `20`. `007` nhận, hiển thị `7`. `.5` · `5.` **không nhận**. **Điều chỉnh 25/11/2026:** khi bỏ giới hạn số thập phân, chuỗi `1.500` được nhận và lưu dưới dạng tối giản là `1.5` (bỏ các số 0 ở cuối) |
| 24 | `Sync All Fields` có ghi value dynamic field xuống PIW / PIM không? | PM | Resolved 19/10/2026 — **có**. `Sync All Fields` cập nhật mọi field của PI, gồm cả labels, nên dynamic field cũng đi theo — tên mode nói "All Fields", để field nằm ngoài sẽ làm ECI hiểu nhầm (S6, S9) |
| 25 | Ngoài sync, job tính WS/MS có ghi value dynamic field vào record không? | PM | Resolved 19/10/2026 — **có**. Job chụp value dynamic field vào record kỳ mới tính, như đang chụp mapping và label. Mỗi field đi luồng riêng thì dễ lệch giữa các luồng và khó quản lý (S6, S9) |
| 26 | Sync industry (Data Team chạy nền khi setup / kích hoạt lại Industry) có chép value dynamic field xuống record không? | PM | Resolved 19/10/2026 — **có**, theo nguyên tắc của #24, #25. Field cập nhật chỉ định linh động được: sync adhoc của Data Team đã chọn được field update, nên luồng không phải sửa (S9) |
| 27 | Team nào sở hữu job tính WS/MS, nhận phần chụp value dynamic field ở Phase 0? | PM | Resolved 19/10/2026 — job do team **Data Pipeline** sở hữu; phần này do App chịu trách nhiệm (S9) |

---

## S12. Release Plan

| Phase | Features | Timeline | Milestone |
|---|---|---|---|
| Phase 0 — Field dùng được + Sync | 07-F01 | **Q4/2026** — chưa chốt ngày | 4 field go-live dùng được trên Product Management — gắn và lọc value từng PI và hàng loạt; value đồng bộ xuống PIW / PIM, có áp Restricted Industries; quy trình duyệt TC-1 / TC-2 chạy thật |
| Phase 1 — Label Migration + Downstream | 07-F02 | Release ngay sau Phase 0, **trong Q4/2026** | Label các nhóm go-live migrate sang value field, 1 tuần đối chiếu rồi xóa label; extraction Nestle, Danone và Looker Enfa lấy value field — 0 PI lỗi convert, 0 giờ truy lỗi |

---

## Change Log

| Version | Date | Author | Thay đổi |
|---|---|---|---|
| 1.11 | 01/12/2026 | NhungNTC + AI | Cross-review lần 4 (incremental, PRD 1.7 → 1.10, FRD 1.1 → 1.6) đạt done-bar:<br>(1) S6: sửa sót tên nhóm lọc `Dynamic field` → `Segmentation` (C5-01).<br>(2) Chuẩn hoá header: Version `1.11`, Status `Ready for Review`; S7 dòng 07-F01 bỏ "— Phase 0".<br>(3) Header trỏ FRD 07-F01 1.7 `Ready for Review`. |
| 1.10 | 01/12/2026 | NhungNTC + AI | S10 Glossary: dòng `Dynamic field` ghi rõ dynamic field (tên Dev) = Segmentation (tên hiển thị trên UI), theo góp ý UX; tên hiển thị chung giữ `Segmentation`, không dùng "Attribute". Header trỏ FRD 07-F01 Draft 1.5. |
| 1.9 | 25/11/2026 | NhungNTC + AI | Cập nhật terminology hiển thị trên UI từ "Dynamic field" sang "Segmentation" theo yêu cầu PO/BA:<br>(1) S8 bước 2: cột trên Product Management thuộc nhóm Segmentation trong Column picker.<br>(2) S9: phân quyền `Can view product item management` xem cột segmentation.<br>(3) Report Synchronization: Sync Mode thứ 3 đổi tên thành `Sync Only Segmentation` (cập nhật S6, S7 07-F01, S8 bước 7, S9 Data/Technical, S10 Glossary, S11 #2, #5).<br>(4) Đồng bộ FRD 07-F01 Draft 1.3 và Prototype HTML. |
| 1.8 | 25/11/2026 | NhungNTC + AI | Cập nhật rule field Number theo Phương án 2 (không giới hạn số chữ số thập phân):<br>(1) S6, S10: bỏ giới hạn tối đa 2 chữ số thập phân, nhận mọi số thực trong khoảng 0 – 1.000.000 có chữ số cả hai bên dấu chấm (`1.505`, `0.12345`...).<br>(2) S11 #11, #23: cập nhật quyết định nghiệp vụ, `1.500` được nhận và lưu tối giản thành `1.5`. |
| 1.7 | 21/10/2026 | Vuong Ngoc (taivn) + Claude (AI) | Sửa theo cross-review lần 3 ([`_cross-review-PRD-07.md`](#cross-review)):<br>(1) S6 mục Number: bỏ "export" khỏi danh sách nơi hiển thị value — Product Management không có chức năng export, S9 *Dependency* không có Data Export; khớp 07-F01 S5.1 (`C1-03`). Không đổi scope.<br>(2) Header: FRD 07-F01 lên Ready for Review 1.1 (`A-10`). |
| 1.6 | 19/10/2026 | NhungNTC + Claude (AI) | Đồng bộ FRD 07-F01 1.0 sau QC review v3 lần #1:<br>(1) S6, S10: field Text dài tối đa **255 ký tự** sau khi trim; S6 Phase 1 thêm label Text dài quá 255 ký tự vào nhóm label lỗi.<br>(2) S6: ô Progress hiện số job chạy nền chưa kết thúc, thay câu "hiện 1 tiến trình" (QC `XD-01`). |
| 1.5 | 19/10/2026 | NhungNTC + Claude (AI) | Chốt review 07-F01 `D-08`, `D-09` (S11 #24, #25): value dynamic field đi cùng các luồng đang chép thông tin PI xuống PIW / PIM.<br>(1) S6, S9: `Sync All Fields` ghi thêm value dynamic field, qua cùng cổng lock.<br>(2) S6, S9, S10: job tính WS/MS chụp value dynamic field vào record kỳ mới tính; S8 bước 7 — sync chỉ cần khi value đổi sau lúc tính.<br>(3) S9 Dependency, S11 #26, #27: Sync industry chép cả value dynamic field — field chỉ định linh động, luồng không phải sửa; job tính WS/MS do team Data Pipeline sở hữu, App chịu trách nhiệm phần này.<br>(4) S6, S8 bước 6: PO bỏ snapshot tuần khỏi màn chi tiết PI — màn chỉ còn value hiện tại và lịch sử thao tác; chuyển "xem snapshot trên màn chi tiết PI" sang Out of Scope. Snapshot vẫn ghi xuống PIW / PIM như cũ.<br>(5) S6: thêm hạng mục chia lại panel `Filter By` (6 nhóm, ô tìm nhanh, gom 8 cờ thành 1 multi-select) — đóng review 07-F01 `P-06` và cross-review. Dải chip và chấm báo trên nút `Filter` giữ như màn đang chạy.<br>(6) Cross-review lần 2 (`C1-02`, `L7-02`, `C1-01`): S7 mục tiêu 07-F01 nêu value xuống record qua job tính WS/MS và `Sync All Fields`, thêm `Sync Only Dynamic Fields` để cập nhật riêng; S9 *Data* thêm Sync industry; S6 thêm cột `Sync Mode` trên danh sách sync request. Đổi số Initiative 06 → 07 (19/10/2026, merge `development`: 06 thuộc Product Item Vouchers): thư mục, Feature ID, PRD Ref và link đổi theo, nội dung không đổi. |
| 1.4 | 13/10/2026 | NhungNTC + AI | S6 Out of Scope: viết lại câu về cách chọn PI của Sync Mode mới — Report Synchronization hiện **chỉ có** `By Specific Product Id` (BA xác nhận trên màn thật, review 07-F01 D-05); câu cũ ngụ ý màn có Data Set khác. Không đổi phạm vi. |
| 1.3 | 11/10/2026 | NhungNTC + AI | S9 Technical: số PI mất value ở popup gỡ hàng loạt tính tại **lúc chọn field** (thay "lúc mở popup") — phải chọn field mới đếm được; khớp 07-F01 BR-15.<br>S6 Number, S11 #23: value là giá trị số, hiển thị dạng tối giản — bỏ số 0 thừa ở cuối (`1500.50` → `1500.5` · `20.00` → `20`) và ở đầu (`007` → `7`); không nhận `.5` · `5.`; số chữ số thập phân đếm theo chuỗi gõ (`1.500` không nhận). |
| 1.2 | 11/10/2026 | NhungNTC + AI | Chốt D-05 → D-07 và sửa P-04 → P-07 của review vòng 2:<br>(1) S9, S11 #5: ghi lý do `Sync Only Dynamic Fields` áp lock còn `Sync Only Labels` thì không — value field đi theo title, mỗi snapshot chỉ giữ 1 value nên business cần khóa; label dùng chung nhiều mục đích, phải cập nhật thường xuyên. Cần sync lại period đã chốt thì mở lock industry.<br>(2) S6, S9, S11 #17 → #19: bỏ bước ghi record lịch sử ở Phase 1. Migration chỉ ghi value vào PI, lấy từ label trên PI; record PIW / PIM các period cũ để trống, ECI quyết định sync.<br>(3) S1, S4, S5, S6, S8, S9, S11 #20: downstream Nestle, Danone, Enfa đọc value field trực tiếp trên PI, không đọc PIW / PIM. Chỉ bỏ convert label cho dữ liệu từ thời điểm có dynamic field trở đi; data quá khứ vẫn convert (thêm Non-Goal).<br>(4) S6, S11 #21–#22: điều kiện xóa label — report không ảnh hưởng vì label trên PIW / PIM giữ nguyên; request 03-F01 hết label khớp thì ECI xóa; label còn trong điều kiện Auto-Labeling phải được ECI gỡ trước, bắt buộc (hiện 4 nhóm go-live không nằm trong điều kiện nào).<br>(5) Header tách `Version` / `Status`; S4 metric migration thêm điều kiện "chỉ gắn 1 label" như S5; S5 thêm cách đo effort QC (kỳ QC đầu tiên sau Phase 1); S3 làm rõ persona Product — P&R là người dùng với vai trò quản trị thuộc tính. |
| 1.1 | 09/10/2026 | NhungNTC + AI | Sửa theo review PRD-07 (P-01 → P-03, D-01 → D-04, chốt 05/10/2026) và rà soát bổ sung; review lại 09/10/2026 đạt 12/12, đủ để sinh FRD 07-F01 / 07-F02:<br>(1) Quy trình mở field 2 chặng, mỗi chặng **< 2 giờ làm việc**: Product xét duyệt ticket service → đạt thì đẩy lên nhóm ECI - Data request → Dev mở field ở database, mở xong là dùng được. Thay target cũ "duyệt ≤ 4 giờ effort" — S4, S5, S6, S8, S9, thêm S11 #15.<br>(2) Out of Scope self-service: bỏ từ mơ hồ, ngưỡng xem xét là nhu cầu vượt **3 field / tháng**.<br>(3) Luồng hàng loạt ở S6 / S8: tick PI → cập nhật hàng loạt → Confirm; chạy nền hiện tiến trình ở ô Progress; xong báo toast xanh lá (số PI thành công) hoặc đỏ nhạt (số PI thành công và số PI thất bại).<br>(4) Label Migration (S5, S6, S9):<br>- Bảng mapping do Team Data lập, đánh dấu sẵn label lỗi, ECI duyệt trước lần chạy đầu.<br>- Label lỗi → không migrate, vào danh sách đối chiếu: label field Number không phải số thuần sau prefix, kể cả có đơn vị (S11 #18 — không quy đổi, bỏ đơn vị chuẩn); label dính ký tự ngoài danh sách cho phép (S11 #16). ECI gắn tay hoặc sửa label rồi chạy lại; tuần đối chiếu tính từ lần chạy cuối.<br>- PI gắn > 1 label cùng nhóm → để trống, vào danh sách đối chiếu; metric 100% chỉ tính PI có 1 label.<br>- Migration không ghi đè value đã có; migrate lại chỉ xóa value do migration ghi.<br>- Ghi value field vào record lịch sử một lần, ngoại lệ với luật lock, chỉ cột dynamic field, chỉ các period downstream lấy (S11 #17).<br>- S11 #12 điều chỉnh theo S9: migrate lại chỉ xóa value do migration ghi.<br>- Gỡ link FRD 07-F01: file đã xóa, sinh lại sau khi PRD hoàn thiện.<br>(5) Glossary Text bỏ "gõ tự do"; S11 #4 ghi vết siết bộ ký tự; S9 thêm luật chỉ xóa field khi không còn PI giữ value.<br>(6) Header `Version` chỉ còn `1.1 Draft`; đồng bộ brainstorm theo record này (Text whitelist, quy trình mở field 2 chặng); gỡ link FRD 07-F01 đã xóa khỏi file review. |
| 1.0 | 23/09/2026 | NhungNTC + AI | Siết **bộ ký tự field Text** (S6): chuyển từ gõ tự do sang **danh sách ký tự cho phép** — chữ cái (mọi hệ chữ, gồm tiếng Việt có dấu), chữ số, khoảng trắng và 4 dấu `.` `,` `-` `_`; mọi ký tự khác không nhận, gồm `/` `\` `"` `'` `*` `;` `?` `[` `]` `~` `!` `$` `{` `}` `<` `>` `#` `@` `&` `\|` `+` `=` `:` `%` `(` `)`, emoji, xuống dòng và tab.<br>Chọn danh sách cho phép thay vì danh sách cấm để ký tự chưa lường trước cũng bị chặn. Value sai **báo lỗi lúc lưu** và nêu đúng ký tự vi phạm — cùng cách các lỗi Number đang báo, không chặn phím lúc gõ.<br>Luật cũ giữ nguyên: trim đầu / cuối, không nhận value dạng số. Đã đồng bộ FRD 07-F01 và prototype. **Treo cho 07-F02:** dữ liệu label cũ dính ký tự ngoài danh sách thì loại dòng hay tự làm sạch — chưa chốt. |
| 0.9 | 18/09/2026 | NhungNTC + AI | Gộp 4 feature thành **2 FRD** theo team sở hữu module, trùng ranh giới phase:<br>(1) **07-F01 Dynamic Field on Product Management & Sync** = 07-F01 cũ + 07-F02 `Sync Only Dynamic Fields` — team Product Management làm cả Report Synchronization.<br>(2) **07-F02 Label Migration & Downstream** = 07-F03 + 07-F04 cũ — team Data làm cả migration và pipeline extract data / BigQuery / Looker; giữ thứ tự migrate → đối chiếu 1 tuần → xóa label → downstream trong cùng tài liệu.<br>(3) Value field lên Looker Enfa đi qua **BigQuery** — ghi rõ ở S9 Dependency, không đổi scope downstream.<br>Nội dung nghiệp vụ giữ nguyên record 0.8. |
| 0.8 | 17/09/2026 | NhungNTC + AI | Draft PRD-07 — Phần 1 PM confirm 15/09/2026, S11 #1–#14 đã chốt. Quyết định nghiệp vụ nền:<br>(1) Baseline QC ECI **~nửa ngày / nhóm**, target **≤ 1 giờ cho toàn bộ các nhóm**; nhu cầu mở **2–3 field / quý** — sửa số liệu brainstorm.<br>(2) 4 field go-live: `Pack Size`, `Base Size`, `Bundle` (Number) · `Pack Type` (Text).<br>(3) Number: 0 – 1.000.000, tối đa 2 chữ số thập phân, quá thì không nhận (không làm tròn); không nhận value có dấu phẩy; hiển thị đúng như lưu.<br>(4) Text: gõ tự do, trim đầu / cuối, không nhận value dạng số.<br>(5) Hàng loạt tối đa 50.000 PI / lượt, chạy nền từ 1.000 PI.<br>(6) `Sync Only Dynamic Fields` bắt buộc ở Phase 0, có áp Restricted Industries.<br>(7) Label Migration giữ label 1 tuần đối chiếu; sai mapping thì xóa toàn bộ value field rồi migrate lại.<br>(8) Phase 0 (07-F01, 07-F02) và Phase 1 (07-F03, 07-F04 — extraction Nestle, Danone; Looker Enfa) cùng trong Q4/2026.<br>Prototype đã đồng bộ các quyết định trên. Chi tiết từng vòng: git history. |

---

<a id="frd-07-f01"></a>

# Phần 2 — FRD 07-F01

> Nguồn: [business-specs/07-F01-dynamic-field-product-management.md](https://git.portal.younetmedia.com/YNM/product-ai-docs/-/blob/feature/dynamic-field/EcomHeat/specs/07-dynamic-field/business-specs/07-F01-dynamic-field-product-management.md)

## [07-F01] Dynamic Field on Product Management & Sync

> YouNet Media · EcomHeat · Product Management · Report Synchronization

---

## Thông tin tài liệu

| Field | Value |
|---|---|
| Feature ID | 07-F01 |
| PRD Ref | [PRD-07-dynamic-field-product-management.md](#prd-07) — record 1.11 |
| FRD liên quan | 07-F02 Label Migration & Downstream — Phase 1, chưa có file<br>[02-F01 Exclude Locked Industries](https://git.portal.younetmedia.com/YNM/product-ai-docs/-/blob/feature/dynamic-field/EcomHeat/specs/02-lock-industry-sync/02-F01-exclude-locked-industries-sync.md) — cổng lock Restricted Industries mà Sync Mode mới phải áp |
| Priority | P0 |
| Release | Phase 0 — Field dùng được + Sync (Q4/2026, chưa chốt ngày) |
| Team | Product Management (gồm Report Synchronization) |
| PM / BA Owner | NhungNTC |
| Status | Ready for Review |
| Prototype | 📑 [dynamic-field-product-management.html](https://git.portal.younetmedia.com/YNM/product-ai-docs/-/blob/feature/dynamic-field/EcomHeat/prototype/07-dynamic-field/dynamic-field-product-management.html) |

---

## S1. Problem & Solution

### Problem

**ECI Data member** (~11 người) dùng **label** để biểu diễn thuộc tính đơn trị của Product Item (pack size, base size). Hệ thống không chặn một PI gắn nhiều label cùng nhóm — PI cùng lúc mang `Pack size: 20` và `Pack size: 1` không bị cảnh báo. Nhóm Pack Size có ~900 label; ECI QC mất ~nửa ngày / nhóm bằng cách check toàn bộ label rồi sửa tay từng PI, vẫn sót.

**Product (PM / BA)** khi xuất report phải convert tên label thành cột đơn trị. PI gắn > 1 label cùng nhóm làm bước convert lỗi — khoảng 200 PI lỗi / category / đợt, truy lỗi mất 1–2 giờ mỗi đợt. Label không ép kiểu dữ liệu, nên value dạng số vẫn là chuỗi tên label, không lọc được theo khoảng giá trị.

Hai Sync Mode đang có — `Sync All Fields` (ghi đè cả mapping lẫn labels) và `Sync Only Labels` (chỉ labels) — không có mode nào đưa riêng một thuộc tính xuống record doanh số tuần / tháng mà không đụng mapping.

### Solution

Trên **Product Management**, mỗi dynamic field là một cột Segmentation có kiểu dữ liệu (Number / Text); mỗi PI giữ tối đa 1 value trên 1 field. ECI xem, lọc, gắn, sửa và gỡ value cho từng PI hoặc hàng loạt tới 50.000 PI; value sai kiểu bị chặn ngay lúc lưu.

Trên **Report Synchronization** có thêm Sync Mode thứ 3 `Sync Only Segmentation` — chỉ cập nhật value segmentation xuống PIW / PIM, giữ nguyên mapping và labels của record, áp cổng lock Restricted Industries của 02-F01.

Value dynamic field đi cùng các luồng đang chép thông tin PI xuống PIW / PIM, không đi luồng riêng: `Sync All Fields` ghi thêm value dynamic field cùng mapping và labels; job tính WS/MS chụp value dynamic field vào record kỳ mới tính, như đang chụp mapping và label; Sync industry của Data Team chỉ định được value dynamic field như các field khác.

**User journey:**

1. **Trigger:** Field đã mở (vd Pack Size), ECI cần gắn value cho PI mới hoặc QC nhóm thuộc tính trước kỳ sync.
2. Mở Product Management, bật cột segmentation cần dùng trong nhóm `Segmentation` của Column picker.
3. Lọc PI theo industry và điều kiện field: PI chưa gắn value, hoặc value ngoài khoảng kỳ vọng.
4. Vào Edit Mode và gắn value — từng PI ngay trên bảng, hoặc hàng loạt trên PI đã tick / toàn bộ PI khớp bộ lọc (≤ 50.000).
5. Lượt từ 1.000 PI trở lên chạy nền; ECI làm việc khác, theo dõi ở ô `Progress`. Xong thì nhận toast xanh lá (số PI thành công) hoặc đỏ nhạt (số PI thành công và số PI thất bại).
6. Kiểm tra lại bằng bộ lọc field. Cần truy vết thì mở chi tiết PI: value hiện tại, ai đã đổi value lúc nào.
7. Kỳ WS/MS tính sau khi gắn value đã tự mang value (BR-28). Value đổi sau lúc tính thì sang Report Synchronization, tạo sync request với `Sync Only Segmentation` cho các PI và period cần cập nhật — hoặc `Sync All Fields` khi cần cập nhật cả mapping và labels (BR-27). Record thuộc Restricted Industries ở period đã chốt được giữ nguyên; cần sync lại thì mở lock industry trước.
8. **Output:** Mỗi PI trong phạm vi có đúng 1 value / field, ECI QC xong bằng bộ lọc thay vì check từng label, value đã đồng bộ xuống record doanh số tuần / tháng.

**Scope 07-F01:**

**Trong scope:**
- Cột segmentation (dynamic field) trên bảng (mặc định ẩn, bật / tắt trong nhóm `Segmentation` của Column picker).
- Lọc PI theo segmentation: khoảng min–max (Number), chứa chuỗi (Text), chỉ PI chưa gắn value trong panel `Filter By`.
- Gắn / sửa / gỡ value từng PI ngay trên bảng trong Edit Mode.
- Gắn 1 value cho 1 field hàng loạt (`Set Segmentation`) — ghi đè value cũ; gỡ value 1 hoặc nhiều field hàng loạt (`Clear Segmentation`) — xem trước số PI mất value.
- Trần hàng loạt 50.000 PI / lượt; chạy nền từ 1.000 PI; ô `Progress` và toast báo kết quả.
- Chi tiết segmentation của một PI (`Segmentation detail`): value hiện tại, lịch sử thao tác.
- Phân quyền bằng 2 quyền đang có: `Can view product item management` (xem) · `Can edit product item` (sửa).
- 4 field go-live: `Pack Size` · `Base Size` · `Bundle` (Number) · `Pack Type` (Text); quy tắc nhận value Number / Text.
- Report Synchronization — Sync Mode thứ 3 `Sync Only Segmentation`; lọc danh sách request theo Sync Mode; cột `Sync Mode` trên danh sách.
- Value dynamic field xuống PIW / PIM qua luồng đang chạy: `Sync All Fields`, job tính WS/MS và Sync industry.

**Ngoài scope:**
- Quy trình mở field (ticket → Product duyệt TC-1 / TC-2 → Dev mở ở database) là quy trình ngoài hệ thống (PRD-07 S6). FRD này chỉ quy định: field mở xong ở database thì xuất hiện ngay trên màn hình (BR-04).
- Màn hình self-service tạo / sửa / xóa field; giới hạn min–max riêng cho từng field Number.
- Sắp xếp danh sách PI theo dynamic field; xem snapshot tuần / tháng trên màn chi tiết PI (BR-20).
- Thêm cách chọn PI mới cho Sync Mode mới — giữ `By Specific Product Id`, cách chọn PI duy nhất của Report Synchronization hiện tại.
- Label Migration, extract data / BigQuery / Looker — **07-F02** (Phase 1).

---

## S2. Business Rules

> Thuật ngữ: theo [PRD-07 S10](#prd-07) và [`_context/glossary/ecommerce.md`](https://git.portal.younetmedia.com/YNM/product-ai-docs/-/blob/feature/dynamic-field/_context/glossary/ecommerce.md).
> Nhãn UI giữ nguyên tiếng Anh — EcomHeat chạy UI tiếng Anh.
> `<field>` = một dynamic field bất kỳ đang mở. Field là **field mới** của hệ thống: tài liệu này gọi bằng tên nghiệp vụ (`Pack Size`, value, snapshot, lịch sử thao tác); tên cột, kiểu lưu thuộc S9 (Dev-owned).

### Kiểu field & quy tắc nhận value

Bảng này là **nguồn duy nhất** cho việc một value có được nhận hay không. Mọi đường ghi value — ô nhập trên bảng, popup gắn hàng loạt, và migration ở 07-F02 — đều áp đúng bảng này; các Field table bên dưới chỉ trỏ về đây.

| Kiểu | Nhận | Không nhận | Hiển thị |
|---|---|---|---|
| **Number** | Chuỗi sau khi trim khớp `<chữ số>` hoặc `<chữ số>.<chữ số>` — **có chữ số ở cả hai bên** dấu chấm, giá trị trong **0 – 1.000.000**, **không giới hạn số chữ số thập phân** (nhận mọi số thực hợp lệ). Dấu chấm là dấu thập phân duy nhất. Số 0 ở đầu vẫn nhận (`007`) | Số âm · value có **dấu phẩy ở bất kỳ vị trí nào** (`1,5` · `1,500` · `1,500.5`) · có ký tự không phải chữ số hoặc dấu chấm · **thiếu chữ số ở một bên dấu chấm** (`.5` · `5.`) · ngoài khoảng 0 – 1.000.000 (chuỗi `1.500` được nhận và lưu tối giản thành `1.5`) | **Dạng số tối giản**: số 0 thừa bị bỏ khi lưu — ở cuối phần thập phân (`1500.50` → `1500.5` · `20.00` → `20` · `1.500` → `1.5`) và ở đầu phần nguyên (`007` → `7`). **Không** chèn dấu phân cách hàng nghìn (lưu `1000.3` → hiện `1000.3`) |
| **Text** | Chuỗi sau khi trim khoảng trắng đầu / cuối, mọi ký tự đều thuộc **danh sách cho phép**: chữ cái (mọi hệ chữ, gồm tiếng Việt có dấu), chữ số, khoảng trắng và 4 dấu `.` `,` `-` `_`. Khoảng trắng giữa các ký tự giữ nguyên. Dài tối đa **255 ký tự** sau khi trim | **Dài quá 255 ký tự** sau khi trim<br>**Value dạng số** = sau khi trim có ít nhất 1 chữ số **và** chỉ gồm chữ số, `+`, `-`, dấu chấm, dấu phẩy hoặc khoảng trắng (`5` · `-5` · `+5` · `1.5` · `1,000` · `1 000`)<br>**Ký tự ngoài danh sách cho phép** — mọi ký tự còn lại, gồm `/` `\` `"` `'` `*` `;` `?` `[` `]` `~` `!` `$` `{` `}` `<` `>` `#` `@` `&` `\|` `+` `=` `:` `%` `(` `)`, emoji, xuống dòng và tab | Đúng như lưu |

- Value `0` **hợp lệ** và khác với trống. Trống = chưa gắn value.
- Value Number là **giá trị số**, không phải chuỗi đã gõ: `1.5` = `1.50` = `01.5`. Mọi phép so sánh (BR-10 "giống hệt value cũ", bộ lọc, đối chiếu migration 07-F02) so theo giá trị số.
- Khoảng 0 – 1.000.000, danh sách ký tự cho phép và trần 255 ký tự dùng chung cho **mọi** field cùng kiểu — không cấu hình riêng theo field. Độ dài đếm theo ký tự hiển thị — chữ tiếng Việt có dấu tính 1 ký tự.
- Hệ thống **không** lưu và **không** hiển thị đơn vị đo; đơn vị do ECI quy ước theo từng field.
- Trim chạy **trước** khi kiểm ký tự: xuống dòng / tab ở đầu hoặc cuối bị cắt như khoảng trắng; chỉ xuống dòng / tab **nằm giữa** chuỗi mới làm value không được nhận.
- Thông báo lỗi nêu **đúng những ký tự** đã vi phạm (xuống dòng hiện `↵`, tab hiện `⇥`). Không chặn phím lúc gõ. Ô trên bảng báo lỗi lần đầu **lúc lưu**, ô đang hiện lỗi thì kiểm lại sau mỗi lần sửa (BR-10); popup `Set Segmentation` báo **ngay khi gõ** (Field table nhóm 6).
- Value vi phạm nhiều luật cùng lúc chỉ hiện **một** thông báo — của luật đầu tiên bị vi phạm theo thứ tự kiểm:
  - Number: `err.comma` → `err.negative` → `err.notNumber` → `err.range` (`-1,5` → `err.comma` · `-5g` → `err.negative` · `2000000.555` → `err.range`).
  - Text: `err.tooLong` → `err.notText` → `err.invalidChars` (`+5` là value dạng số → `err.notText`, dù `+` nằm ngoài danh sách cho phép).

**4 field go-live đợt đầu:** `Pack Size` · `Base Size` · `Bundle` — Number; `Pack Type` — Text.

---

### Nhóm 1 — Quyền truy cập & chế độ màn hình

![Product Management ở Edit Mode — 4 cột segmentation đang bật, 2 nút hàng loạt `Set Segmentation` / `Clear Segmentation` (BR-01, BR-02)](_assets/01-list-edit-mode.png)

- **BR-01** — **Quyền xem.** IF account có quyền **`Can view product item management`** THEN thấy nhóm `Segmentation` trong Column picker, bật / tắt được cột, lọc PI theo segmentation, xem value trên bảng và mở chi tiết segmentation của một PI
  - Không định nghĩa quyền mới — dùng đúng 2 quyền đang có của Product Management.
- **BR-02** — **Quyền sửa.** IF account **không** có quyền **`Can edit product item`** THEN nút `Edit Mode` ở dạng disable, màn hình hiện alert `perm.viewOnly` (S5.2); value chỉ đọc — không bấm vào ô để sửa được, không có 2 nút hàng loạt (`Set Segmentation` / `Clear Segmentation`)
  - IF một request ghi value tới server mà account thiếu quyền THEN **server từ chối** — disable nút ở UI không thay được kiểm tra phía server
  - IF account đang trong Edit Mode và quyền `Can edit product item` bị gỡ giữa phiên THEN màn hình **chưa đổi ngay**; ở **lần ghi kế tiếp** bị server từ chối (vế trên) hoặc khi **nạp lại trang**, màn hình thoát Edit Mode, xóa toàn bộ lựa chọn PI đang tick và hiện `perm.viewOnly`. Không đẩy thay đổi quyền xuống trình duyệt — dùng lại kiểm tra phía server đã có.

![Chế độ chỉ xem — thiếu `Can edit product item`: `Edit Mode` disable, value chỉ đọc (BR-02)](_assets/07-view-only.png)

---

### Nhóm 2 — Cột segmentation (dynamic field) trên bảng

![Column picker — 2 nhóm thu gọn được `System columns` và `Segmentation` (BR-03)](_assets/02-column-picker.png)

- **BR-03** — **Bật / tắt cột.** IF màn Product Management mở lần đầu THEN mọi cột segmentation **ẩn**; user tự bật trong Column picker
  - Column picker chia **2 nhóm thu gọn được**: `System columns` và `Segmentation`; checkbox trên tiêu đề nhóm bật / tắt cả nhóm, `Select All` bật / tắt toàn bộ cột.
  - IF user bấm `Apply` THEN áp danh sách cột đang tick; `Cancel` hoặc đóng popover THEN bỏ mọi thay đổi chưa áp.
  - Danh sách cột đã áp được lưu và giữ ở lần mở sau **theo đúng cách Column picker đang lưu cột hệ thống** — cột segmentation không có cách lưu riêng.
  - Thứ tự cột trên bảng cố định — **không** theo thứ tự tick. Cột segmentation đứng **liền sau cột `Label`, trước cột `AI Standard Category`**; giữa các dynamic field xếp theo **thứ tự tạo field** (BR-04), field mới mở nằm cuối nhóm.
- **BR-04** — **Nguồn danh sách field.** IF hệ thống nạp danh sách dynamic field (Column picker · nhóm `Segmentation` của panel `Filter By` · dropdown chọn field ở 2 popup hàng loạt · tooltip `ⓘ` của `Sync Only Segmentation` ở popup `Create Sync Request` — BR-22) THEN lấy **toàn bộ** field đang mở trong hệ thống, sort theo **thứ tự tạo field**, lọc **client-side** — preload hết, gõ tìm tại chỗ
  - Một danh sách duy nhất cho cả 5 chỗ; field Dev vừa mở ở database xuất hiện ở cả 5 chỗ từ lần nạp kế tiếp, không cần release.
  - Client-side vì số field tăng theo nhịp 2–3 field / quý (PRD-07 S4), chưa tới ngưỡng cần server-side search.
- **BR-05** — **Hiển thị value.** IF một PI **chưa gắn value** ở field đang hiển thị THEN ô hiện `field.notSet` (S5.2); IF đã có value THEN hiện **đúng như lưu** theo bảng *Kiểu field & quy tắc nhận value*
  - Áp cho mọi nơi hiển thị value: bảng, ô nhập, chi tiết PI, lịch sử thao tác, chip bộ lọc.

---

### Nhóm 3 — Lọc PI theo segmentation (dynamic field)

#### Form — Nhóm `Segmentation` trong panel `Filter By`

![Panel Filter By lúc mở lần đầu — nhóm `Classification` và `Segmentation` mở sẵn (S5.3); nhóm `Segmentation`: Number lọc theo khoảng, Text lọc theo chuỗi chứa, mỗi field có checkbox `Only items without a value` (BR-06)](_assets/03-filter-segmentation.png)

Mỗi dynamic field là một khối trong nhóm; số khối tăng theo số field đang mở (BR-04).

| # | Field | Control | Purpose | Required | Validation | Default |
|---|---|---|---|---|---|---|
| 1 | `min` / `max` — chỉ field **Number** | 2 ô number input cạnh nhau, bước nhảy `any`; disable khi #3 đang tick | Lọc PI theo khoảng value | ✗ | Ngoài **0 – 1.000.000** thì **tự kẹp về biên** (`-5` → `0` · `2000000` → `1000000`), không báo lỗi · **không giới hạn** số chữ số thập phân — so theo giá trị số, **không làm tròn** · **không chặn** `min > max` — kết quả rỗng | Rỗng = không thu hẹp theo field này |
| 2 | `Contains ...` — chỉ field **Text** | Text input có nút xóa nhanh; disable khi #3 đang tick | Lọc PI theo chuỗi **chứa** trong value | ✗ | — | Rỗng = không thu hẹp |
| 3 | `Only items without a value` | Checkbox | Chỉ giữ PI **chưa gắn value** ở field đó | ✗ | — | Bỏ tick |

> Test oracle của bảng field: `US-02-AC-01` (Scenario Outline duyệt các điều kiện lọc).

- **BR-06** — **Điều kiện lọc của một field.** IF user tick `Only items without a value` ở một field THEN **xóa rỗng và disable** ô `min` / `max` (hoặc `Contains ...`) của chính field đó; bỏ tick thì mở lại hai ô, giá trị cũ không tự khôi phục
  - IF chỉ nhập `min` THEN giữ PI có value **≥ min**; chỉ nhập `max` THEN giữ PI có value **≤ max**; nhập cả hai THEN giữ PI có value trong khoảng, **bao gồm** hai đầu mút.
  - IF nhập `Contains ...` THEN trim khoảng trắng đầu / cuối của chuỗi tìm, rồi giữ PI có value **chứa** chuỗi đó — **không phân biệt hoa / thường**, **có phân biệt dấu** (`hộp` khớp `Hộp giấy`, `hop` không khớp).
- **BR-07** — **Kết hợp điều kiện.** IF nhiều field có điều kiện THEN áp phép **AND** giữa chúng, với mọi điều kiện khác của panel `Filter By` và với chuỗi ô `Search` trên toolbar
  - IF một PI **chưa gắn value** ở field đang lọc theo `min` / `max` / `Contains ...` THEN PI đó bị **loại** — chỉ `Only items without a value` mới giữ PI chưa gắn value.
  - Mỗi điều kiện đang áp hiện **một chip** phía trên bảng, gỡ được từng chip, link `Remove All` gỡ hết; nút `Filter` hiện **chấm cam** khi có ≥ 1 điều kiện, không hiện số. Dải chip và chấm cam là phần **đang có** của Product Management — chip của dynamic field dùng chung.
- **BR-08** — **Đổi bộ lọc thì mất lựa chọn.** IF bộ lọc hoặc chuỗi ô `Search` đổi (áp mới, gỡ một chip, `Remove All`, `Reset`) THEN **hủy toàn bộ lựa chọn PI** đang có, kể cả lựa chọn "toàn bộ PI khớp bộ lọc"
  - Phạm vi cũ không còn đúng với bộ lọc mới; giữ lại tick là rủi ro ghi nhầm lên tới 50.000 PI.

---

### Nhóm 4 — Gắn / sửa / gỡ value từng PI

#### Form — Ô nhập value trên bảng

![Ô nhập trên bảng chặn value có dấu phẩy — giữ ô ở trạng thái sửa kèm lỗi (BR-10)](_assets/08-inline-error.png)

| # | Field | Control | Purpose | Required | Validation | Default |
|---|---|---|---|---|---|---|
| 1 | `<field>` | Text input ngay trong ô bảng, chỉ hiện khi đang ở Edit Mode và có quyền sửa (BR-02); `Enter` hoặc bấm ra ngoài = lưu, `Esc` = hủy | Gắn / sửa / gỡ value của **1 field** trên **1 PI** | ✗ | Theo bảng *Kiểu field & quy tắc nhận value* · để **trống** rồi lưu = **gỡ value** | Value hiện tại của PI; rỗng nếu chưa gắn |

> Test oracle của bảng field: `US-03-AC-01` (Scenario Outline duyệt value hợp lệ và value bị chặn theo từng kiểu field).

- **BR-09** — **Thao tác lưu.** IF user bấm vào ô value của một PI trong Edit Mode THEN ô chuyển sang trạng thái sửa với value hiện tại; `Enter` hoặc bấm ra ngoài **lưu** và báo `toast.updated`, `Esc` **hủy** và trả về value cũ
- **BR-10** — **Chặn value sai.** IF value nhập vào không qua được bảng *Kiểu field & quy tắc nhận value* THEN **không lưu**, giữ ô ở trạng thái sửa và hiện thông báo lỗi đúng loại vi phạm (S5.2)
  - IF ô đang hiện lỗi và user sửa value THEN kiểm lại **ngay** sau mỗi lần sửa, không chờ bấm lưu lại: hết vi phạm thì xóa thông báo lỗi; còn vi phạm thì hiện thông báo của luật đầu tiên còn vi phạm (thứ tự kiểm ở bảng *Kiểu field & quy tắc nhận value*).
  - IF value sau khi lưu **giống hệt** value cũ (kể cả cùng là trống; field Number so theo giá trị số — sửa `1.5` thành `1.50` coi như không đổi; field Text so đúng từng ký tự, **phân biệt hoa / thường** — sửa `Hộp giấy` thành `hộp giấy` là đổi value) THEN **không ghi gì** — không đổi dữ liệu, không ghi dòng lịch sử (BR-19), không hiện toast.

---

### Nhóm 5 — Chọn phạm vi cho thao tác hàng loạt

- **BR-11** — **Hai cách chọn PI.** IF user ở Edit Mode THEN chọn phạm vi theo một trong hai cách: **tick từng PI** trên bảng (cách tick giữ nguyên như Product Management hiện tại), hoặc **chọn toàn bộ PI khớp bộ lọc**
  - IF tổng PI khớp bộ lọc **≤ 50.000** THEN hiện link chọn toàn bộ kèm con số (`bulk.selectAll`); IF **> 50.000** THEN **không** cho chọn toàn bộ, thay bằng ghi chú nêu trần và tổng PI đang khớp để user siết bộ lọc (`bulk.limit` — S5.2).
  - Trần **50.000 PI / lượt** bám trần chọn PI hàng loạt hiện có của Product Management.
  - IF chưa chọn PI nào THEN 2 nút `Set Segmentation` và `Clear Segmentation` ở dạng disable.
- **BR-12** — **Chốt phạm vi.** IF user bấm nút xác nhận trong popup gắn / gỡ hàng loạt THEN hệ thống **chốt tập PI tại đúng thời điểm đó** và chạy trên tập đó tới hết
  - Đổi bộ lọc, bỏ tick hay rời màn hình sau thời điểm chốt **không** làm đổi lượt đang chạy.
  - Sau khi chốt, hệ thống **xóa lựa chọn PI** trên màn hình — lượt kế tiếp phải chọn lại.

---

### Nhóm 6 — Gắn value hàng loạt

#### Form — Popup `Set Segmentation`

![Popup `Set Segmentation` — chọn field, cảnh báo số PI sẽ bị ghi đè value cũ (BR-13, BR-14)](_assets/04-bulk-assign.png)

| # | Field | Control | Purpose | Required | Validation | Default |
|---|---|---|---|---|---|---|
| 1 | `Apply to` | Tag chỉ đọc, đếm số PI trong phạm vi | Cho user thấy lượt này chạm bao nhiêu PI | — | — | Số PI đang chọn (BR-11) |
| 2 | `Segmentation` | Single-select, ô search khớp **tên field**, lọc **client-side** · nguồn và sort theo **BR-04** · mỗi lựa chọn hiện `<tên field> · <kiểu>` | Chọn field cần gắn value | ✓ | Đúng **1** field / lượt | Rỗng |
| 3 | `New value` | Text input, **disable** tới khi chọn xong `Segmentation`; dưới ô có dòng gợi ý theo kiểu field (`value.hintNumber` / `value.hintText`), tooltip `?` nêu luật đầy đủ | Value gắn cho **mọi** PI trong phạm vi | ✓ | Không rỗng · theo bảng *Kiểu field & quy tắc nhận value*, áp theo kiểu của field đã chọn ở #2 | Rỗng; đổi `Segmentation` ở #2 thì **xóa trống** ô này |

> Test oracle của bảng field: `US-04-AC-01` (Scenario Outline duyệt field bắt buộc và value bị chặn).
> Lỗi **sai kiểu dữ liệu** hiện ngay khi user gõ; lỗi **bắt buộc** (chưa chọn field, chưa nhập value) chỉ hiện sau khi bấm nút xác nhận.

- **BR-13** — **Một lượt = một field, một value.** IF user xác nhận popup `Set Segmentation` THEN ghi **cùng một value** cho field đã chọn lên **mọi** PI trong phạm vi, **ghi đè** value cũ nếu PI đã có value
  - Popup **không** cho để trống value — gỡ value dùng popup `Clear Segmentation value` (BR-15).
- **BR-14** — **Xem trước số PI bị ghi đè.** IF user chọn xong `Segmentation` THEN hệ thống đếm số PI trong phạm vi **đang có value** ở field đó và hiện cảnh báo `set.overwrite` (S5.2) kèm con số; IF con số = 0 THEN hiện dòng chữ thường `set.overwriteNone`, không hiện cảnh báo
  - Con số đếm trên **toàn bộ phạm vi** đã chọn, **kể cả** khi chọn toàn bộ PI khớp bộ lọc; thời điểm đếm là lúc chọn field.
  - IF hệ thống **đang đếm** THEN chỗ con số hiện trạng thái đang đếm và nút `Assign to all` **disable** tới khi đếm xong — không chạy lượt khi chưa biết số PI bị ghi đè (cùng nguyên tắc EC-15).

---

### Nhóm 7 — Gỡ value hàng loạt

#### Form — Popup `Clear Segmentation value`

![Popup `Clear Segmentation value` — chọn nhiều field, hiện số PI thật sự mất value (BR-15)](_assets/05-bulk-clear.png)

| # | Field | Control | Purpose | Required | Validation | Default |
|---|---|---|---|---|---|---|
| 1 | `Apply to` | Tag chỉ đọc, đếm số PI trong phạm vi | Cho user thấy lượt này chạm bao nhiêu PI | — | — | Số PI đang chọn (BR-11) |
| 2 | `Segmentation` | Multi-select, ô search khớp **tên field**, lọc **client-side** · nguồn và sort theo **BR-04** · **không** có lựa chọn "chọn tất cả field" | Chọn các field cần gỡ value | ✓ | **≥ 1** field | Rỗng |

> Test oracle của bảng field: `US-05-AC-01`.

- **BR-15** — **Gỡ value nhiều field cùng lúc.** IF user xác nhận popup THEN **gỡ value** của mọi field đã chọn trên mọi PI trong phạm vi — field trở về trống, khác với value `0`
  - IF đã chọn ≥ 1 field THEN hiện số PI trong phạm vi **thật sự đang có value** ở các field đó (`clear.impact` — S5.2), đếm trên toàn bộ phạm vi kể cả khi chọn toàn bộ PI khớp bộ lọc; thời điểm đếm là lúc chọn field.
  - IF hệ thống **đang đếm** THEN chỗ con số hiện trạng thái đang đếm và nút `Clear value` **disable** tới khi đếm xong — không chạy lượt khi chưa biết số PI mất value (cùng nguyên tắc EC-15).
  - IF số PI thật sự mất value = **0** THEN hiện `clear.nothing` và **disable** nút xác nhận — không tạo lượt chạy rỗng.

---

### Nhóm 8 — Ngưỡng chạy nền & theo dõi tiến trình

![Ô `Progress` — chỉ liệt kê job chưa kết thúc; ảnh chụp một job đang treo chờ thử lại (BR-16, BR-17)](_assets/12-progress-jobs.png)

- **BR-16** — **Ngưỡng 1.000 PI.** IF phạm vi đã chốt **< 1.000 PI** THEN ghi ngay trong request; xong thì toast **xanh lá** `bulk.updated` nêu số PI đã cập nhật. IF phạm vi **≥ 1.000 PI** (đúng 1.000 cũng tính) THEN đẩy xuống **job nền**
  - **Số PI đã cập nhật** trong mọi toast kết quả (`bulk.updated`, `bulk.updatedSkipped`, `job.doneSet`, `job.doneClear`, `job.doneSkipped*` và `[OK]` của `job.failed*`) = số PI trong tập đã chốt mà lượt **đã xử lý xong**, **kể cả** PI value không đổi (không ghi gì, không sinh dòng lịch sử — BR-10, BR-19); **không** gồm PI bị bỏ qua (EC-05). **Số PI thất bại** `[FAIL]` = số PI trong tập đã chốt mà lượt **chưa** xử lý xong, **không** gồm PI bị bỏ qua. Nhờ vậy `[OK]` + `[FAIL]` + `[SKIP]` = `[TOTAL]`; toast của lượt gỡ có thể lớn hơn con số `clear.impact` đã xem trước.
  - Popup báo trước lượt này sẽ chạy nền ngay khi phạm vi chạm ngưỡng (`set.async` / `clear.async` — S5.2).
  - Job nền bắt đầu: đóng popup, toast **xanh dương** `job.started`, ô `Progress` trên header **tăng** số job chưa kết thúc; user thao tác tiếp, màn hình không bị khóa.
  - Job nền kết thúc **thành công**: toast **xanh lá** `job.doneSet` / `job.doneClear` nêu số PI đã cập nhật.
  - Job nền kết thúc **`Failed`**: toast **đỏ nhạt** `job.failed` nêu **cả** số PI đã cập nhật thành công **và** số PI thất bại; có PI bị bỏ qua (EC-05) thì dùng `job.failedSkipped`, nêu thêm số PI bị bỏ qua. Phần đã ghi được **giữ**, không rollback toàn lượt (EC-01, EC-02).
  - Job kết thúc (thành công hay `Failed`): bắn toast kết quả rồi **gỡ job khỏi ô `Progress`**, số đếm **giảm**; hết job thì ô về `Progress (0)`. Ô `Progress` **không** giữ job đã kết thúc.
- **BR-17** — **Job độc lập với màn hình, không có đường can thiệp.** IF user rời màn Product Management hoặc đổi bộ lọc trong lúc job nền đang chạy THEN job **vẫn chạy tới hết** trên tập PI đã chốt (BR-12)
  - Ô `Progress` chỉ liệt kê **job chưa kết thúc** — đang chạy, treo (EC-01) hoặc nằm chờ (EC-09): loại thao tác, tên field (lượt gỡ nhiều field thì nối tên bằng `, `), số PI trong phạm vi, % tiến độ, trạng thái treo nếu có. Kết quả job đã kết thúc chỉ báo qua toast (BR-16). Không có job nào thì hiện `job.empty`.
  - Phạm vi job trong ô `Progress` và nơi hiện toast kết quả **giữ như ô `Progress` đang chạy** với các job nền hiện có.
  - **Hạn chế đã biết:** user không mở màn hình nhận toast lúc job kết thúc thì không xem lại được kết quả — ô `Progress` không giữ job đã kết thúc. ECI kiểm lại phạm vi bằng bộ lọc field (`Only items without a value` hoặc khoảng value) rồi chạy lượt bù nếu cần.
  - **Không** có thao tác hủy job — kể cả job đang **treo** chờ service sống lại (EC-01); **không** gỡ được PI ra khỏi tập đã chốt. Trần treo (S4) là đường kết thúc duy nhất của một job treo.

---

### Nhóm 9 — Lưu value & truy vết

![Chi tiết segmentation của một PI — value hiện tại, lịch sử thao tác (BR-18, BR-19, BR-20)](_assets/06-detail.png)

- **BR-18** — **Một PI giữ tối đa 1 value / field.** IF ghi value mới cho một PI ở một field THEN value mới **thay thế** value cũ; không có trạng thái một PI mang 2 value trên cùng một field
  - Ràng buộc nằm ở cấu trúc field, không phụ thuộc thao tác QC.
  - Tranh chấp ghi cùng PI + cùng field từ hai đường (hai user, hoặc user với job nền): **ai ghi sau thắng**, không cảnh báo — truy vết bằng lịch sử thao tác (EC-04).
- **BR-19** — **Lịch sử thao tác.** IF value của một field trên một PI **thực sự đổi** THEN ghi **1 dòng lịch sử**: thời điểm · người thao tác · loại thao tác (nhãn `Set` khi gắn hoặc sửa, `Cleared` khi gỡ — S5.2 `history.set` / `history.cleared`) · field · value (gỡ hiện `—`)
  - Áp cho **mọi** đường ghi: từng PI trên bảng, gắn hàng loạt, gỡ hàng loạt, migration (07-F02 — ghi bằng tài khoản hệ thống riêng để phân biệt với value ECI gắn tay).
  - Lượt hàng loạt ghi lịch sử cho **từng PI có value đổi**; PI trong phạm vi mà value không đổi thì không sinh dòng nào. Một lượt gỡ nhiều field sinh **một dòng cho mỗi field** có value bị gỡ.
- **BR-20** — **Chi tiết segmentation của một PI.** IF user mở `View segmentation detail` từ menu `⋮` của một PI THEN hiện 2 khối: `Current values` (value hiện tại của **mọi** field đang mở, field chưa gắn hiện `field.notSet`) · `Action history` (lịch sử BR-19, mới nhất trên cùng)
  - IF PI chưa có lịch sử THEN khối `Action history` hiện `detail.noHistory`.
  - Popup **không** hiện snapshot tuần / tháng trên PIW / PIM (PRD-07 S6 Out of Scope).
  - Popup **chỉ đọc**; mở được cả khi ngoài Edit Mode và khi chỉ có quyền xem (BR-01).

---

### Nhóm 10 — Vòng đời field ở tầng dữ liệu

- **BR-21** — **Xóa field.** IF Dev / Data yêu cầu xóa một dynamic field THEN chỉ xóa được khi **không còn PI nào giữ value** ở field đó; còn **≥ 1** PI giữ value thì yêu cầu bị **từ chối**, field giữ nguyên — muốn xóa thì gỡ hết value trước (BR-15)
  - Sau khi field đã xóa: field **không** còn trong danh sách BR-04 — cột và chip bộ lọc trỏ tới field đó bị gỡ ở lần nạp lại; value đã chốt xuống **snapshot PIW / PIM** và **lịch sử thao tác** cũ **không** bị xóa theo.
  - Field mới mở: trống trên mọi PI cho tới khi ECI gắn hoặc migration ghi (PRD-07 S9).

---

### Nhóm 11 — Report Synchronization: Sync Mode `Sync Only Segmentation`

#### Form — Popup `Create Sync Request` (delta)

![Popup `Create Sync Request` — Sync Mode thứ 3 `Sync Only Segmentation`, icon `ⓘ` cạnh từng mode (đang mở tooltip của `Sync Only Segmentation`), ghi chú áp Restricted Industries (BR-22, BR-24)](_assets/10-sync-create.png)

Chỉ **một** field đổi so với màn đang chạy; các field còn lại của popup (`Request Title`, `Description`, `Sync Period`, `Select Data Set`, `Include Products by ID`, `Create another`) **không đổi** — khai báo ở S8.

| # | Field | Control | Purpose | Required | Validation | Default |
|---|---|---|---|---|---|---|
| 1 | `Sync Mode` | Radio, **3 lựa chọn cố định**: `Sync All Fields` · `Sync Only Labels` · `Sync Only Segmentation`; cạnh nhãn **từng** mode có icon `ⓘ`, di chuột hiện tooltip liệt kê các field mode đó cập nhật (`sync.modeAllTip` · `sync.modeLabelsTip` · `sync.modeDynamicTip`); 2 mode áp cổng lock có thêm ghi chú `sync.modeNote`, di chuột hiện `sync.modeNoteTip`; **bỏ** tooltip `ⓘ` chung cạnh tiêu đề đang chạy — nội dung chuyển vào tooltip từng mode | Quyết định field nào của PI được cập nhật xuống PIW / PIM | ✓ | Đúng **1** mode | `Sync All Fields` — **không đổi** mặc định đang chạy |

> Test oracle của bảng field: `US-06-AC-01`.

- **BR-22** — **Thêm Sync Mode thứ 3.** IF user mở popup `Create Sync Request` THEN `Sync Mode` có thêm lựa chọn **`Sync Only Segmentation`** đứng cạnh 2 mode đang chạy; mặc định vẫn là `Sync All Fields`
  - Cạnh nhãn mỗi mode có icon `ⓘ`; di chuột hiện tooltip liệt kê các field mode đó cập nhật xuống PIW / PIM (S5.2). Tooltip của `Sync Only Segmentation` liệt kê **mọi** segmentation đang mở theo BR-04 — mở thêm field thì tự hiện thêm, không sửa chuỗi.
- **BR-23** — **Phạm vi field được cập nhật.** IF một sync request chạy ở mode `Sync Only Segmentation` THEN **chỉ** cập nhật value segmentation của PI xuống record PIW / PIM trong `Sync Period` đã chọn
  - **KHÔNG** đụng tới `industry_id`, `model_id`, `brand_id`, `product_line_id` và `labels` của record.
  - Value ghi xuống là value **tại thời điểm lượt sync chạy**, không phải lúc tạo request.
  - IF một field đang **trống** trên PI THEN ghi **trống** xuống record — gỡ value trên PI cũng đồng bộ xuống record qua mode này.
  - IF PI **chưa có record PIW / PIM** ở period đã chọn THEN **SKIP** PI đó, **không** tạo record mới chỉ để chứa value (EC-11).
- **BR-24** — **Cổng lock Restricted Industries.** IF một record sắp được cập nhật ở mode `Sync Only Segmentation` THEN đi qua **cổng lock chung** của [02-F01 BR-06](https://git.portal.younetmedia.com/YNM/product-ai-docs/-/blob/feature/dynamic-field/EcomHeat/specs/02-lock-industry-sync/02-F01-exclude-locked-industries-sync.md) — record thuộc industry đang lock ở period **đã chốt** bị **SKIP**, period đang mở vẫn cập nhật
  - Khác `Sync Only Labels` (02-F01 BR-18, không áp cổng lock): value segmentation đi theo **title PI**, nên mỗi snapshot tuần / tháng chỉ giữ **1 value** theo title lúc đó, và business cần **khóa** value này ở period đã chốt. Label dùng chung cho nhiều mục đích (ràng dữ liệu, đánh dấu công đoạn đã xử lý), phải cập nhật thường xuyên, nên `Sync Only Labels` không khóa (PRD-07 S9).
  - Cần sync lại record ở period đã chốt thì **mở lock industry** trước.
  - Snapshot trạng thái lock và rolling boundary chốt tại **lúc tạo request** (02-F01 BR-09); cổng lock **không tắt được** bằng tham số nào (02-F01 BR-08).
- **BR-25** — **Cách chọn PI không đổi.** IF user chọn mode `Sync Only Segmentation` THEN `Select Data Set` vẫn chỉ có `By Specific Product Id` và nhập danh sách Product ID như 2 mode đang chạy — không thêm cách chọn PI mới; quyền tạo sync request giữ nguyên như hiện tại
  - Một sync request nhận **tối đa 5.000 Product ID**, như 2 mode đang chạy. Phạm vi lớn hơn — vd lượt hàng loạt tới 50.000 PI (BR-11) — thì ECI chia thành nhiều request.

#### Form — `Sync Mode` trong panel `Filter By` của danh sách sync request (delta)

![Panel `Filter By` của Report Synchronization — lọc theo `Sync Mode` (BR-26)](_assets/11-sync-filter.png)

| # | Field | Control | Purpose | Required | Validation | Default |
|---|---|---|---|---|---|---|
| 1 | `Sync Mode` | Single-select, **3 lựa chọn cố định** như popup tạo request | Lọc danh sách request theo mode đã dùng | ✗ | — | Rỗng = tất cả mode |

![Danh sách sync request — cột `Sync Mode` hiện mode của từng request (BR-26)](_assets/09-sync-list.png)

- **BR-26** — **Lọc và hiện Sync Mode trên danh sách.** IF user chọn một mode ở panel `Filter By` THEN giữ lại request tạo bằng đúng mode đó, áp phép **AND** với các điều kiện lọc khác của panel và ô `Search`
  - Danh sách sync request có thêm cột **`Sync Mode`** hiện mode của từng request bằng tag; cột đứng **ngay sau `Title`**.
  - Request tạo **trước** khi có mode mới hiện đúng mode đã dùng (`Sync All Fields` / `Sync Only Labels`).

---

### Nhóm 12 — Value dynamic field qua luồng ghi PIW / PIM đang chạy

- **BR-27** — **`Sync All Fields` ghi cả value dynamic field.** IF một sync request chạy ở mode `Sync All Fields` THEN ngoài mapping và `labels`, ghi thêm value của **mọi** dynamic field đang mở của PI xuống record PIW / PIM trong `Sync Period` đã chọn
  - Value ghi xuống là value **tại thời điểm lượt sync chạy**; field đang **trống** trên PI thì ghi **trống** xuống record — như BR-23.
  - Record bị cổng lock Restricted Industries SKIP (02-F01 BR-06) thì value dynamic field cũng giữ nguyên, cùng mapping và `labels`.
  - `Sync Only Labels` **không** chạm cột dynamic field.
- **BR-28** — **Job tính WS/MS chụp value dynamic field.** IF job tính WS/MS ghi record PIW / PIM của **kỳ mới tính** THEN chụp value của **mọi** dynamic field đang mở trên PI tại lúc tính vào record, cùng lúc chụp Industry, Standard Category, Model, Brand, Label ([`ws-ms-calculation.md`](https://git.portal.younetmedia.com/YNM/product-ai-docs/-/blob/feature/dynamic-field/_context/products/ecomheat/ws-ms-calculation.md) mục 7)
  - Field đang **trống** trên PI thì để **trống** trên record.
  - **Tuần được tính lại** chỉ cập nhật số, **không** chụp lại value — như mapping và label. Value đổi sau lúc tính thì ECI sync lại (BR-23, BR-27).
- **BR-29** — **Sync industry chép được value dynamic field.** IF Data Team chạy Sync industry (setup Industry mới hoặc kích hoạt lại Industry cũ) THEN value dynamic field là một trong các field **chỉ định được** trong danh sách field cập nhật, như các field đang có; được chỉ định thì ghi value của PI tại lúc chạy xuống record
  - Dùng cách chỉ định field cập nhật đang có của sync adhoc Data Team — luồng không phải sửa (PRD-07 S11 #26).
  - Cổng lock Restricted Industries áp như hiện tại: record bị SKIP thì value dynamic field cũng giữ nguyên.

---

## S3. Edge Cases

> Chỉ **case đặc biệt**. Validation từng value đã nằm ở bảng *Kiểu field & quy tắc nhận value* và cột `Validation` của Field table (S2) — không lặp lại ở đây.
> `[PM]` = Product Management · `[Sync]` = Report Synchronization. Mốc thời gian của job nền: S4.

| EC ID | Loại | Trigger | Hành vi hệ thống | User message |
|---|---|---|---|---|
| EC-01 | [PM] System error | Job nền gặp **lỗi hạ tầng** khi đang ghi — service / DB không phản hồi, mất kết nối, restart — sau khi đã commit được một số lô | Job chuyển sang **trạng thái treo**, giữ nguyên tập PI đã chốt, **con trỏ tiến độ** và các lô đã commit; tự thử lại theo **giãn cách tăng dần** (1 phút → 5 phút → 15 phút) trong **trần treo** (S4). **Mỗi lần treo** có trần treo riêng: job resume rồi treo lại thì trần treo và giãn cách thử lại tính lại từ đầu (từ 1 phút). Service sống lại trong trần thì **resume từ đúng con trỏ** — không ghi lại lô đã commit — và chạy tới hết. Hết trần treo thì đặt `Failed`, **giữ các lô đã commit**; lịch sử thao tác (BR-19) chỉ có PI đã ghi thật; toast nêu số PI đã ghi và số PI chưa ghi (BR-16). Lỗi **không phải hạ tầng** (vd field đã bị xóa — EC-10) **không** treo: `Failed` ngay | → S5.2 `job.paused` (toast vàng cam lúc treo, ô `Progress` đánh dấu `job.statusPaused`) · `job.failed` / `job.failedSkipped` (hết trần) |
| EC-02 | [PM] Timeout | Job nền chạy quá **trần thời gian một lượt** (S4) | Dừng job, đặt `Failed`, giữ phần đã ghi và nêu số PI đã ghi / chưa ghi như EC-01; **không** treo chờ retry | → S5.2 `job.failed` / `job.failedSkipped` |
| EC-03 | [PM] System error | Lượt ghi ngay (**< 1.000 PI**, không xuống job nền — BR-16) lỗi giữa đường | Lượt này ghi trong **một transaction** → **không PI nào** đổi value, không sinh dòng lịch sử. Lựa chọn PI đã bị xóa theo BR-12, user chọn lại phạm vi rồi chạy lượt mới | → S5.2 `bulk.updateFailed` (toast đỏ nhạt, nêu `0` PI) |
| EC-04 | [PM] Concurrent | Hai đường ghi đụng nhau trên **cùng PI + cùng field**: hai member cùng sửa trên bảng, hoặc một member sửa trong lúc job nền của người khác đang chạy trên PI đó | **Ghi đè — ai xong sau thắng** (BR-18); hệ thống không so phiên bản, không chặn, không cảnh báo. Mỗi lần ghi vẫn sinh **một dòng lịch sử** riêng (BR-19). Bảng **không** tự nạp lại — value người kia đang thấy có thể là value cũ tới lần nạp lại kế tiếp. Áp cả cho job **treo rồi resume** (EC-01): value ECI sửa tay trong lúc job treo **bị job ghi đè** khi resume, vì tập PI và value của lượt đã chốt từ trước (BR-12) | Không có message |
| EC-05 | [PM] Concurrent | PI bị **xóa** hoặc **archive** trước khi được ghi tới: PI trong tập đã chốt (BR-12) của job nền hoặc của lượt ghi ngay (< 1.000 PI), hoặc PI đang được sửa trên ô bảng (BR-09). PI đổi industry hay không còn khớp bộ lọc **không** thuộc case này — vẫn chạy theo tập đã chốt (BR-12, EC-06) | Lượt hàng loạt — job nền lẫn lượt ghi ngay: **bỏ qua** PI đó, lượt **không** `Failed`, không sinh dòng lịch sử cho PI bị bỏ qua; lượt ghi ngay vẫn ghi các PI còn lại, không coi là lỗi EC-03. Toast khi xong nêu **số PI đã cập nhật** (BR-16) và **số PI bị bỏ qua**.<br>Lưu một PI trên ô bảng: **không lưu**, không sinh dòng lịch sử, ô xử lý như EC-14 | → S5.2 `job.doneSkipped` (job gắn) · `job.doneSkippedClear` (job gỡ) · `bulk.updatedSkipped` (lượt ghi ngay) · `toast.updateFailed` (ô bảng) |
| EC-06 | [PM] Concurrent | Số PI khớp bộ lọc **đổi** trong lúc popup gắn / gỡ đang mở (người khác thêm, xóa, đổi industry của PI) | Con số xem trước — `Apply to`, số PI bị ghi đè (BR-14), số PI thật sự mất value (BR-15) — là **ảnh chụp lúc mở popup / lúc chọn field**; tập chạy là tập **chốt lúc bấm nút xác nhận** (BR-12). Hệ thống **không** chặn, **không** ép mở lại popup; số PI báo khi xong có thể **lệch** con số đã xem trước | Không có message |
| EC-07 | [PM] Đổi trạng thái giữa chừng | Quyền `Can edit product item` bị gỡ **sau** khi job nền đã chốt tập PI | Job **chạy tới hết** trên tập đã chốt (BR-12, BR-17) — quyền chỉ xét tại **lúc chốt**. Màn hình thoát Edit Mode và xóa lựa chọn PI theo BR-02 — ở lần ghi kế tiếp hoặc khi nạp lại trang; account đó **không** tạo được lượt mới | → S5.2 `perm.viewOnly` |
| EC-08 | [PM] [Sync] System error | Không nạp được **danh sách PI** của bảng, hoặc không nạp được **danh sách dynamic field** (BR-04) | Bảng: hiện lỗi kèm nút `Retry`, **không** hiện bảng rỗng như thể không có PI. Popup gắn / gỡ hàng loạt: dropdown `Segmentation` hiện lỗi, **disable** nút xác nhận — không chạy lượt trên danh sách field rỗng. Column picker và panel `Filter By`: nhóm `Segmentation` hiện lỗi, các nhóm còn lại dùng bình thường. Popup `Create Sync Request`: tooltip `ⓘ` của `Sync Only Segmentation` hiện `sync.modeTipTitle` rồi chữ `Segmentation` thay cho danh sách field (BR-22); tạo request vẫn bình thường | → S5.2 `list.error` / `field.loadError` / `sync.modeDynamicTip` |
| EC-09 | [PM] Policy / Limit | Số job nền đang chạy chạm **trần năng lực hệ thống** (S4) | Lượt mới **nằm chờ tới lượt**, không báo lỗi, **không** có trần thời gian chờ. Ô `Progress` tính job chờ vào `N` và hiện job đó **như job đang chạy**, tiến độ 0 % — UI không phân biệt job chờ với job đang chạy; tập PI đã chốt (BR-12) giữ nguyên trong lúc chờ. Đồng hồ trần thời gian một lượt (EC-02) chỉ chạy khi job bắt đầu ghi | Không có message |
| EC-10 | [PM] Concurrent | Field đang 0 value bị xóa (BR-21) đúng lúc một job nền đã chốt tập trên field đó nhưng **chưa commit lô nào** | Job dừng, đặt `Failed`, không PI nào đổi value; không treo (EC-01) vì không phải lỗi hạ tầng | → S5.2 `job.failed` |
| EC-11 | [Sync] Policy / Limit | PI trong sync request `Sync Only Segmentation` **chưa có record PIW / PIM** ở period đã chọn (period đó PI không có doanh số) | **SKIP** PI đó theo BR-23. Request kết thúc bình thường, cột `Status` = `Synced` theo [02-F01 EC-07](https://git.portal.younetmedia.com/YNM/product-ai-docs/-/blob/feature/dynamic-field/EcomHeat/specs/02-lock-industry-sync/02-F01-exclude-locked-industries-sync.md) | N/A (xử lý nền) |
| EC-12 | [Sync] Policy / Limit | **Toàn bộ** record trong phạm vi request bị cổng lock Restricted Industries SKIP (BR-24) | Request kết thúc **bình thường**, không `Failed`; không value nào xuống record; log lý do skip = lock theo 02-F01 EC-01 | N/A (xử lý nền) |
| EC-13 | [Sync] Concurrent | Một sync request `Sync All Fields` và một request `Sync Only Segmentation` cùng ghi **một record** PIW / PIM | Ghi **lần lượt** (02-F01 EC-13). Cột segmentation — cả hai mode cùng ghi (BR-23, BR-27) — mang value của lượt hoàn tất **sau cùng**. Mapping và `labels` chỉ `Sync All Fields` ghi, nên `Sync Only Segmentation` hoàn tất sau **không** đè mapping và `labels` mà lượt kia vừa ghi | N/A (xử lý nền) |
| EC-14 | [PM] System error | Lưu value **một PI** trên ô bảng (BR-09) gặp lỗi hệ thống hoặc timeout | **Không lưu**: value của PI giữ nguyên, không sinh dòng lịch sử. Ô **giữ trạng thái sửa với value vừa gõ** để user lưu lại, hoặc `Esc` để hủy và trả về value cũ | → S5.2 `toast.updateFailed` (toast đỏ nhạt) |
| EC-15 | [PM] System error | Đếm **số PI xem trước** — số PI bị ghi đè (BR-14) hoặc số PI thật sự mất value (BR-15) — lỗi hoặc timeout | Popup hiện lỗi **tại chỗ con số** kèm link `Retry` để đếm lại; **disable** nút xác nhận (`Assign to all` / `Clear value`) tới khi đếm được — không chạy lượt khi chưa biết số PI bị ghi đè / mất value. Cùng cách EC-08 xử lý danh sách field | → S5.2 `preview.countError` |
| EC-16 | [PM] System error | Mở chi tiết segmentation của một PI (BR-20) lỗi hoặc timeout | Popup hiện trạng thái **Error** theo pattern chung của `ux-standards.md` (icon lỗi, thông báo, nút `Retry`), **không** hiện khối `Current values` / `Action history` rỗng như thể PI chưa có value | → S5.2 `detail.loadErrorTitle` + `detail.loadErrorDesc`, theo pattern Error của [`_context/ux-standards.md`](https://git.portal.younetmedia.com/YNM/product-ai-docs/-/blob/feature/dynamic-field/_context/ux-standards.md) |

> **Lưu ý QC:** EC-01 và EC-03 khác nhau ở **ngưỡng 1.000 PI** (BR-16) — dưới ngưỡng là all-or-nothing trong request, từ ngưỡng trở lên là ghi theo lô và **giữ** phần đã ghi. Dựng data cho EC-01 phải chặn service **sau** khi ít nhất một lô đã commit, và test **cả hai nhánh**: service sống lại **trong** trần treo (job resume, chạy tới hết) và service chết **quá** trần treo (job `Failed`, giữ phần đã ghi).
> Lỗi / timeout / gián đoạn **của chính lượt sync** (không riêng mode mới) đã define ở 02-F01 EC-06 — mode `Sync Only Segmentation` thừa hưởng, không define lại.

---

## S4. Non-functional Requirements

> Múi giờ mọi mốc: **GMT+7**. Mốc phát biểu theo góc nhìn nghiệp vụ — Dev tự chọn cách đạt.
> Số liệu **PM chốt 12/10/2026**. Dev Lead xác nhận khả thi và nghiệm thu P50 / P95 trên staging ở technical spec — không đạt thì quay lại PM, không tự nới số. Trần số job song song do Dev / Infra chốt ở technical spec.

### 4.1 Lượt ghi hàng loạt & job nền

| Mốc | Số liệu | Đo bằng |
|---|---|---|
| **Lượt ghi ngay** (< 1.000 PI) — bấm xác nhận → toast kết quả | P95 ≤ **5 giây** ở 999 PI | k6 trên staging, 3 cỡ phạm vi: 10 · 500 · 999 PI |
| **Job nền** — bắt đầu ghi → kết thúc, không tính thời gian chờ hàng đợi (EC-09) | P50 ≤ **5 phút** · P95 ≤ **15 phút** cho **50.000 PI** (trần một lượt) | Job log staging, phạm vi 1.000 · 10.000 · 50.000 PI |
| **Trần thời gian một lượt** job nền (EC-02) | **60 phút** kể từ lúc job bắt đầu ghi → tự dừng, `Failed`, giữ phần đã ghi | Job log |
| **Trần treo** khi lỗi hạ tầng (EC-01) | **60 phút** cho **mỗi lần treo**, kể từ lần thử lại đầu tiên của lần treo đó; giãn cách thử lại 1 → 5 → 15 phút, sau đó giữ 15 phút. Resume rồi treo lại thì tính lại từ đầu | Job log: mốc treo ↔ mốc `Failed` |
| **Số job nền chạy song song** | Benchmark **11 job** cùng lúc (mỗi ECI member một lượt); trần thật do Dev / Infra chốt, vượt trần thì hàng đợi hấp thụ (EC-09) | k6 11 VU trên staging |
| **Xem trước số PI** (BR-14, BR-15) — chọn field → hiện con số, kể cả phạm vi 50.000 PI khớp bộ lọc | P95 ≤ **3 giây** | k6 trên staging, phạm vi 50.000 PI |
| **Data freshness** — value ghi xong hiện trên bảng, chi tiết PI và bộ lọc | Ngay ở **lần nạp lại kế tiếp** sau khi lượt ghi commit; snapshot xuống PIW / PIM chỉ đổi khi job tính WS/MS ghi kỳ mới (BR-28) hoặc qua lượt sync (BR-23, BR-27) | Ghi value → nạp lại → lọc theo value mới ra đúng PI |

**Ghi chú cho Dev / QC:**

- Đồng hồ **trần một lượt** và **trần treo** là hai đồng hồ **độc lập**: job treo thì đồng hồ trần một lượt **tạm dừng**, resume thì chạy tiếp. Gộp làm một thì job khỏe mạnh gặp sự cố hạ tầng 50 phút sẽ bị `Failed` oan.
- Trần treo tính lại ở mỗi lần treo, nên job treo nhiều lần không bị `Failed` vì cộng dồn. Tổng thời gian **ghi** của job vẫn bị chặn bởi trần một lượt — job không chạy vô hạn.
- Thời gian nằm chờ hàng đợi (EC-09) **không có trần** và không tính vào trần một lượt.
- Job nền ghi theo **lô** và commit từng lô — mốc P50 / P95 đo trên lượt chạy trọn vẹn, không có sự cố.

### 4.2 Thao tác trên màn hình

| Mốc | Số liệu | Đo bằng |
|---|---|---|
| Lưu value **một PI** trên bảng — `Enter` → ô rời trạng thái sửa, toast hiện | P95 ≤ **2 giây** | k6 trên staging |
| Mở danh sách PI có bật cột dynamic field và áp bộ lọc theo field | P95 ≤ **3 giây** cho trang **100** dòng, kể cả khi áp đủ điều kiện lọc của 4 field go-live cộng điều kiện khác của panel | k6 trên staging, kho ≥ 1 triệu PI |
| Mở chi tiết segmentation của một PI | P95 ≤ **2 giây**, PI có ≤ 200 dòng lịch sử | k6 trên staging |
| Người dùng đồng thời | **11** ECI member cùng thao tác (mỗi người một industry) không làm các mốc trên vượt P95 | k6 11 VU trên staging |

---

## S5. UX Requirements

### 5.1 Display Rules

> Rules chung → [`_context/ux-standards.md`](https://git.portal.younetmedia.com/YNM/product-ai-docs/-/blob/feature/dynamic-field/_context/ux-standards.md). Mục này chỉ ghi **exception / override** cho 07-F01.

| Đối tượng | Quy tắc |
|---|---|
| Value field **Number** — bảng, ô nhập, chi tiết PI, lịch sử, chip bộ lọc, PIW / PIM | Hiển thị **đúng như lưu**: không dấu phân cách hàng nghìn, không rút gọn K / M / B (`1000.3` · `1500.5` · `0`). Override chuẩn chung *Số nguyên lớn* — đây là giá trị thuộc tính ECI phải đọc chính xác |
| Số đếm PI — `Apply to`, số PI bị ghi đè / mất value, link chọn toàn bộ, toast, ô `Progress` | Số nguyên đầy đủ có dấu phân cách nghìn (`12,000` · `50,000`), **không** rút gọn K / M / B — con số ECI phải đối chiếu với kết quả thật |
| Value trống | Bảng và `Current values`: `field.notSet` chữ nghiêng, màu nhạt · Lịch sử thao tác gỡ value: `—` màu nhạt |
| Thời điểm ở `Action history` | Theo chuẩn chung `DD/MM/YYYY HH:mm`, GMT+7 |
| Ngôn ngữ hiển thị | UI mặc định **tiếng Anh**; bản tiếng Việt dùng khi account đổi ngôn ngữ |

### 5.2 UI Messages

> Chỉ string **động / contextual**. Nhãn tĩnh, tên cột, tên nút, tiêu đề popup → đọc prototype.
> Placeholder Dev thay lúc render: `[N]` = con số chính của câu · `[TOTAL]` = số PI trong phạm vi · `[FIELD]` = tên field; lượt gỡ nhiều field thì nối tên các field bằng `, ` (vd `Pack Size, Pack Type`) · `[FROM]` / `[TO]` = số user nhập ở `min` / `max` của bộ lọc, hiển thị theo S5.1 dòng 1 · `[TEXT]` = chuỗi user nhập ở `Contains ...` · `[MIN]` / `[MAX]` = cận dưới / cận trên của Number (`0` / `1000000`, không dấu phân cách — S5.1 dòng 1) · `[MINJOB]` = ngưỡng chạy nền (`1,000`) · `[LIMIT]` = trần hàng loạt (`50,000`) · `[MAXLEN]` = trần độ dài field Text (`255`) · `[OK]` / `[FAIL]` / `[SKIP]` = số PI thành công / thất bại / bị bỏ qua, theo định nghĩa ở BR-16 · `[N]` của toast kết quả và `[OK]` đếm theo định nghĩa *số PI đã cập nhật* ở BR-16 · `[CHARS]` = danh sách ký tự vi phạm cách nhau bằng khoảng trắng · `[FIELDS]` = tên mọi segmentation đang mở theo BR-04, thứ tự tạo field, **mỗi tên một dòng** (vd Pack Size · Base Size · Bundle · Pack Type).

**Bảng & cột**

| Key | Ngữ cảnh | EN | VN |
|---|---|---|---|
| `field.notSet` | Ô value của PI chưa gắn (BR-05) | Not set | Chưa gắn |
| `field.columnHint` | Tooltip header cột segmentation | [gợi ý theo kiểu: `value.hintNumber` / `value.hintText`] | [gợi ý theo kiểu] |
| `field.loadError` | Không nạp được danh sách field (EC-08) — Column picker, panel `Filter By`, dropdown `Segmentation` | Unable to load the segmentation list. Please try again. | Không tải được danh sách segmentation. Vui lòng thử lại. |
| `list.loading` | Bảng đang nạp | Loading results... | Đang tải kết quả... |
| `list.error` | Không nạp được danh sách PI (EC-08) | Unable to load the product list. Please try again. | Không tải được danh sách sản phẩm. Vui lòng thử lại. |
| `list.empty` | Không PI nào khớp bộ lọc | No product item matches the selected filters. | Không có product item nào khớp bộ lọc đã chọn. |
| `perm.viewOnly` | Alert khi thiếu `Can edit product item` (BR-02, EC-07) | View-only mode — segmentation values are read-only. Editing requires Can edit product item. | Chế độ chỉ xem — không sửa được value segmentation. Cần quyền Can edit product item. |

**Bộ lọc** *(BR-06 → BR-08)*

| Key | Ngữ cảnh | EN | VN |
|---|---|---|---|
| `filter.chipRange` | Chip khi nhập cả `min` và `max` | [FIELD]: [FROM]–[TO] | [FIELD]: [FROM]–[TO] |
| `filter.chipMin` | Chip khi chỉ nhập `min` | [FIELD]: ≥ [FROM] | [FIELD]: ≥ [FROM] |
| `filter.chipMax` | Chip khi chỉ nhập `max` | [FIELD]: ≤ [TO] | [FIELD]: ≤ [TO] |
| `filter.chipContains` | Chip của field Text | [FIELD]: “[TEXT]” | [FIELD]: “[TEXT]” |
| `filter.chipUnset` | Chip khi tick `Only items without a value` | [FIELD]: Not set | [FIELD]: chưa gắn |

**Ô nhập value & validation** *(BR-09, BR-10; dùng chung với popup `Set Segmentation`)*

| Key | Ngữ cảnh | EN | VN |
|---|---|---|---|
| `value.editTooltip` | Hover ô value trong Edit Mode | Click to edit · Enter or click outside to save · leave empty to clear · Esc to cancel | Bấm để sửa · Enter hoặc bấm ra ngoài để lưu · để trống để gỡ value · Esc để huỷ |
| `value.hintNumber` | Dòng gợi ý dưới ô nhập field Number | Number · [MIN] – [MAX] | Số · [MIN] – [MAX] |
| `value.hintNumberMore` | Tooltip `?` field Number | Decimals use a dot (.) with digits on both sides — type 0.5, not .5. Commas (,) are not accepted anywhere — type 1500.5, not 1,500.5. No decimal limit. Extra zeros are dropped: 1500.50 → 1500.5 · 20.00 → 20 · 007 → 7. | Phần thập phân dùng dấu chấm (.), có chữ số ở cả hai bên — gõ 0.5, không gõ .5. Không nhận dấu phẩy (,) ở bất kỳ vị trí nào — gõ 1500.5, không gõ 1,500.5. Không giới hạn số chữ số thập phân. Số 0 thừa được bỏ: 1500.50 → 1500.5 · 20.00 → 20 · 007 → 7. |
| `value.hintText` | Dòng gợi ý dưới ô nhập field Text | Text · up to 255 characters · letters, digits, space and . , - _ · number-like values are not accepted | Text · tối đa 255 ký tự · chữ, số, khoảng trắng và . , - _ · không nhận value dạng số |
| `value.hintTextMore` | Tooltip `?` field Text | Every other character is not accepted — including / \ " ' * ; ? [ ] ~ ! $ { } < > # @ & \| + = : % ( ), emoji, line breaks and tabs. Number-like values (5, -5, 1.5, 1 000) are not accepted. | Mọi ký tự khác đều không nhận — gồm / \ " ' * ; ? [ ] ~ ! $ { } < > # @ & \| + = : % ( ), emoji, xuống dòng và tab. Không nhận value dạng số (5, -5, 1.5, 1 000). |
| `err.notNumber` | Number: có ký tự không phải chữ số / dấu chấm, hoặc thiếu chữ số ở một bên dấu chấm (`.5` · `5.`) | Only numbers are accepted. | Chỉ nhận số. |
| `err.comma` | Number: có dấu phẩy | Commas (,) are not accepted. Use a dot (.) for decimals, e.g. 1500.5. | Không nhận dấu phẩy (,). Phần thập phân dùng dấu chấm (.), vd 1500.5. |
| `err.negative` | Number: số âm | Negative numbers are not accepted. | Không nhận số âm. |
| `err.range` | Number: ngoài khoảng | Value must be between [MIN] and [MAX]. | Value phải nằm trong khoảng [MIN] – [MAX]. |
| `err.tooLong` | Text: dài quá 255 ký tự sau khi trim | Up to [MAXLEN] characters. | Tối đa [MAXLEN] ký tự. |
| `err.notText` | Text: value dạng số | Number-like values (digits with only + - . , or spaces) are not accepted. | Không nhận value dạng số (chữ số kèm + - . , hoặc khoảng trắng). |
| `err.invalidChars` | Text: ký tự ngoài danh sách cho phép | Not accepted: [CHARS] — use letters, digits, space and . , - _ only. | Không nhận ký tự: [CHARS] — chỉ dùng chữ, số, khoảng trắng và . , - _ |
| `toast.updated` | Lưu value một PI thành công (BR-09) — toast xanh lá | Product item updated. | Đã cập nhật product item. |
| `toast.updateFailed` | Lưu value một PI lỗi (EC-14) — toast đỏ nhạt | Unable to update the product item. | Không cập nhật được product item. |

**Chọn phạm vi & popup hàng loạt** *(BR-11 → BR-15)*

| Key | Ngữ cảnh | EN | VN |
|---|---|---|---|
| `bulk.selectedCount` | Thanh thao tác khi có PI được tick | [N] Items are selected. | [N] sản phẩm đang được chọn. |
| `bulk.selectAll` | Link chọn toàn bộ PI khớp bộ lọc (≤ 50.000) | Select All [N] Items | Chọn toàn bộ [N] sản phẩm |
| `bulk.allSelected` | Đã chọn toàn bộ PI khớp bộ lọc | All items matching the current filter are selected. | Đang chọn toàn bộ sản phẩm khớp bộ lọc hiện tại. |
| `bulk.limitShort` | Ghi chú thay link chọn toàn bộ khi > 50.000 PI | Limit [LIMIT] product items / bulk action · [N] match the current filter | Giới hạn [LIMIT] product item / lượt hàng loạt · [N] khớp bộ lọc hiện tại |
| `bulk.limit` | Tooltip của `bulk.limitShort` | Bulk actions cover at most [LIMIT] product items — [N] match the current filter. Narrow the filter to select them all. | Thao tác hàng loạt tối đa [LIMIT] product item — hiện có [N] khớp bộ lọc. Siết bộ lọc lại để chọn được toàn bộ. |
| `bulk.updated` | Lượt < 1.000 PI xong (BR-16) — toast xanh lá | [N] product items updated successfully. | Cập nhật thành công [N] product item. |
| `bulk.updatedSkipped` | Lượt < 1.000 PI xong nhưng có PI bị bỏ qua (EC-05) — toast xanh lá | [N] product items updated successfully. [SKIP] product items skipped — deleted or archived. | Cập nhật thành công [N] product item. Bỏ qua [SKIP] product item đã bị xóa hoặc archive. |
| `bulk.updateFailed` | Lượt < 1.000 PI lỗi (EC-03) — toast đỏ nhạt | Update failed — 0 product items updated. | Cập nhật thất bại — 0 product item được cập nhật. |
| `set.selectFieldFirst` | Placeholder `New value` khi chưa chọn field | Select a segmentation first | Chọn segmentation trước |
| `set.fieldRequired` | Bấm xác nhận khi chưa chọn `Segmentation` | Segmentation is required. | Vui lòng chọn segmentation. |
| `set.valueRequired` | Bấm xác nhận khi `New value` trống | Value is required. | Vui lòng nhập value. |
| `set.overwrite` | Cảnh báo có PI bị ghi đè (BR-14) | [N] of [TOTAL] product items in scope already hold a value in [FIELD] — it will be overwritten. | [N]/[TOTAL] product item trong phạm vi đang có value ở [FIELD] — value cũ sẽ bị ghi đè. |
| `set.overwriteNone` | Không PI nào bị ghi đè (BR-14) | No product item in scope holds a value in [FIELD] yet. | Chưa product item nào trong phạm vi có value ở [FIELD]. |
| `preview.countError` | Đếm số PI xem trước lỗi (EC-15) — thay chỗ con số ở `set.overwrite` / `clear.impact`, kèm link `Retry` | Unable to count the affected product items. | Không đếm được số product item bị ảnh hưởng. |
| `set.async` | Phạm vi ≥ 1.000 PI ở popup `Set Segmentation` (BR-16) | From [MINJOB] product items the job runs in the background. You can keep working — track it in Progress on the header. | Từ [MINJOB] product item trở lên, job chạy nền. Bạn làm việc khác được — theo dõi ở ô Tiến trình trên header. |
| `clear.fieldRequired` | Bấm xác nhận khi chưa chọn field | Select at least one segmentation. | Chọn ít nhất 1 segmentation. |
| `clear.impact` | Số PI thật sự mất value (BR-15) — `[N]` tô đỏ đậm | [N] product items in scope will have their values cleared. | [N] product item trong phạm vi sẽ bị gỡ value. |
| `clear.nothing` | Không PI nào mất value (BR-15) | No product item in scope has a value to clear. | Không có product item nào trong phạm vi có value để gỡ. |
| `clear.async` | Phạm vi ≥ 1.000 PI ở popup `Clear Segmentation value` (BR-16) | From [MINJOB] product items the job runs in the background. Track it in Progress on the header. | Từ [MINJOB] product item trở lên, job chạy nền. Theo dõi ở ô Tiến trình trên header. |

**Job nền & ô `Progress`** *(BR-16, BR-17, EC-01, EC-02, EC-05)*

| Key | Ngữ cảnh | EN | VN |
|---|---|---|---|
| `job.started` | Tiêu đề toast xanh dương lúc job bắt đầu | Processing in background | Đang xử lý nền |
| `job.startedSet` | Mô tả toast bắt đầu — gắn value | Assigning [FIELD] to [N] product items. Track it in Progress on the header. | Đang gắn [FIELD] cho [N] product item. Theo dõi ở ô Tiến trình trên header. |
| `job.startedClear` | Mô tả toast bắt đầu — gỡ value | Clearing [FIELD] on [N] product items. Track it in Progress on the header. | Đang gỡ [FIELD] trên [N] product item. Theo dõi ở ô Tiến trình trên header. |
| `job.doneSet` | Toast xanh lá — gắn value xong | [FIELD] assigned to [N] product items. | Đã gắn [FIELD] cho [N] product item. |
| `job.doneClear` | Toast xanh lá — gỡ value xong | [FIELD] cleared on [N] product items. | Đã gỡ [FIELD] trên [N] product item. |
| `job.doneSkipped` | Toast xanh lá — job gắn value xong nhưng có PI bị bỏ qua (EC-05) | [FIELD] assigned to [N] product items. [SKIP] product items skipped — deleted or archived. | Đã gắn [FIELD] cho [N] product item. Bỏ qua [SKIP] product item đã bị xóa hoặc archive. |
| `job.doneSkippedClear` | Toast xanh lá — job gỡ value xong nhưng có PI bị bỏ qua (EC-05) | [FIELD] cleared on [N] product items. [SKIP] product items skipped — deleted or archived. | Đã gỡ [FIELD] trên [N] product item. Bỏ qua [SKIP] product item đã bị xóa hoặc archive. |
| `job.failed` | Toast đỏ nhạt — job `Failed` (EC-01, EC-02, EC-10) | [FIELD]: [OK] product items updated successfully, [FAIL] product items failed. | [FIELD]: [OK] product item cập nhật thành công, [FAIL] product item cập nhật thất bại. |
| `job.failedSkipped` | Toast đỏ nhạt — job `Failed` và có PI bị bỏ qua (EC-01, EC-02, EC-05) | [FIELD]: [OK] product items updated successfully, [FAIL] product items failed. [SKIP] product items skipped — deleted or archived. | [FIELD]: [OK] product item cập nhật thành công, [FAIL] product item cập nhật thất bại. Bỏ qua [SKIP] product item đã bị xóa hoặc archive. |
| `job.pausedTitle` | Tiêu đề toast vàng cam — job treo (EC-01) | Waiting to retry | Đang chờ thử lại |
| `job.paused` | Mô tả toast treo | [FIELD]: service not responding. The job will retry automatically and resume where it stopped. | [FIELD]: service không phản hồi. Job sẽ tự thử lại và chạy tiếp từ chỗ đã dừng. |
| `job.running` | Tiêu đề khối job đang chạy trong ô `Progress` | Running jobs | Tiến trình đang chạy |
| `job.statusPaused` | Tag cạnh job đang treo (EC-01) | Paused — retrying | Đang treo — chờ thử lại |
| `job.empty` | Ô `Progress` không có job nào — chuỗi dùng chung với job nền đang chạy, thay chuỗi EN cũ `Not found item!` | No running jobs | Không có tiến trình nào đang chạy |

**Chi tiết segmentation của một PI** *(BR-20, EC-16)*

| Key | Ngữ cảnh | EN | VN |
|---|---|---|---|
| `detail.noHistory` | PI chưa có lịch sử thao tác | No action yet | Chưa có thao tác |
| `history.set` | Nhãn loại thao tác gắn hoặc sửa value trong `Action history` (BR-19) | Set | Gắn |
| `history.cleared` | Nhãn loại thao tác gỡ value trong `Action history` (BR-19) | Cleared | Gỡ |
| `detail.loadErrorTitle` | Tiêu đề trạng thái Error khi mở chi tiết segmentation lỗi / timeout (EC-16) | Unable to load the segmentation detail. | Không tải được chi tiết segmentation. |
| `detail.loadErrorDesc` | Mô tả trạng thái Error, kèm nút `Retry` (EC-16) | Please try again. | Vui lòng thử lại. |

**Report Synchronization** *(BR-22 → BR-26)*

| Key | Ngữ cảnh | EN | VN |
|---|---|---|---|
| `sync.modeNote` | Ghi chú nghiêng, màu đỏ ngay dưới radio `Sync All Fields` và `Sync Only Segmentation` | (Apply Restricted Industries) | (Apply Restricted Industries) — *giữ chuỗi EN trên UI* |
| `sync.modeNoteTip` | Tooltip khi di chuột vào `sync.modeNote` (BR-24) — dùng chung cho `Sync All Fields` (02-F01) và `Sync Only Segmentation` | Records in locked periods of Restricted Industries are skipped. Other records are still updated. | Record của Restricted Industries ở period đã khóa bị bỏ qua. Các record khác vẫn được cập nhật. |
| `sync.modeTipTitle` | Dòng đầu tooltip `ⓘ` của mọi mode; các dòng sau là field, mỗi field một dòng | Updates these fields to PIW/PIM: | Cập nhật các field sau xuống PIW/PIM: |
| `sync.modeAllTip` | Tooltip `ⓘ` cạnh `Sync All Fields` — sau `sync.modeTipTitle` | Standard Category<br>Industry<br>Brand<br>Product Line<br>Model<br>Labels<br>Segmentation | *giữ chuỗi EN trên UI* |
| `sync.modeLabelsTip` | Tooltip `ⓘ` cạnh `Sync Only Labels` — sau `sync.modeTipTitle` | Labels | *giữ chuỗi EN trên UI* |
| `sync.modeDynamicTip` | Tooltip `ⓘ` cạnh `Sync Only Segmentation` — sau `sync.modeTipTitle` (BR-22); không nạp được danh sách segmentation thì hiện chữ `Segmentation` (EC-08) | [FIELDS] | [FIELDS] |

### 5.3 UI States & Interactions

> Chỉ ghi behavior đặc thù feature. Pattern chuẩn (skeleton loading, empty, error, pulse-dot) → [`_context/ux-standards.md`](https://git.portal.younetmedia.com/YNM/product-ai-docs/-/blob/feature/dynamic-field/_context/ux-standards.md).

| Component | Trigger | Behavior | Prototype ref |
|---|---|---|---|
| Cột segmentation (dynamic field) | Cột đang bật | Header và ô của cột segmentation có **nền nhấn** khác cột hệ thống để nhận ra ngay cột nào là field; header có tooltip `field.columnHint` | Product Management — bảng (ảnh S2 nhóm 1) |
| Ô value trong Edit Mode | Hover · bấm · lưu · lỗi | Hover hiện biểu tượng bút cạnh value; bấm chuyển sang ô nhập có focus; lưu xong ô trở lại dạng hiển thị; lỗi thì ô **viền đỏ** kèm tooltip đỏ `err.*` ngay dưới ô, sau mỗi lần sửa đổi theo vi phạm còn lại, biến mất ngay khi hết vi phạm (BR-10); lưu lỗi hệ thống thì ô giữ trạng thái sửa với value vừa gõ (EC-14) | Product Management — bảng, Edit Mode (ảnh S2 nhóm 4); EC-14: Prototype Controls → `Server error` = `Save 1 PI` |
| Nút `Progress (N)` trên header | Có ≥ 1 job chưa kết thúc — đang chạy, treo hoặc chờ | Nền đổi sang nhấn kèm **pulse-dot (warning)**; `N` = số job chưa kết thúc (đang chạy, treo, chờ). Bấm mở popover danh sách job theo BR-17; job kết thúc thì rời popover ngay sau toast kết quả | Header Product Management (ảnh S2 nhóm 8) |
| Job trong ô `Progress` | Job treo (EC-01) | Thanh tiến độ đổi sang **màu cảnh báo** (vàng cam), giữ nguyên % đã đạt, kèm tag `job.statusPaused`; resume thì thanh về màu thường và chạy tiếp | Ô `Progress` (ảnh S2 nhóm 8) |
| Toast | Job nền bắt đầu · kết thúc thành công · `Failed` · treo | 4 màu cố định, góc **phải trên**: bắt đầu **xanh dương** · thành công **xanh lá** · `Failed` **đỏ nhạt** · treo **vàng cam**. Toast thành công / bắt đầu tự đóng sau 4 giây, `Failed` / treo sau 6 giây; đóng tay được | Thanh Prototype Controls → `Toast` (ảnh dưới) |
| Popup `Set Segmentation` | Chọn field · phạm vi ≥ 1.000 PI | Cảnh báo ghi đè `set.overwrite` dạng alert **vàng** chỉ khi `[N]` > 0; `set.async` dạng alert vàng khi phạm vi chạm ngưỡng; lỗi kiểu dữ liệu hiện ngay khi gõ, lỗi bắt buộc chỉ sau khi bấm `Assign to all`; đang đếm số PI thì chỗ con số hiện **skeleton** (pattern Loading của `ux-standards.md`), nút xác nhận disable (BR-14); đếm số PI lỗi thì hiện `preview.countError` kèm link `Retry`, nút xác nhận disable (EC-15) | Popup `Set Segmentation` (ảnh S2 nhóm 6); EC-15: Prototype Controls → `Server error` = `Preview count`; trạng thái đang đếm: chưa có trên prototype |
| Popup `Clear Segmentation value` | Chọn field | Tiêu đề và nút xác nhận `Clear value` màu **danger**; số `clear.impact` tô đỏ đậm; `clear.nothing` dạng alert xanh lá kèm nút xác nhận disable (BR-15); đang đếm số PI thì chỗ con số hiện **skeleton**, nút xác nhận disable (BR-15); đếm số PI lỗi thì hiện `preview.countError` kèm link `Retry`, nút xác nhận disable (EC-15) | Popup `Clear Segmentation value` (ảnh S2 nhóm 7); EC-15: Prototype Controls → `Server error` = `Preview count`; trạng thái đang đếm: chưa có trên prototype |
| Panel `Filter By` | Mở panel | Nhóm `Classification` và `Segmentation` **mở sẵn** lần đầu, các nhóm khác đóng; mọi nhóm đang có điều kiện áp dụng bung sẵn khi mở panel; tiêu đề nhóm có badge đếm điều kiện, nhóm đang đóng hiện dòng tóm tắt điều kiện; ô tìm nhanh lọc control theo tên | Panel `Filter By` (ảnh S2 nhóm 3) |
| Chip bộ lọc & nút `Filter` | Có ≥ 1 điều kiện đang áp | Giữ như màn đang chạy: dải chip phía trên bảng, mỗi chip gỡ được, link `Remove All` ở cuối; nút `Filter` hiện chấm cam, không hiện số (BR-07) | Toolbar Product Management |
| Column picker | Mở popover | Mọi nhóm đóng khi mở; checkbox tiêu đề nhóm ở trạng thái indeterminate khi nhóm bật một phần; bấm tiêu đề mở nhóm, bấm checkbox bật / tắt cả nhóm (BR-03) | Column picker (ảnh S2 nhóm 2) |
| Nút `Set Segmentation` / `Clear Segmentation` | Chưa chọn PI | Disable; `Clear Segmentation` dùng kiểu nút **danger-ghost** như `Clear Label` (BR-11) | Thanh thao tác Edit Mode (ảnh S2 nhóm 1) |
| Alert chỉ xem | Thiếu `Can edit product item` | Alert **info** cố định dưới toolbar, nút `Edit Mode` disable (BR-02) | Product Management — chế độ chỉ xem (ảnh S2 nhóm 1) |
| `Action history` trong chi tiết PI | Mở popup | Tag `history.set` màu xanh dương, `history.cleared` màu đỏ; value đã gỡ hiện `—` màu nhạt (BR-19) | Popup `Segmentation detail` (ảnh S2 nhóm 9) |
| Cột `Sync Mode` trên danh sách sync request | Render danh sách | Tag màu theo mode: `Sync All Fields` xám · `Sync Only Labels` xanh cyan · `Sync Only Segmentation` tím (BR-26) | Report Synchronization — danh sách (ảnh S2 nhóm 11) |
| Icon `ⓘ` cạnh từng Sync Mode | Di chuột vào icon | Tooltip: dòng `sync.modeTipTitle`, rồi mỗi field một dòng (`sync.modeAllTip` · `sync.modeLabelsTip` · `sync.modeDynamicTip`); cạnh tiêu đề `Sync Mode` không còn tooltip `ⓘ` chung (BR-22) | Popup `Create Sync Request` (ảnh S2 nhóm 11) |
| Ghi chú `sync.modeNote` | Mở popup `Create Sync Request` | Chữ nghiêng màu đỏ ngay dưới radio `Sync All Fields` **và** `Sync Only Segmentation`; **không** hiện dưới `Sync Only Labels` (BR-24, 02-F01 S5.1); di chuột hiện tooltip `sync.modeNoteTip` | Popup `Create Sync Request` (ảnh S2 nhóm 11) |

![Ba loại toast của job nền — treo (vàng cam), xong có PI bị bỏ qua (xanh lá), `Failed` nêu cả số thành công và thất bại (đỏ nhạt) — BR-16, EC-01, EC-05](_assets/13-toasts.png)

---

## S6. User Stories & Acceptance Criteria

### 6.0 Background (pre-conditions chung)

- User đã đăng nhập EcomHeat, UI tiếng Anh.
- Dynamic field đang mở gồm 4 field go-live: `Pack Size` · `Base Size` · `Bundle` (Number) · `Pack Type` (Text) (BR-04).
- US-01 → US-05 và US-07 ở màn **Product Management**; US-06 ở **Report Synchronization**; US-08 là thao tác của Dev / Data ở tầng dữ liệu; US-09 là luồng ghi PIW / PIM đang chạy (`Sync All Fields`, job tính WS/MS, Sync industry).
- Trừ khi AC nêu khác: account có `Can view product item management` (BR-01); US-03, US-04, US-05, US-07 có thêm `Can edit product item` và đang ở Edit Mode (BR-02).
- **Phạm vi** = tập PI đã chọn cho lượt hàng loạt — tick từng PI hoặc toàn bộ PI khớp bộ lọc (BR-11).

---

### US-01 — Xem segmentation trên bảng và chi tiết PI

**As a** ECI Data member có quyền xem Product Management
**I want to** bật cột segmentation, xem value của từng PI và mở chi tiết segmentation của một PI
**So that** QC thuộc tính của PI ngay trên bảng thay vì đọc tên label, và truy được ai đổi value lúc nào.

| Field | Value |
|---|---|
| Entry Point | Product Management — Column picker · menu `⋮` của một PI |
| Trigger | Mở màn hình · bật cột · chọn `View segmentation detail` |
| Pre-condition | Có `Can view product item management` (BR-01) |
| BR chính | BR-01, BR-02, BR-03, BR-05, BR-20 |

#### Acceptance Criteria

**US-01-AC-01** · Cột segmentation mặc định ẩn *(BR-03)*

```gherkin
Given user chưa từng đổi danh sách cột của màn Product Management
When user mở màn Product Management
Then bảng không hiện cột dynamic field nào
And Column picker có 2 nhóm thu gọn được `System columns` và `Segmentation`
```

**US-01-AC-02** · Áp hoặc bỏ thay đổi trong Column picker *(BR-03)*

```gherkin
Scenario Outline: Bật cột rồi áp hoặc bỏ
  Given user đang mở Column picker
  And user tick <chọn> trong nhóm `Segmentation`
  When user <thao tác>
  Then <kết quả>

  Examples:
    | chọn                                   | thao tác        | kết quả                                   |
    | cột Pack Size                          | bấm `Apply`     | bảng hiện cột Pack Size                   |
    | cột Pack Size                          | bấm `Apply` rồi nạp lại trang | bảng vẫn hiện cột Pack Size |
    | cột Pack Size                          | bấm `Cancel`    | bảng không hiện cột Pack Size             |
    | cột Pack Type                          | đóng popover    | bảng không hiện cột Pack Type             |
    | checkbox tiêu đề nhóm `Segmentation`   | bấm `Apply`     | bảng hiện cột của mọi dynamic field       |
```

**US-01-AC-03** · Thứ tự cột không theo thứ tự tick *(BR-03)*

```gherkin
Given field Pack Size được tạo trước field Pack Type
And user đang mở Column picker
When user tick cột Pack Type trước, rồi tick cột Pack Size, và bấm `Apply`
Then cột Pack Size đứng trước cột Pack Type theo thứ tự tạo field, cả hai nằm giữa cột `Label` và cột `AI Standard Category`
But thứ tự cột không phụ thuộc thứ tự user đã tick
```

**US-01-AC-04** · Ô value hiện đúng như lưu *(BR-05)*

```gherkin
Scenario Outline: Hiển thị value đã lưu
  Given PI [P] <trạng thái> ở field <field>
  And cột <field> đang bật
  When user xem bảng
  Then ô <field> của PI [P] hiện <hiển thị>
  And chi tiết segmentation của PI [P] hiện cùng cách đó ở khối `Current values`

  Examples:
    | field     | trạng thái              | hiển thị              |
    | Pack Size | chưa gắn value          | `field.notSet`        |
    | Pack Size | có value 0              | 0                     |
    | Base Size | có value 1000.3         | 1000.3                |
    | Bundle    | có value 1500.5         | 1500.5                |
    | Pack Type | có value Hộp giấy       | Hộp giấy              |
```

**US-01-AC-05** · Chi tiết segmentation của một PI *(BR-20)*

```gherkin
Given PI [P] có value ở một số field và có lịch sử thao tác
When user chọn `View segmentation detail` từ menu `⋮` của PI [P]
Then popup hiện 2 khối `Current values` và `Action history`
And `Current values` liệt kê mọi field đang mở, field chưa gắn hiện `field.notSet`
And `Action history` xếp thao tác mới nhất trên cùng
And popup không có khối snapshot tuần / tháng
But popup không có control nào sửa được value
```

**US-01-AC-06** · Chi tiết PI chưa có lịch sử *(BR-20)*

```gherkin
Given PI [P] chưa có thao tác nào trên dynamic field
When user mở chi tiết segmentation của PI [P]
Then khối `Action history` hiện `detail.noHistory`
And khối `Current values` vẫn liệt kê mọi field đang mở
```

**US-01-AC-07** · Chế độ chỉ xem *(BR-01, BR-02)*

```gherkin
Given account có `Can view product item management` nhưng không có `Can edit product item`
When user mở màn Product Management
Then màn hình hiện alert `perm.viewOnly`
And nút `Edit Mode` ở dạng disable
And user vẫn bật được cột segmentation, lọc PI theo segmentation và mở chi tiết segmentation của PI
But bấm vào ô value không chuyển sang trạng thái sửa
And màn hình không có nút `Set Segmentation` và `Clear Segmentation`
```

**US-01-AC-08** · Không nạp được dữ liệu *(EC-08)*

```gherkin
Scenario Outline: Lỗi nạp danh sách PI hoặc danh sách field
  Given hệ thống không nạp được <dữ liệu>
  And account có quyền mở <nơi>
  When user mở <nơi>
  Then <hiển thị>

  Examples:
    | dữ liệu                 | nơi                              | hiển thị                                                                                                |
    | danh sách PI            | bảng Product Management          | bảng hiện `list.error` kèm nút `Retry`, không hiện bảng rỗng                                            |
    | danh sách dynamic field | Column picker                    | nhóm `Segmentation` hiện `field.loadError`, nhóm `System columns` dùng bình thường                      |
    | danh sách dynamic field | panel `Filter By`                | nhóm `Segmentation` hiện `field.loadError`, các nhóm khác dùng bình thường                              |
    | danh sách dynamic field | popup `Set Segmentation`         | dropdown `Segmentation` hiện `field.loadError`, nút `Assign to all` disable                             |
    | danh sách dynamic field | popup `Clear Segmentation value` | dropdown `Segmentation` hiện `field.loadError`, nút `Clear value` disable                               |
    | danh sách dynamic field | popup `Create Sync Request`      | di chuột vào `ⓘ` cạnh `Sync Only Segmentation`: tooltip hiện `sync.modeTipTitle` rồi chữ `Segmentation` |
```

**US-01-AC-09** · Không mở được chi tiết segmentation của PI *(EC-16)*

```gherkin
Given hệ thống không nạp được chi tiết segmentation của PI [P] do lỗi hoặc timeout
When user chọn `View segmentation detail` từ menu `⋮` của PI [P]
Then popup hiện trạng thái Error theo pattern chung của `ux-standards.md`: `detail.loadErrorTitle`, `detail.loadErrorDesc` và nút `Retry`
But popup không hiện khối `Current values` và `Action history` rỗng
When user bấm `Retry` và lần nạp thành công
Then popup hiện 2 khối `Current values` và `Action history` theo BR-20
```

---

### US-02 — Lọc PI theo segmentation (dynamic field)

**As a** ECI Data member
**I want to** lọc PI theo value của dynamic field — theo khoảng, theo chuỗi chứa, hoặc chỉ PI chưa gắn value
**So that** tìm ra PI thiếu value hoặc value ngoài khoảng kỳ vọng trong một lượt lọc, thay vì check tay ~900 label của một nhóm.

| Field | Value |
|---|---|
| Entry Point | Product Management — nút `Filter` → panel `Filter By`, nhóm `Segmentation` |
| Trigger | Đặt điều kiện và áp bộ lọc |
| Pre-condition | Có `Can view product item management` (BR-01) |
| BR chính | BR-06, BR-07, BR-08 |

#### Acceptance Criteria

**US-02-AC-01** · Điều kiện lọc của một field *(Field table nhóm 3, BR-06, BR-07)*

```gherkin
Scenario Outline: Lọc theo một điều kiện của một dynamic field
  Given PI [P] <trạng thái> ở field <field>
  When user đặt <điều kiện> ở khối <field> của nhóm `Segmentation` và áp bộ lọc
  Then PI [P] <kết quả> trong danh sách

  Examples:
    | field     | trạng thái           | điều kiện                           | kết quả   |
    | Pack Size | có value 10          | `min` = 10                          | có        |
    | Pack Size | có value 9.99        | `min` = 10                          | không có  |
    | Pack Size | có value 10          | `max` = 10                          | có        |
    | Pack Size | có value 10.01       | `max` = 10                          | không có  |
    | Base Size | có value 20          | `min` = 5, `max` = 20               | có        |
    | Base Size | có value 20.5        | `min` = 5, `max` = 20               | không có  |
    | Bundle    | có value 0           | `min` = 0                           | có        |
    | Bundle    | có value 10          | `min` = 20, `max` = 5               | không có  |
    | Pack Type | có value Hộp giấy    | `Contains ...` = hộp                | có        |
    | Pack Type | có value Túi         | `Contains ...` = hộp                | không có  |
    | Pack Type | có value Hộp giấy    | `Contains ...` = HỘP                | có        |
    | Pack Type | có value Hộp giấy    | `Contains ...` = hop                | không có  |
    | Pack Type | có value Hộp giấy    | `Contains ...` = hộp có khoảng trắng ở đầu và cuối | có |
    | Pack Size | chưa gắn value       | `min` = 0                           | không có  |
    | Pack Type | chưa gắn value       | `Contains ...` = hộp                | không có  |
    | Pack Size | chưa gắn value       | tick `Only items without a value`   | có        |
    | Pack Size | có value 0           | tick `Only items without a value`   | không có  |
    | Pack Size | có value 0           | `min` = -5 (kẹp về 0)               | có        |
    | Pack Size | có value 1000000     | `max` = 2000000 (kẹp về 1000000)    | có        |
    | Base Size | có value 1.55        | `max` = 1.555                       | có        |
    | Base Size | có value 1.56        | `max` = 1.555                       | không có  |
```

**US-02-AC-02** · `Only items without a value` khóa ô điều kiện của chính field *(BR-06)*

```gherkin
Scenario Outline: Tick rồi bỏ tick `Only items without a value`
  Given user đã nhập <điều kiện> ở khối <field>
  When user tick `Only items without a value` ở khối <field>
  Then <ô> của khối <field> bị xóa rỗng và disable
  And ô điều kiện của các field khác giữ nguyên
  When user bỏ tick `Only items without a value` ở khối <field>
  Then <ô> mở lại ở trạng thái rỗng
  But giá trị đã nhập trước đó không tự khôi phục

  Examples:
    | field     | điều kiện                 | ô                  |
    | Pack Size | `min` = 10, `max` = 20    | `min` và `max`     |
    | Pack Type | `Contains ...` = hộp      | `Contains ...`     |
```

**US-02-AC-03** · Kết hợp điều kiện bằng AND *(BR-07)*

```gherkin
Given user đặt điều kiện ở field [A] và field [B] của nhóm `Segmentation`
And user đặt thêm một điều kiện khác của panel `Filter By` và nhập chuỗi ở ô `Search`
When user áp bộ lọc
Then danh sách chỉ giữ PI thỏa đồng thời điều kiện của [A], điều kiện của [B], điều kiện khác của panel và chuỗi `Search`
```

**US-02-AC-04** · Chip điều kiện và chấm báo trên nút `Filter` *(BR-07)*

```gherkin
Scenario Outline: Chip của từng loại điều kiện
  Given user áp <điều kiện> ở khối <field>
  Then phía trên bảng hiện chip <chip>
  And nút `Filter` hiện chấm cam
  When user gỡ chip đó
  Then điều kiện của <field> bị bỏ và danh sách nạp lại theo các điều kiện còn lại

  Examples:
    | field     | điều kiện                          | chip                    |
    | Pack Size | `min` = 10, `max` = 20             | `filter.chipRange`      |
    | Pack Size | `min` = 10                         | `filter.chipMin`        |
    | Base Size | `max` = 20                         | `filter.chipMax`        |
    | Pack Type | `Contains ...` = hộp               | `filter.chipContains`   |
    | Bundle    | tick `Only items without a value`  | `filter.chipUnset`      |

Scenario: Gỡ hết điều kiện bằng `Remove All`
  Given đang áp ≥ 1 điều kiện ở nhóm `Segmentation`
  When user bấm `Remove All`
  Then dải chip ẩn và nút `Filter` không còn chấm cam
  And danh sách nạp lại không còn điều kiện lọc nào
```

**US-02-AC-05** · Đổi bộ lọc thì hủy lựa chọn PI *(BR-08)*

```gherkin
Scenario Outline: Mọi thay đổi bộ lọc đều hủy lựa chọn
  Given account có `Can edit product item`, user đang ở Edit Mode và <lựa chọn>
  When user <thao tác>
  Then toàn bộ lựa chọn PI bị hủy
  And 2 nút `Set Segmentation` và `Clear Segmentation` về dạng disable

  Examples:
    | lựa chọn                           | thao tác                                  |
    | đã tick [N] PI                     | áp một điều kiện lọc mới                  |
    | đã chọn toàn bộ PI khớp bộ lọc     | gỡ một chip                               |
    | đã tick [N] PI                     | bấm `Remove All`                          |
    | đã chọn toàn bộ PI khớp bộ lọc     | bấm `Reset` trong panel `Filter By`       |
    | đã tick [N] PI                     | đổi chuỗi ở ô `Search`                    |
```

---

### US-03 — Gắn, sửa, gỡ value từng PI trên bảng

**As a** ECI Data member có quyền `Can edit product item`
**I want to** gắn, sửa hoặc gỡ value của một field trên một PI ngay trong ô bảng
**So that** sửa từng PI sai mà không cần mở popup, và value sai kiểu bị chặn ngay lúc lưu thay vì lọt xuống report.

| Field | Value |
|---|---|
| Entry Point | Product Management — ô dynamic field trên bảng, Edit Mode |
| Trigger | Bấm vào ô value |
| Pre-condition | Có `Can edit product item`, đang ở Edit Mode, cột field đang bật |
| BR chính | BR-02, BR-09, BR-10, BR-18, BR-19 |

#### Acceptance Criteria

**US-03-AC-01** · Kiểm value theo kiểu field khi lưu *(Field table nhóm 4, bảng Kiểu field & quy tắc nhận value, BR-10)*

```gherkin
Scenario Outline: Value được nhận và value bị chặn
  Given user đang sửa ô <field> của PI [P]
  When user nhập <nhập> và nhấn `Enter`
  Then <kết quả>

  Examples:
    | field     | nhập                                   | kết quả                                       |
    | Pack Size | 20                                     | lưu, ô hiện 20                                |
    | Pack Size | 0                                      | lưu, ô hiện 0                                 |
    | Pack Size | 1500.50                                | lưu, ô hiện 1500.5                            |
    | Pack Size | 007                                    | lưu, ô hiện 7                                 |
    | Pack Size | 12.5 có khoảng trắng ở đầu và cuối     | lưu, ô hiện 12.5                              |
    | Base Size | 1000000                                | lưu, ô hiện 1000000                           |
    | Base Size | 1000000.01                             | không lưu, hiện `err.range`                   |
    | Base Size | -5                                     | không lưu, hiện `err.negative`                |
    | Base Size | 1,5                                    | không lưu, hiện `err.comma`                   |
    | Base Size | 1,500.5                                | không lưu, hiện `err.comma`                   |
    | Bundle    | 1.505                                  | lưu, ô hiện 1.505                             |
    | Bundle    | 1.500                                  | lưu, ô hiện 1.5                               |
    | Base Size | 0.12345                                | lưu, ô hiện 0.12345                           |
    | Bundle    | .5                                     | không lưu, hiện `err.notNumber`               |
    | Bundle    | 5.                                     | không lưu, hiện `err.notNumber`               |
    | Bundle    | 5g                                     | không lưu, hiện `err.notNumber`               |
    | Base Size | -1,5                                   | không lưu, hiện `err.comma`                   |
    | Bundle    | -5g                                    | không lưu, hiện `err.negative`                |
    | Base Size | 2000000.555                            | không lưu, hiện `err.range`                   |
    | Pack Type | Hộp giấy                               | lưu, ô hiện Hộp giấy                          |
    | Pack Type | Lon_330-ml, loại A.                    | lưu, ô hiện Lon_330-ml, loại A.               |
    | Pack Type | 5                                      | không lưu, hiện `err.notText`                 |
    | Pack Type | 1 000                                  | không lưu, hiện `err.notText`                 |
    | Pack Type | Hộp/Túi                                | không lưu, hiện `err.invalidChars` nêu `/`    |
    | Pack Type | Hộp (lớn) #                            | không lưu, hiện `err.invalidChars` nêu `( ) #`|
    | Pack Type | Hộp, xuống dòng, giấy                  | không lưu, hiện `err.invalidChars` nêu `↵`    |
    | Pack Type | +5                                     | không lưu, hiện `err.notText`                 |
    | Pack Type | chuỗi chữ dài 255 ký tự                | lưu, ô hiện đủ chuỗi                          |
    | Pack Type | chuỗi chữ dài 256 ký tự                | không lưu, hiện `err.tooLong`                 |
    | Pack Type | chuỗi chữ dài 255 ký tự kèm khoảng trắng ở đầu và cuối | lưu, ô hiện chuỗi đã trim |
  # "không lưu" = ô giữ trạng thái sửa, viền đỏ, value của PI không đổi
```

**US-03-AC-02** · Lưu và hủy *(BR-09)*

```gherkin
Scenario Outline: Thao tác kết thúc trạng thái sửa
  Given ô dynamic field của PI [P] đang có value [V1]
  When user bấm vào ô, nhập value hợp lệ [V2] và <thao tác>
  Then <kết quả>

  Examples:
    | thao tác          | kết quả                                                          |
    | nhấn `Enter`      | ô rời trạng thái sửa, hiện [V2], toast `toast.updated`           |
    | bấm ra ngoài ô    | ô rời trạng thái sửa, hiện [V2], toast `toast.updated`           |
    | nhấn `Esc`        | ô rời trạng thái sửa, vẫn hiện [V1], không có toast              |
```

**US-03-AC-03** · Để trống rồi lưu là gỡ value *(Field table nhóm 4, BR-19)*

```gherkin
Scenario Outline: Gỡ value bằng ô trống
  Given ô <field> của PI [P] đang có value
  When user xóa trống ô và nhấn `Enter`
  Then ô hiện `field.notSet`
  And `Action history` của PI [P] có thêm 1 dòng `Cleared` cho <field> với value `—`
  And PI [P] xuất hiện khi lọc `Only items without a value` ở <field>

  Examples:
    | field     |
    | Pack Size |
    | Pack Type |
```

**US-03-AC-04** · Ô đang lỗi được kiểm lại ngay khi sửa *(BR-10)*

```gherkin
Scenario Outline: Sửa value cho hết vi phạm
  Given user đã nhập <sai> vào ô <field>, nhấn `Enter` và ô đang hiện lỗi
  When user sửa thành <đúng>
  Then thông báo lỗi của ô biến mất ngay
  But user chưa cần nhấn `Enter` lại

  Examples:
    | field     | sai       | đúng      |
    | Pack Size | 1,5       | 1.5       |
    | Pack Type | Hộp/Túi   | Hộp Túi   |

Scenario Outline: Sửa nhưng value vẫn còn vi phạm luật khác
  Given user đã nhập <sai> vào ô <field>, nhấn `Enter` và ô đang hiện <lỗi đầu>
  When user sửa thành <vẫn sai>
  Then ô đổi ngay sang <lỗi sau>, không chờ nhấn `Enter`
  And ô vẫn ở trạng thái sửa, value của PI không đổi

  Examples:
    | field     | sai  | lỗi đầu       | vẫn sai | lỗi sau                    |
    | Base Size | -1,5 | `err.comma`   | -15     | `err.negative`             |
    | Pack Type | +5   | `err.notText` | +5 hộp  | `err.invalidChars` nêu `+` |
```

**US-03-AC-05** · Value không đổi thì không ghi *(BR-10, BR-19)*

```gherkin
Scenario Outline: Lưu value giống hệt value cũ
  Given ô <field> của PI [P] đang <hiện tại>
  When user nhập <mới> và nhấn `Enter`
  Then ô rời trạng thái sửa
  But không có toast
  And `Action history` của PI [P] không có dòng mới

  Examples:
    | field     | hiện tại              | mới          |
    | Pack Size | có value 1.5          | 1.5          |
    | Pack Size | có value 1.5          | 1.50         |
    | Bundle    | có value 7            | 007          |
    | Pack Type | có value Hộp giấy     | Hộp giấy     |
    | Pack Type | chưa gắn value        | (để trống)   |
```

**US-03-AC-06** · Mỗi lần value đổi ghi 1 dòng lịch sử *(BR-19)*

```gherkin
Scenario Outline: Ghi lịch sử thao tác
  Given ô <field> của PI [P] đang <trước>
  When user lưu <sau>
  Then `Action history` của PI [P] có thêm đúng 1 dòng, nằm trên cùng
  And dòng đó gồm thời điểm, account của user, nhãn <nhãn>, field <field> và value <ghi>

  Examples:
    | field     | trước                 | sau           | nhãn          | ghi     |
    | Pack Size | chưa gắn value        | 20            | `Set`         | 20      |
    | Pack Size | có value 20           | 24            | `Set`         | 24      |
    | Pack Type | có value Hộp giấy     | (để trống)    | `Cleared`     | `—`     |
    | Pack Type | có value Hộp giấy     | hộp giấy      | `Set`         | hộp giấy |
```

**US-03-AC-07** · Hai người cùng sửa một ô *(EC-04, BR-18)*

```gherkin
Given user [A] và user [B] cùng đang mở ô một dynamic field của PI [P]
When [A] lưu value [V1], sau đó [B] lưu value [V2]
Then PI [P] giữ value [V2] ở field đó, không ai nhận cảnh báo
And `Action history` của PI [P] có 2 dòng `Set` riêng cho [V1] và [V2]
But bảng của [A] vẫn hiện [V1] tới lần nạp lại kế tiếp
```

**US-03-AC-08** · Quyền sửa bị gỡ giữa phiên *(BR-02)*

```gherkin
Scenario: Màn hình chưa đổi ngay khi quyền bị gỡ
  Given user đang ở Edit Mode và đã tick [N] PI
  When quyền `Can edit product item` của account bị gỡ
  Then màn hình vẫn ở Edit Mode và giữ lựa chọn PI cho tới lần ghi kế tiếp hoặc khi nạp lại trang

Scenario Outline: Màn hình nhận biết quyền bị gỡ
  Given user đang ở Edit Mode, đã tick [N] PI và quyền `Can edit product item` của account vừa bị gỡ
  When user <thao tác>
  Then <kết quả ghi>
  And màn hình thoát Edit Mode, xóa toàn bộ lựa chọn PI và hiện alert `perm.viewOnly`

  Examples:
    | thao tác                                  | kết quả ghi                                              |
    | lưu value một PI trên bảng                | server từ chối, value của PI giữ nguyên                  |
    | xác nhận popup gắn hoặc gỡ hàng loạt      | server từ chối, không lượt nào được tạo                  |
    | nạp lại trang                             | không có request ghi                                     |
```

**US-03-AC-09** · Server từ chối request ghi khi thiếu quyền *(BR-02)*

```gherkin
Scenario Outline: Kiểm quyền phía server
  Given account không có `Can edit product item`
  When một request <ghi> của account đó tới server
  Then server từ chối request, value của mọi PI giữ nguyên
  And không sinh dòng lịch sử thao tác nào

  Examples:
    | ghi                                  |
    | lưu value một PI                     |
    | gắn value hàng loạt                  |
    | gỡ value hàng loạt                   |
```

**US-03-AC-10** · Lưu value một PI bị lỗi *(EC-14)*

```gherkin
Scenario Outline: Lỗi hệ thống khi lưu
  Given ô dynamic field của PI [P] đang có value [V1]
  When user nhập value hợp lệ [V2], <thao tác lưu> và request lưu lỗi hệ thống hoặc timeout
  Then value của [P] vẫn là [V1], không sinh dòng lịch sử
  And ô giữ trạng thái sửa với [V2] và toast đỏ nhạt `toast.updateFailed`
  When user nhấn `Esc`
  Then ô rời trạng thái sửa và hiện [V1]

  Examples:
    | thao tác lưu       |
    | nhấn `Enter`       |
    | bấm ra ngoài ô     |
```

**US-03-AC-11** · Lưu value trên PI vừa bị xóa hoặc archive *(EC-05)*

```gherkin
Scenario Outline: PI đổi trạng thái trong lúc ô đang sửa
  Given user đang sửa ô dynamic field của PI [P], value hiện tại [V1]
  And trong lúc đó PI [P] <thay đổi>
  When user nhập value hợp lệ [V2] và nhấn `Enter`
  Then value không được lưu, không sinh dòng lịch sử
  And ô giữ trạng thái sửa với [V2] và toast đỏ nhạt `toast.updateFailed`

  Examples:
    | thay đổi       |
    | bị xóa         |
    | bị archive     |
```

---

### US-04 — Gắn value hàng loạt

**As a** ECI Data member có quyền `Can edit product item`
**I want to** gắn cùng một value cho một field trên nhiều PI một lượt — PI đã tick hoặc toàn bộ PI khớp bộ lọc, tới 50.000 PI
**So that** gắn value cho cả nhóm PI cùng thuộc tính trong một thao tác, và biết trước bao nhiêu PI sẽ bị ghi đè value cũ.

| Field | Value |
|---|---|
| Entry Point | Product Management, Edit Mode — nút `Set Segmentation` |
| Trigger | Chọn phạm vi, bấm `Set Segmentation`, bấm `Assign to all` |
| Pre-condition | Có `Can edit product item`, đang ở Edit Mode |
| BR chính | BR-11, BR-12, BR-13, BR-14, BR-16, BR-19 |

#### Acceptance Criteria

**US-04-AC-01** · Kiểm field và value của popup `Set Segmentation` *(Field table nhóm 6)*

```gherkin
Scenario Outline: Field bắt buộc, value sai kiểu và đổi field
  Given user đã chọn phạm vi và mở popup `Set Segmentation`
  When user <thao tác>
  Then <kết quả>

  Examples:
    | thao tác                                                                      | kết quả                                                                                      |
    | chưa làm gì                                                                   | `Apply to` hiện số PI trong phạm vi; `New value` disable, placeholder `set.selectFieldFirst` |
    | bấm `Assign to all` khi chưa chọn `Segmentation`                              | hiện `set.fieldRequired`, không tạo lượt                                                     |
    | chọn `Segmentation` = Pack Size, để trống `New value`, bấm `Assign to all`    | hiện `set.valueRequired`, không tạo lượt                                                     |
    | chọn `Segmentation` = Pack Size, gõ 1,5                                       | hiện `err.comma` ngay khi gõ, trước khi bấm `Assign to all`                                  |
    | chọn `Segmentation` = Pack Type, gõ 5                                         | hiện `err.notText` ngay khi gõ                                                               |
    | chọn `Segmentation` = Pack Size                                               | dòng gợi ý dưới `New value` là `value.hintNumber`                                            |
    | chọn `Segmentation` = Pack Size, gõ 20, rồi đổi `Segmentation` sang Pack Type | `New value` bị xóa trống, dòng gợi ý đổi sang `value.hintText`                               |
    | gõ "Pack" vào ô search của `Segmentation`                                     | dropdown chỉ còn field có tên chứa "Pack", mỗi lựa chọn hiện `<tên field> · <kiểu>`          |
```

**US-04-AC-02** · Nút hàng loạt khi chưa chọn PI *(BR-11)*

```gherkin
Given user đang ở Edit Mode và chưa chọn PI nào
Then 2 nút `Set Segmentation` và `Clear Segmentation` ở dạng disable
When user tick [N] PI trên bảng
Then thanh thao tác hiện `bulk.selectedCount` và 2 nút hàng loạt bật
```

**US-04-AC-03** · Chọn toàn bộ PI khớp bộ lọc trong trần 50.000 *(BR-11)*

```gherkin
Scenario Outline: Link chọn toàn bộ theo tổng PI khớp bộ lọc
  Given bộ lọc hiện tại khớp <tổng> PI
  And user đã tick ít nhất 1 PI
  Then thanh thao tác hiện <hiển thị>

  Examples:
    | tổng     | hiển thị                                                                      |
    | 50,000   | link `bulk.selectAll` với [N] = 50,000; bấm link thì hiện `bulk.allSelected`  |
    | 50,001   | không có link chọn toàn bộ, thay bằng `bulk.limitShort` kèm tooltip `bulk.limit` |
```

**US-04-AC-04** · Xem trước số PI bị ghi đè *(BR-14)*

```gherkin
Scenario Outline: Đếm PI đang có value ở field được chọn
  Given phạm vi là <phạm vi> gồm [TOTAL] PI
  And <số có value> PI trong phạm vi đang có value ở field <field>
  When user chọn <field> ở `Segmentation`
  Then popup hiện <hiển thị>

  Examples:
    | phạm vi                         | field     | số có value   | hiển thị                                                 |
    | các PI đã tick                  | Pack Size | [N] > 0       | cảnh báo `set.overwrite` với [N] và [TOTAL]              |
    | toàn bộ PI khớp bộ lọc          | Pack Size | [N] > 0       | cảnh báo `set.overwrite`, [N] đếm trên toàn bộ phạm vi   |
    | các PI đã tick                  | Base Size | 0             | dòng chữ thường `set.overwriteNone`, không có cảnh báo   |

Scenario: Đang đếm thì chưa cho xác nhận
  Given user đang mở popup `Set Segmentation`
  When user chọn field ở `Segmentation` và nhập value hợp lệ ở `New value` trong lúc hệ thống chưa đếm xong số PI đang có value
  Then chỗ con số hiện trạng thái đang đếm
  And nút `Assign to all` disable
  When hệ thống đếm xong
  Then popup hiện `set.overwrite` hoặc `set.overwriteNone` theo BR-14
  And nút `Assign to all` dùng được
```

**US-04-AC-05** · Lượt dưới 1.000 PI ghi ngay và ghi đè *(BR-12, BR-13, BR-16)*

```gherkin
Given phạm vi gồm dưới 1,000 PI, trong đó có PI đang có value khác ở field [F]
When user chọn field [F], nhập value hợp lệ [V] và bấm `Assign to all`
Then mọi PI trong phạm vi có value [V] ở field [F], kể cả PI trước đó đã có value khác
And popup đóng, toast xanh lá `bulk.updated` nêu số PI đã cập nhật
And lựa chọn PI trên màn hình bị xóa
```

**US-04-AC-06** · Lịch sử chỉ ghi cho PI có value đổi *(BR-19)*

```gherkin
Given phạm vi gồm PI [P1] chưa gắn value ở field [F], PI [P2] có value khác [V] và PI [P3] đã có đúng value [V]
When user gắn value [V] cho field [F] trên phạm vi
Then `Action history` của [P1] và của [P2] mỗi PI có thêm 1 dòng `Set` với value [V]
But `Action history` của [P3] không có dòng mới
```

**US-04-AC-07** · Số PI khớp bộ lọc đổi trong lúc popup mở *(EC-06, BR-12)*

```gherkin
Given user đã mở popup `Set Segmentation` với phạm vi là toàn bộ PI khớp bộ lọc và đã chọn field
And trong lúc popup đang mở, người khác thêm, xóa hoặc đổi industry của PI khớp bộ lọc đó
When user bấm `Assign to all`
Then hệ thống không chặn và không yêu cầu mở lại popup
And lượt chạy trên tập PI khớp bộ lọc tại lúc bấm `Assign to all`
And số PI báo khi xong có thể khác con số `Apply to` và `set.overwrite` đã hiện
```

**US-04-AC-08** · Lượt dưới 1.000 PI lỗi giữa đường *(EC-03)*

```gherkin
Given phạm vi gồm dưới 1,000 PI
When user bấm `Assign to all` và lượt ghi gặp lỗi giữa đường
Then không PI nào trong phạm vi đổi value
And không sinh dòng lịch sử thao tác nào
And toast đỏ nhạt `bulk.updateFailed`
And lựa chọn PI đã bị xóa, user phải chọn lại phạm vi để chạy lượt mới
```

**US-04-AC-09** · Đếm số PI bị ghi đè bị lỗi *(EC-15)*

```gherkin
Given user đang mở popup `Set Segmentation`
When user chọn field ở `Segmentation` và lần đếm số PI bị ghi đè lỗi hoặc timeout
Then popup hiện `preview.countError` kèm link `Retry` thay cho `set.overwrite`
And nút `Assign to all` disable, kể cả khi `New value` đã hợp lệ
When user bấm `Retry` và lần đếm thành công
Then popup hiện `set.overwrite` hoặc `set.overwriteNone` theo BR-14 và nút `Assign to all` dùng lại được
```

**US-04-AC-10** · Lượt ghi ngay có PI bị xóa hoặc archive *(EC-05, BR-16)*

```gherkin
Scenario Outline: Bỏ qua PI đã bị xóa hoặc archive ở lượt gắn dưới 1.000 PI
  Given user tick từng PI trên bảng, phạm vi gồm [TOTAL] PI, [TOTAL] dưới 1,000
  And sau khi tick, trước khi user xác nhận, [SKIP] PI đã tick <thay đổi>
  When user chọn field, nhập value hợp lệ và bấm `Assign to all`
  Then lượt không lỗi, các PI còn lại được ghi
  And toast xanh lá `bulk.updatedSkipped` với [N] = [TOTAL] − [SKIP] và [SKIP]
  And không sinh dòng lịch sử cho [SKIP] PI bị bỏ qua

  Examples:
    | thay đổi       |
    | bị xóa         |
    | bị archive     |
```

---

### US-05 — Gỡ value hàng loạt

**As a** ECI Data member có quyền `Can edit product item`
**I want to** gỡ value của một hoặc nhiều field trên nhiều PI một lượt
**So that** dọn value sai của cả nhóm PI trong một thao tác, biết trước chính xác bao nhiêu PI sẽ mất value.

| Field | Value |
|---|---|
| Entry Point | Product Management, Edit Mode — nút `Clear Segmentation` |
| Trigger | Chọn phạm vi, bấm `Clear Segmentation`, bấm `Clear value` |
| Pre-condition | Có `Can edit product item`, đang ở Edit Mode, đã chọn phạm vi |
| BR chính | BR-11, BR-12, BR-15, BR-16, BR-19 |

#### Acceptance Criteria

**US-05-AC-01** · Kiểm field của popup `Clear Segmentation value` *(Field table nhóm 7)*

```gherkin
Scenario Outline: Chọn field cần gỡ
  Given user đã chọn phạm vi và mở popup `Clear Segmentation value`
  When user <thao tác>
  Then <kết quả>

  Examples:
    | thao tác                                      | kết quả                                                                          |
    | chưa làm gì                                   | `Apply to` hiện số PI trong phạm vi                                              |
    | bấm `Clear value` khi chưa chọn field         | hiện `clear.fieldRequired`, không tạo lượt                                       |
    | mở danh sách `Segmentation`                | liệt kê mọi field đang mở theo thứ tự tạo field, không có lựa chọn chọn tất cả field |
    | chọn Pack Size, rồi chọn thêm Pack Type       | cả hai field cùng nằm trong lựa chọn                                             |
```

**US-05-AC-02** · Đếm số PI thật sự mất value *(BR-15)*

```gherkin
Scenario Outline: Đếm trên nhiều field
  Given trong phạm vi có [A] PI chỉ có value ở Pack Size, [B] PI chỉ có value ở Pack Type và [C] PI có value ở cả hai
  When user chọn <fields> ở `Segmentation`
  Then popup hiện `clear.impact` với [N] = <N>
  And [N] đếm trên toàn bộ phạm vi, kể cả khi phạm vi là toàn bộ PI khớp bộ lọc

  Examples:
    | fields                  | N                 |
    | Pack Size               | [A] + [C]         |
    | Pack Size, Pack Type    | [A] + [B] + [C]   |

Scenario: Đang đếm thì chưa cho xác nhận
  Given user đang mở popup `Clear Segmentation value`
  When user chọn field ở `Segmentation` trong lúc hệ thống chưa đếm xong số PI mất value
  Then chỗ con số hiện trạng thái đang đếm
  And nút `Clear value` disable
  When hệ thống đếm xong
  Then popup hiện `clear.impact` hoặc `clear.nothing` theo BR-15
  And nút `Clear value` chỉ dùng được khi con số lớn hơn 0
```

**US-05-AC-03** · Không PI nào mất value *(BR-15)*

```gherkin
Given không PI nào trong phạm vi có value ở các field user sắp chọn
When user chọn xong field ở `Segmentation`
Then popup hiện `clear.nothing`
And nút `Clear value` disable
```

**US-05-AC-04** · Gỡ xong field về trống, mỗi field một dòng lịch sử *(BR-15, BR-19)*

```gherkin
Given phạm vi gồm dưới 1,000 PI, PI [P] trong phạm vi có value ở Pack Size và value 0 ở Bundle
When user chọn Pack Size và Bundle ở `Segmentation` và bấm `Clear value`
Then PI [P] chưa gắn value ở cả Pack Size và Bundle, ô hiện `field.notSet`
And `Action history` của [P] có thêm 2 dòng `Cleared` với value `—` — một cho Pack Size, một cho Bundle
And toast xanh lá `bulk.updated`, lựa chọn PI bị xóa
```

**US-05-AC-05** · Lượt gỡ dưới 1.000 PI lỗi giữa đường *(EC-03)*

```gherkin
Given phạm vi gồm dưới 1,000 PI, có PI đang có value ở field [F]
When user chọn field [F] ở `Segmentation`, bấm `Clear value` và lượt gỡ gặp lỗi giữa đường
Then không PI nào trong phạm vi bị gỡ value
And không sinh dòng lịch sử thao tác nào
And toast đỏ nhạt `bulk.updateFailed`
And lựa chọn PI đã bị xóa, user phải chọn lại phạm vi để chạy lượt mới
```

**US-05-AC-06** · Số PI khớp bộ lọc đổi trong lúc popup mở *(EC-06, BR-12)*

```gherkin
Given user đã mở popup `Clear Segmentation value` với phạm vi là toàn bộ PI khớp bộ lọc và đã chọn field
And trong lúc popup đang mở, người khác thêm, xóa hoặc đổi industry của PI khớp bộ lọc đó, hoặc gắn / gỡ value của các field đã chọn
When user bấm `Clear value`
Then hệ thống không chặn và không yêu cầu mở lại popup
And lượt chạy trên tập PI khớp bộ lọc tại lúc bấm `Clear value`
And số PI báo khi xong có thể khác con số `Apply to` và `clear.impact` đã hiện
```

**US-05-AC-07** · Đếm số PI mất value bị lỗi *(EC-15)*

```gherkin
Given user đang mở popup `Clear Segmentation value`
When user chọn field ở `Segmentation` và lần đếm số PI mất value lỗi hoặc timeout
Then popup hiện `preview.countError` kèm link `Retry` thay cho `clear.impact`
And nút `Clear value` disable
When user bấm `Retry` và lần đếm thành công
Then popup hiện `clear.impact` hoặc `clear.nothing` theo BR-15
```

**US-05-AC-08** · Lượt gỡ ghi ngay có PI bị xóa hoặc archive *(EC-05, BR-16)*

```gherkin
Scenario Outline: Bỏ qua PI đã bị xóa hoặc archive ở lượt gỡ dưới 1.000 PI
  Given user tick từng PI trên bảng, phạm vi gồm [TOTAL] PI, [TOTAL] dưới 1,000, có PI đang có value ở field [F]
  And sau khi tick, trước khi user xác nhận, [SKIP] PI đã tick <thay đổi>
  When user chọn field [F] ở `Segmentation` và bấm `Clear value`
  Then lượt không lỗi, các PI còn lại được gỡ value
  And toast xanh lá `bulk.updatedSkipped` với [N] = [TOTAL] − [SKIP] và [SKIP]
  And không sinh dòng lịch sử cho [SKIP] PI bị bỏ qua

  Examples:
    | thay đổi       |
    | bị xóa         |
    | bị archive     |
```

---

### US-06 — Sync Mode `Sync Only Segmentation`

**As a** ECI Data member có quyền tạo sync request trên Report Synchronization
**I want to** đồng bộ riêng value segmentation của PI xuống record PIW / PIM
**So that** record doanh số tuần / tháng có value thuộc tính mới trong khi mapping và labels của record giữ nguyên, và period đã chốt của Restricted Industries không bị đổi.

| Field | Value |
|---|---|
| Entry Point | Report Synchronization — popup `Create Sync Request` · danh sách sync request |
| Trigger | Tạo request với `Sync Only Segmentation` · lượt sync chạy · lọc danh sách request |
| Pre-condition | Quyền tạo sync request như hiện tại (BR-25) |
| BR chính | BR-22, BR-23, BR-24, BR-25, BR-26 |

#### Acceptance Criteria

**US-06-AC-01** · Radio `Sync Mode` có 3 lựa chọn *(Field table nhóm 11, BR-22, BR-24)*

```gherkin
Given user đang ở Report Synchronization
When user mở popup `Create Sync Request`
Then `Sync Mode` có đúng 3 lựa chọn `Sync All Fields`, `Sync Only Labels` và `Sync Only Segmentation`
And `Sync All Fields` được chọn sẵn
And chỉ chọn được 1 mode tại một thời điểm
And ghi chú `sync.modeNote` hiện dưới `Sync All Fields` và dưới `Sync Only Segmentation`
But không hiện dưới `Sync Only Labels`
And di chuột vào `sync.modeNote` hiện tooltip `sync.modeNoteTip`
And cạnh nhãn mỗi mode có icon `ⓘ`
And cạnh tiêu đề `Sync Mode` không có tooltip `ⓘ` chung
```

**US-06-AC-02** · Chỉ cập nhật value segmentation *(BR-23)*

```gherkin
Given PI [P] có record PIW / PIM ở một period trong `Sync Period`, industry của record không lock ở period đó
And value segmentation, mapping và labels của PI [P] đều đã khác record
When lượt sync `Sync Only Segmentation` chạy cho PI [P]
Then value mọi segmentation trên record bằng value của PI [P] tại thời điểm lượt sync chạy
But `industry_id`, `model_id`, `brand_id`, `product_line_id` và `labels` của record giữ nguyên
```

**US-06-AC-03** · Ghi value tại thời điểm lượt sync chạy *(BR-23)*

```gherkin
Scenario Outline: Value đổi sau khi tạo request
  Given request `Sync Only Segmentation` cho PI [P] đã tạo nhưng chưa chạy
  And sau khi tạo request, field [F] của PI [P] chuyển sang <lúc chạy>
  When lượt sync chạy
  Then record của PI [P] có field [F] = <record>

  Examples:
    | lúc chạy                  | record    |
    | value [V2]                | [V2]      |
    | trống (đã gỡ value)       | trống     |
```

**US-06-AC-04** · PI chưa có record thì SKIP *(BR-23, EC-11)*

```gherkin
Given PI [P] không có record PIW / PIM ở một period trong `Sync Period`
When lượt sync `Sync Only Segmentation` chạy
Then PI [P] bị SKIP ở period đó, không có record mới nào được tạo
And request kết thúc với `Status` = `Synced`
```

**US-06-AC-05** · Cổng lock Restricted Industries *(BR-24)*

```gherkin
Scenario Outline: Lock theo period
  Given lúc tạo request, industry [I] <lock>
  And PI [P] thuộc [I] có record ở <period>
  When lượt sync `Sync Only Segmentation` chạy
  Then record của PI [P] ở <period> <kết quả>

  Examples:
    | lock          | period             | kết quả                                       |
    | đang lock     | period đã chốt     | bị SKIP, giữ nguyên value cũ                  |
    | đang lock     | period đang mở     | được cập nhật value segmentation              |
    | không lock    | period đã chốt     | được cập nhật value segmentation              |
```

**US-06-AC-06** · Toàn bộ record bị cổng lock SKIP *(EC-12)*

```gherkin
Given mọi record trong phạm vi request thuộc industry đang lock ở period đã chốt
When lượt sync `Sync Only Segmentation` chạy
Then request kết thúc bình thường, không `Failed`
And không value nào được ghi xuống record
And log ghi lý do skip là lock, theo 02-F01 EC-01
```

**US-06-AC-07** · Cách chọn PI không đổi *(BR-25)*

```gherkin
Given user đang mở popup `Create Sync Request`
When user chọn `Sync Only Segmentation`
Then `Select Data Set` chỉ có `By Specific Product Id`
And user nhập danh sách Product ID như với 2 mode đang chạy
And mỗi request nhận tối đa 5,000 Product ID, như với 2 mode đang chạy
```

**US-06-AC-08** · Lọc danh sách request theo `Sync Mode` *(Field table nhóm 11 — panel `Filter By`, BR-26)*

```gherkin
Scenario Outline: Lọc theo từng mode
  Given danh sách sync request có request của cả 3 mode, gồm request tạo trước khi có mode `Sync Only Segmentation`
  When user chọn <mode> ở `Sync Mode` của panel `Filter By` và áp bộ lọc
  Then danh sách chỉ giữ request tạo bằng <mode>, kết hợp AND với điều kiện khác của panel và ô `Search`

  Examples:
    | mode                        |
    | `Sync All Fields`           |
    | `Sync Only Labels`          |
    | `Sync Only Segmentation`    |
```

**US-06-AC-09** · Cột `Sync Mode` trên danh sách *(BR-26)*

```gherkin
Given danh sách sync request có request của cả 3 mode, gồm request tạo trước khi có mode `Sync Only Segmentation`
And `Sync Mode` ở panel `Filter By` đang rỗng
When user mở danh sách sync request
Then danh sách hiện request của cả 3 mode
And cột `Sync Mode` đứng ngay sau cột `Title`, hiện tag mode của từng request
And request tạo trước khi có mode mới hiện đúng mode đã dùng là `Sync All Fields` hoặc `Sync Only Labels`
```

**US-06-AC-10** · Hai luồng sync cùng ghi một record *(EC-13)*

```gherkin
Scenario: Hai lượt ghi lần lượt
  Given một request `Sync All Fields` và một request `Sync Only Segmentation` cùng ghi một record PIW / PIM
  When hai lượt sync chạy
  Then hai lượt ghi record đó lần lượt, không ghi đồng thời

Scenario Outline: Lượt hoàn tất sau quyết định value segmentation
  Given hai lượt trên cùng ghi record của PI [P]
  And PI [P] có value segmentation [V1] lúc lượt <lượt trước> chạy và [V2] lúc lượt <lượt sau> chạy
  When lượt <lượt trước> hoàn tất, rồi lượt <lượt sau> hoàn tất
  Then value segmentation trên record = [V2]
  And mapping và `labels` trên record là của lượt `Sync All Fields`

  Examples:
    | lượt trước                  | lượt sau                    |
    | `Sync All Fields`           | `Sync Only Segmentation`    |
    | `Sync Only Segmentation`    | `Sync All Fields`           |
```

**US-06-AC-11** · Tooltip `ⓘ` từng mode nêu field được cập nhật *(BR-22)*

```gherkin
Scenario Outline: Di chuột vào icon `ⓘ` của một mode
  Given user đang mở popup `Create Sync Request`
  When user di chuột vào icon `ⓘ` cạnh <mode>
  Then tooltip hiện dòng `sync.modeTipTitle`
  And các dòng sau là <nội dung>, mỗi field một dòng

  Examples:
    | mode                     | nội dung                                                     |
    | `Sync All Fields`        | `sync.modeAllTip`                                            |
    | `Sync Only Labels`       | `sync.modeLabelsTip`                                         |
    | `Sync Only Segmentation` | `sync.modeDynamicTip` — mọi segmentation đang mở theo BR-04 |
```

---

### US-07 — Job nền từ 1.000 PI

**As a** ECI Data member có quyền `Can edit product item`
**I want to** lượt gắn / gỡ value từ 1.000 PI chạy nền và theo dõi được ở ô `Progress`
**So that** làm việc khác trong lúc hệ thống ghi tới 50.000 PI, và biết chính xác bao nhiêu PI thành công, bao nhiêu thất bại khi job kết thúc.

| Field | Value |
|---|---|
| Entry Point | Popup `Set Segmentation` / `Clear Segmentation value` · ô `Progress` trên header Product Management |
| Trigger | Xác nhận một lượt có phạm vi từ 1.000 PI |
| Pre-condition | Có `Can edit product item`, đang ở Edit Mode |
| BR chính | BR-12, BR-16, BR-17, BR-19 |

#### Acceptance Criteria

**US-07-AC-01** · Ngưỡng chạy nền 1.000 PI *(BR-16)*

```gherkin
Scenario Outline: Ghi ngay hay chạy nền theo số PI
  Given phạm vi gồm <số PI> PI
  When user mở popup <popup> và chọn xong field
  Then popup <báo trước>
  When user xác nhận lượt
  Then lượt <cách chạy>

  Examples:
    | số PI    | popup                              | báo trước                    | cách chạy                                      |
    | 999      | `Set Segmentation`                 | không hiện `set.async`       | ghi ngay, toast xanh lá `bulk.updated`         |
    | 1,000    | `Set Segmentation`                 | hiện `set.async`             | chạy nền                                       |
    | 50,000   | `Set Segmentation`                 | hiện `set.async`             | chạy nền                                       |
    | 999      | `Clear Segmentation value`         | không hiện `clear.async`     | ghi ngay, toast xanh lá `bulk.updated`         |
    | 1,000    | `Clear Segmentation value`         | hiện `clear.async`           | chạy nền                                       |
```

**US-07-AC-02** · Job nền bắt đầu *(BR-16)*

```gherkin
Scenario Outline: Bắt đầu job gắn hoặc gỡ
  Given ô `Progress` đang đếm [K] job chưa kết thúc
  When user xác nhận một lượt <loại> trên <field> với phạm vi [TOTAL] PI, [TOTAL] từ 1,000 trở lên
  Then popup đóng, toast xanh dương `job.started` kèm <mô tả>, [FIELD] = <hiển thị>
  And ô `Progress` đếm [K] + 1 và có pulse-dot
  And popover của ô `Progress` liệt kê job mới gồm loại thao tác, <hiển thị>, [TOTAL] và % tiến độ
  And user thao tác tiếp trên màn hình, màn hình không bị khóa

  Examples:
    | loại          | field                  | mô tả                 | hiển thị                 |
    | gắn value     | Pack Size              | `job.startedSet`      | `Pack Size`              |
    | gỡ value      | Pack Size              | `job.startedClear`    | `Pack Size`              |
    | gỡ value      | Pack Size và Pack Type | `job.startedClear`    | `Pack Size, Pack Type`   |
```

**US-07-AC-03** · Job nền xong *(BR-16, BR-17)*

```gherkin
Scenario Outline: Kết thúc thành công
  Given job nền <loại> trên <field> đang chạy trên tập [TOTAL] PI đã chốt và ô `Progress` đếm [K] job
  And trong tập có [M] PI value không đổi sau lượt này
  When job ghi xong toàn bộ phạm vi
  Then toast xanh lá <toast> với [FIELD] = <hiển thị> và [N] = [TOTAL], kể cả [M] PI value không đổi
  And job rời popover của ô `Progress`, ô đếm [K] − 1
  And khi không còn job nào, ô hiện `Progress (0)` và popover hiện `job.empty`

  Examples:
    | loại          | field                  | toast              | hiển thị                 |
    | gắn value     | Pack Size              | `job.doneSet`      | `Pack Size`              |
    | gỡ value      | Pack Size              | `job.doneClear`    | `Pack Size`              |
    | gỡ value      | Pack Size và Pack Type | `job.doneClear`    | `Pack Size, Pack Type`   |
```

**US-07-AC-04** · Job chạy tới hết bất kể màn hình *(BR-12, BR-17)*

```gherkin
Scenario Outline: Thao tác của user sau khi đã chốt tập PI
  Given job nền đang chạy trên tập PI đã chốt lúc user bấm xác nhận
  When user <thao tác>
  Then job vẫn chạy tới hết trên đúng tập PI đã chốt

  Examples:
    | thao tác                            |
    | đổi bộ lọc                          |
    | rời màn Product Management          |
    | tick một tập PI khác trên bảng      |
```

**US-07-AC-05** · Không có thao tác hủy job *(BR-17)*

```gherkin
Scenario Outline: Popover không có đường can thiệp
  Given ô `Progress` có một job <trạng thái>
  When user mở popover của ô `Progress`
  Then popover không có thao tác hủy job
  And không có cách gỡ PI khỏi tập đã chốt của job

  Examples:
    | trạng thái       |
    | đang chạy        |
    | đang treo        |
    | đang nằm chờ     |
```

**US-07-AC-06** · Lỗi hạ tầng: job treo rồi chạy tiếp *(EC-01)*

```gherkin
Given job nền đã commit được [B] lô trên tập PI đã chốt
When service hoặc DB không phản hồi
Then job chuyển sang trạng thái treo, toast vàng cam `job.pausedTitle` kèm `job.paused`
And trong popover của ô `Progress`, thanh tiến độ của job đổi màu cảnh báo, giữ nguyên % đã đạt, kèm tag `job.statusPaused`
And hệ thống tự thử lại sau 1 phút, 5 phút, 15 phút, sau đó cứ 15 phút một lần
When service phản hồi lại trong trần treo
Then job chạy tiếp từ lô kế tiếp sau [B] lô đã commit, không ghi lại lô đã commit
And thanh tiến độ về màu thường và job chạy tới hết
And mỗi PI có value đổi chỉ có 1 dòng lịch sử cho lượt này
```

**US-07-AC-07** · Treo quá trần treo *(EC-01, BR-16)*

```gherkin
Scenario Outline: Job `Failed` khi hết trần treo
  Given job nền đang treo sau khi đã ghi [OK] PI trong phạm vi [TOTAL] PI
  And <số PI bị bỏ qua> PI trong phạm vi đã bị bỏ qua vì bị xóa hoặc archive (EC-05)
  When service vẫn không phản hồi sau 60 phút kể từ lần thử lại đầu tiên của lần treo này
  Then job chuyển `Failed`
  And [OK] PI đã ghi giữ value mới, không rollback
  And toast đỏ nhạt <toast> với [OK] và [FAIL] = [TOTAL] − [OK] − [SKIP]
  And `Action history` chỉ có dòng cho PI đã ghi thật
  And job rời popover của ô `Progress`

  Examples:
    | số PI bị bỏ qua   | toast                 |
    | 0                 | `job.failed`          |
    | [SKIP] > 0        | `job.failedSkipped`   |
```

**US-07-AC-08** · Quá trần thời gian một lượt *(EC-02, BR-16)*

```gherkin
Scenario Outline: Job `Failed` khi quá trần một lượt
  Given job nền đã bắt đầu ghi trên phạm vi [TOTAL] PI
  And <số PI bị bỏ qua> PI trong phạm vi đã bị bỏ qua vì bị xóa hoặc archive (EC-05)
  When thời gian ghi của job vượt 60 phút, không tính thời gian treo và thời gian nằm chờ
  Then job dừng và chuyển `Failed`, không treo chờ thử lại
  And phần đã ghi được giữ, toast đỏ nhạt <toast> với [OK] và [FAIL] = [TOTAL] − [OK] − [SKIP]

  Examples:
    | số PI bị bỏ qua   | toast                 |
    | 0                 | `job.failed`          |
    | [SKIP] > 0        | `job.failedSkipped`   |
```

**US-07-AC-09** · PI trong tập đã chốt bị xóa hoặc archive khi job ghi tới *(EC-05)*

```gherkin
Scenario Outline: Bỏ qua PI đã bị xóa hoặc archive
  Given job nền <loại> trên field [F] đang chạy trên tập [TOTAL] PI đã chốt
  And trước khi job ghi tới, [SKIP] PI trong tập <thay đổi>
  When job ghi xong
  Then job không `Failed`
  And toast xanh lá <toast> với [N] = [TOTAL] − [SKIP] và [SKIP]
  And không sinh dòng lịch sử cho [SKIP] PI bị bỏ qua

  Examples:
    | loại         | thay đổi            | toast                    |
    | gắn value    | bị xóa              | `job.doneSkipped`        |
    | gắn value    | bị archive          | `job.doneSkipped`        |
    | gỡ value     | bị xóa              | `job.doneSkippedClear`   |
    | gỡ value     | bị archive          | `job.doneSkippedClear`   |
```

**US-07-AC-10** · Chạm trần số job chạy song song *(EC-09)*

```gherkin
Given số job nền đang chạy đã chạm trần năng lực hệ thống
When user xác nhận một lượt mới từ 1,000 PI
Then lượt mới nằm chờ, không có thông báo lỗi
And ô `Progress` tính job đó vào [N] và liệt kê job đó như job đang chạy, tiến độ 0 %
But UI không có nhãn hay trạng thái riêng cho job đang chờ
And tập PI đã chốt giữ nguyên trong lúc chờ
And khi tới lượt, job bắt đầu ghi và trần 60 phút một lượt chỉ tính từ lúc đó
```

**US-07-AC-11** · Field bị xóa trước khi job ghi lô đầu tiên *(EC-10)*

```gherkin
Given job nền đã chốt tập PI trên field [F] nhưng chưa commit lô nào
When field [F] bị xóa theo BR-21
Then job chuyển `Failed` ngay, không treo
And không PI nào đổi value
And toast đỏ nhạt `job.failed`
```

**US-07-AC-12** · Quyền sửa bị gỡ sau khi đã chốt tập PI *(EC-07)*

```gherkin
Given user đã xác nhận một lượt từ 1,000 PI và job đã chốt tập PI
When quyền `Can edit product item` của account bị gỡ
Then job vẫn chạy tới hết trên tập đã chốt
When user xác nhận một lượt hàng loạt mới
Then server từ chối, không lượt nào được tạo
And màn hình thoát Edit Mode, xóa lựa chọn PI và hiện `perm.viewOnly`
```

**US-07-AC-13** · Job ghi đè value sửa tay *(EC-04)*

```gherkin
Given job nền gắn value [V] cho field [F] đang chạy hoặc đang treo, PI [P] nằm trong tập đã chốt và job chưa ghi tới [P]
When user khác sửa tay value của [P] ở field [F] thành [V2]
And sau đó job ghi tới [P]
Then [P] giữ value [V], không ai nhận cảnh báo
And `Action history` của [P] có dòng sửa tay [V2] và dòng của job [V] riêng biệt
```

**US-07-AC-14** · Job treo lại sau khi đã resume *(EC-01)*

```gherkin
Given job nền đã treo một lần, rồi resume trước khi hết trần treo
When service lại không phản hồi lần thứ hai
Then job chuyển sang trạng thái treo, toast vàng cam `job.pausedTitle` kèm `job.paused`
And hệ thống tự thử lại sau 1 phút, 5 phút, 15 phút, tính lại từ đầu cho lần treo này
And job chỉ chuyển `Failed` khi lần treo này kéo dài quá 60 phút kể từ lần thử lại đầu tiên của nó
```

---

### US-08 — Vòng đời field ở tầng dữ liệu

**As a** Dev / Data mở hoặc xóa dynamic field ở database theo yêu cầu đã duyệt
**I want to** field vừa mở dùng được ngay trên màn hình, còn field đang có value thì không xóa được
**So that** không cần release khi mở field mới, và không làm mất value ECI đã gắn.

| Field | Value |
|---|---|
| Entry Point | Database (ngoài màn hình) · màn Product Management để kiểm hệ quả |
| Trigger | Mở field mới · yêu cầu xóa field |
| Pre-condition | Field đã qua quy trình mở field (PRD-07 S6) |
| BR chính | BR-04, BR-21 |

#### Acceptance Criteria

**US-08-AC-01** · Field mới mở xuất hiện ở cả 4 chỗ và ở tooltip Sync Mode *(BR-04, BR-21, BR-22)*

```gherkin
Given Dev vừa mở field [F] ở database
When user nạp lại màn Product Management
Then [F] xuất hiện ở Column picker, nhóm `Segmentation` của panel `Filter By`, dropdown `Segmentation` của popup `Set Segmentation` và dropdown `Segmentation` của popup `Clear Segmentation value`
And ở cả 4 chỗ, [F] đứng sau các field được tạo trước nó
And khi user mở popup `Create Sync Request`, tooltip `ⓘ` của `Sync Only Segmentation` có thêm [F] sau các field được tạo trước nó
And mọi PI chưa gắn value ở [F]
```

**US-08-AC-02** · Field còn value thì không xóa được *(BR-21)*

```gherkin
Given ít nhất 1 PI đang giữ value ở field [F]
When Dev / Data yêu cầu xóa [F]
Then yêu cầu bị từ chối
And [F] cùng mọi value của nó giữ nguyên
```

**US-08-AC-03** · Xóa field 0 value *(BR-21)*

```gherkin
Given không PI nào giữ value ở field [F]
And user đang bật cột [F] và có chip bộ lọc trên [F]
When Dev / Data xóa [F]
And user nạp lại màn Product Management
Then [F] không còn ở 4 chỗ của BR-04 trên Product Management
And cột và chip bộ lọc của [F] bị gỡ
And khi user mở popup `Create Sync Request`, tooltip `ⓘ` của `Sync Only Segmentation` không còn [F]
But value của [F] đã chốt xuống snapshot PIW / PIM và các dòng lịch sử thao tác cũ của [F] vẫn giữ
```

---

### US-09 — Value dynamic field qua luồng ghi PIW / PIM đang chạy

**As a** ECI Data member
**I want to** value dynamic field xuống record PIW / PIM cùng các luồng đang chép thông tin PI — `Sync All Fields`, job tính WS/MS và Sync industry
**So that** không phải nhớ luồng riêng cho dynamic field, và record doanh số không lệch value giữa các luồng.

| Field | Value |
|---|---|
| Entry Point | Report Synchronization — sync request `Sync All Fields` / `Sync Only Labels` · job tính WS/MS (chạy theo lịch, không có màn hình) · Sync industry (Data Team chạy nền theo ticket) |
| Trigger | Lượt sync chạy · job tính WS/MS ghi kỳ mới hoặc tính lại tuần · Data Team chạy Sync industry |
| Pre-condition | Sync request và Sync industry: PI có record PIW / PIM ở period đang xét · job tính WS/MS: PI có doanh số ở kỳ đang tính |
| BR chính | BR-27, BR-28, BR-29 |

#### Acceptance Criteria

**US-09-AC-01** · `Sync All Fields` ghi value dynamic field cùng mapping và labels *(BR-27)*

```gherkin
Scenario Outline: Value trên PI lúc lượt sync chạy
  Given PI [P] có record PIW / PIM ở một period trong `Sync Period`, industry của record không lock ở period đó
  And lúc lượt sync chạy, field [F] của PI [P] <trên PI>
  When lượt sync `Sync All Fields` chạy cho PI [P]
  Then record của PI [P] có field [F] = <record>
  And mapping và `labels` của record bằng của PI [P]

  Examples:
    | trên PI                 | record   |
    | có value [V]            | [V]      |
    | trống (đã gỡ value)     | trống    |
```

**US-09-AC-02** · `Sync All Fields` bị cổng lock SKIP thì giữ cả value dynamic field *(BR-27)*

```gherkin
Given lúc tạo request, industry [I] đang lock
And PI [P] thuộc [I] có record ở period đã chốt, value dynamic field trên PI khác record
When lượt sync `Sync All Fields` chạy
Then record của PI [P] ở period đó bị SKIP
And value dynamic field, mapping và `labels` của record giữ nguyên
```

**US-09-AC-03** · `Sync Only Labels` không chạm cột dynamic field *(BR-27)*

```gherkin
Given PI [P] có record PIW / PIM ở một period trong `Sync Period`
And value dynamic field và `labels` của PI [P] đều đã khác record
When lượt sync `Sync Only Labels` chạy cho PI [P]
Then `labels` của record bằng của PI [P]
But value dynamic field của record giữ nguyên
```

**US-09-AC-04** · Job tính WS/MS chụp value dynamic field vào kỳ mới tính *(BR-28)*

```gherkin
Scenario Outline: Value trên PI lúc job tính
  Given lúc job tính WS/MS chạy cho một kỳ mới, field [F] của PI [P] <trên PI>
  When job ghi record của PI [P] cho kỳ đó
  Then record có field [F] = <record>
  And record mang Industry, Standard Category, Model, Brand, Label của PI [P] tại cùng lúc tính

  Examples:
    | trên PI                 | record   |
    | có value [V]            | [V]      |
    | trống                   | trống    |
```

**US-09-AC-05** · Tuần được tính lại không chụp lại value *(BR-28)*

```gherkin
Given record PIW của PI [P] ở một tuần đã tính, field [F] trên record = [V1]
And sau đó value field [F] trên PI [P] đổi thành [V2]
When job tính WS/MS tính lại tuần đó
Then số của record được cập nhật
But field [F] trên record vẫn = [V1]
```

**US-09-AC-06** · Sync industry chép value dynamic field khi được chỉ định *(BR-29)*

```gherkin
Scenario Outline: Chỉ định field cập nhật
  Given PI [P] thuộc industry [I] có record PIW / PIM ở period không bị lock, value field [F] trên PI khác record
  When Data Team chạy Sync industry cho [I] với danh sách field cập nhật <danh sách>
  Then field [F] trên record của PI [P] <kết quả>

  Examples:
    | danh sách                 | kết quả                          |
    | có field [F]              | bằng value của PI [P] lúc chạy   |
    | không có field [F]        | giữ nguyên                       |
```

---

## S7. Dependency

- **[02-F01 Exclude Locked Industries](https://git.portal.younetmedia.com/YNM/product-ai-docs/-/blob/feature/dynamic-field/EcomHeat/specs/02-lock-industry-sync/02-F01-exclude-locked-industries-sync.md)** — cổng lock Restricted Industries mà `Sync Only Segmentation` đi qua (BR-24): luật lock (02-F01 BR-06, BR-08, BR-09), trạng thái `Synced` khi SKIP (02-F01 EC-07), xử lý lỗi / timeout / gián đoạn của lượt sync (02-F01 EC-06).
- **Report Synchronization đang chạy** — mode mới dùng chung luồng sync PI → PIW / PIM, `Sync Period`, `Select Data Set` và quyền tạo request; `Sync All Fields` ghi thêm value dynamic field (BR-27).
- **Job tính WS/MS** — chụp thêm value dynamic field vào record kỳ mới tính (BR-28). Job do team **Data Pipeline** sở hữu; phần việc này do App chịu trách nhiệm (PRD-07 S11 #27).
- **Sync industry của Data Team** — chép value dynamic field khi được chỉ định trong danh sách field cập nhật (BR-29); dùng cách chỉ định field đang có.
- **Product Management đang chạy** — Column picker, panel `Filter By`, Edit Mode, cách tick PI và trần chọn hàng loạt 50.000 PI, ô `Progress`, 2 quyền `Can view product item management` / `Can edit product item`.
- **Hạ tầng job nền** — chạy lượt từ 1.000 PI theo lô, treo / thử lại / chạy tiếp (EC-01), hàng đợi khi chạm trần năng lực (EC-09); trần job song song do Dev / Infra chốt ở technical spec.
- **Dynamic field ở database** — Dev / Data mở và xóa field (BR-04, BR-21) theo quy trình mở field ngoài hệ thống (PRD-07 S6).

---

## S8. Impact Analysis

### Existing feature bị ảnh hưởng

- **Product Management — bảng & Column picker:** Column picker chia 2 nhóm `System columns` / `Segmentation`. Regression: bật / tắt, `Select All`, `Apply` / `Cancel` và việc lưu danh sách cột đã áp cho lần mở sau của cột hệ thống; cột segmentation lưu cùng cách đó (BR-03).
- **Product Management — panel `Filter By`:** chia lại toàn bộ panel theo prototype. Panel đang chạy xếp ~28 control trong một cột.
  - 6 nhóm thu gọn được: `Classification` · `Segmentation` (mới) · `Data quality & status` · `Sales metrics` · `Keywords` · `Dates & activity`; thêm ô tìm nhanh control theo tên (S5.3).
  - 8 cờ sản phẩm đặc biệt — `Unknown Model` · `Combo Category` · `Undefined Category` · `Overseas Products` · `Exclude Gift Products` · `Special Gift` · `Unclassified Products` · `Selection Brand's different from official Brand` — gom vào 1 multi-select `Special product flags`, thay 8 checkbox rời. Mỗi cờ vẫn là 1 điều kiện, 1 chip.
  - Dải chip phía trên bảng và chấm cam trên nút `Filter` **giữ như màn đang chạy**; chip của nhóm `Segmentation` dùng chung dải này (BR-07). Badge đếm ở tiêu đề từng nhóm **trong** panel là phần mới, đi cùng việc chia nhóm.
  - Regression: từng control hiện có lọc đúng như trước sau khi đổi chỗ; chọn cờ trong multi-select cho kết quả như tick checkbox cũ; kết hợp với ô `Search`, `Remove All`, `Reset`.
- **Product Management — Edit Mode & thao tác hàng loạt:** thêm 2 nút `Set Segmentation` / `Clear Segmentation`; đổi bộ lọc hủy lựa chọn PI (BR-08). Regression: tick PI, chọn toàn bộ PI khớp bộ lọc, `Set Label` / `Clear Label`.
- **Product Management — menu `⋮` và ô `Progress`:** thêm mục `View segmentation detail`; ô `Progress` có thêm loại job gắn / gỡ segmentation. Chuỗi khi không có job đổi từ `Not found item!` sang `job.empty` — áp cho cả job nền đang có.
- **Report Synchronization:** popup `Create Sync Request` thêm mode thứ 3; danh sách thêm cột và bộ lọc `Sync Mode`.
  - `Sync All Fields` **đổi hành vi**: ghi thêm value dynamic field (BR-27).
  - UI đang chạy **đổi**: bỏ tooltip `ⓘ` chung cạnh tiêu đề `Sync Mode`; thêm `ⓘ` cạnh `Sync All Fields` và `Sync Only Labels` (BR-22); ghi chú `(Apply Restricted Industries)` của 02-F01 có thêm tooltip `sync.modeNoteTip` (BR-24).
  - Regression: `Sync All Fields` vẫn ghi mapping và `labels`, cổng lock vẫn SKIP như 02-F01; `Sync Only Labels` chạy đúng như 02-F01, không chạm cột dynamic field; mặc định vẫn là `Sync All Fields`.
- **Job tính WS/MS:** **đổi hành vi** — kỳ mới tính chụp thêm value dynamic field của PI (BR-28). Regression: số, Industry, Standard Category, Model, Brand, Label của record vẫn đúng như trước; tuần tính lại chỉ cập nhật số.
- **Không đổi:**
  - Các field còn lại của popup `Create Sync Request` — `Request Title`, `Description`, `Sync Period`, `Select Data Set`, `Include Products by ID`, `Create another`.
  - Cách tick PI và trần chọn hàng loạt 50.000 PI của Product Management (BR-11).
  - Phạm vi job hiện trong ô `Progress` và nơi hiện toast kết quả của job nền — giữ như ô `Progress` đang chạy (BR-17).
  - Quyền tạo sync request (BR-25); không thêm quyền mới cho Product Management (BR-01).
  - Hành vi `Sync Only Labels` theo 02-F01; phần mapping, `labels` và cổng lock của `Sync All Fields` theo 02-F01.
  - Luồng Sync industry của Data Team — value dynamic field đi qua cách chỉ định field cập nhật đang có (BR-29).
  - Label và mọi luồng label — 07-F01 không gắn, gỡ hay convert label (Label Migration thuộc 07-F02).

### Data

- **Thêm:** dynamic field trên PI với value theo kiểu Number / Text · value dynamic field trên record PIW / PIM · lịch sử thao tác dynamic field · giá trị `Sync Only Segmentation` cho Sync Mode của sync request. Tên cột, kiểu lưu: S9.
- **Không đổi:** `industry_id`, `model_id`, `brand_id`, `product_line_id`, `labels` trên PI và trên PIW / PIM.
- Sync request đã tạo trước khi có mode mới giữ đúng mode đã dùng (BR-26) — không cần migrate data request cũ.

### System

- **Job nền mới:** lượt từ 1.000 tới 50.000 PI, ghi theo lô; benchmark 11 job song song, trần thật do Dev / Infra chốt ở technical spec (S4).
- **Tải đọc:** bộ lọc theo dynamic field và con số xem trước (BR-14, BR-15) chạy trên kho ≥ 1 triệu PI, theo mốc S4.
- **Tải ghi PIW / PIM:** thêm lượt sync mode mới; ghi lần lượt với luồng khác trên cùng record (EC-13). Mỗi lượt `Sync All Fields` và mỗi lần job tính WS/MS ghi kỳ mới ghi thêm value dynamic field (BR-27, BR-28).

### Failure impact

- **Job nền `Failed`** (hết trần treo, quá trần một lượt): phần đã ghi được giữ, phạm vi có thể nửa value mới nửa value cũ. ECI biết qua toast `job.failed` / `job.failedSkipped`, lọc lại theo field rồi chạy lượt bù. Không có `Cancel`.
- **User không nhận toast kết quả** (không mở màn hình lúc job kết thúc): không xem lại được kết quả vì ô `Progress` không giữ job đã kết thúc — hạn chế đã biết (BR-17); ECI kiểm lại bằng bộ lọc field.
- **Lượt dưới 1.000 PI lỗi:** không PI nào đổi value (EC-03).
- **Lượt sync mode mới lỗi:** xử lý theo 02-F01 EC-06; record chưa ghi giữ value cũ.
- **Không nạp được danh sách field:** chặn thao tác hàng loạt, không chạy trên danh sách field rỗng (EC-08).
- **Value sai đã xuống report** (qua sync hoặc job tính WS/MS): sửa value trên PI rồi sync lại; record ở period đã chốt của industry đang lock phải mở lock trước (BR-24).

---

## S9. DB Schema & Data Models *(Dev-owned — Gate 3)*

> Do Dev viết ở Gate 3 — sau khi BA approve S1–S8.
> Mục tiêu: map **business field (S2)** — dynamic field, value theo kiểu Number / Text, snapshot tuần / tháng trên PIW / PIM, lịch sử thao tác, job nền — sang collection / table + system field name thực tế; define data models để AI coding có đủ context, không hallucinate.
> **BA KHÔNG điền section này.**

---

## Change Log

| Version | Date | Author | Thay đổi |
|---|---|---|---|
| 1.7 | 01/12/2026 | NhungNTC + AI | Sửa theo review vòng 6 (incremental, 9/10) và cross-review lần 4:<br>(1) Tooltip `ⓘ` của `Sync Only Segmentation` khi không nạp được danh sách segmentation: ghi vào EC-08 (nhãn thêm `[Sync]`), BR-04 tính tooltip là chỗ dùng thứ 5, US-01-AC-08 thêm dòng `Examples` kiểm chữ `Segmentation` thay danh sách, US-08-AC-03 kiểm field đã xóa rời tooltip.<br>(2) S8 khai báo phần UI đang chạy bị đổi: bỏ `ⓘ` chung cạnh `Sync Mode`, thêm `ⓘ` cho 2 mode cũ, tooltip `sync.modeNoteTip` trên ghi chú lock của 02-F01, chuỗi `job.empty` của ô `Progress`. |
| 1.6 | 01/12/2026 | NhungNTC + AI | Sửa theo review MR, giữ tên hiển thị `Segmentation` (tên đã chốt với ECI Team, không đổi sang "attribute"):<br>(1) Sync Mode: bỏ tooltip `ⓘ` chung cạnh tiêu đề; cạnh nhãn từng mode có icon `ⓘ`, di chuột hiện tooltip liệt kê field mode đó cập nhật, mỗi field một dòng (`sync.modeTipTitle` · `sync.modeAllTip` · `sync.modeLabelsTip` · `sync.modeDynamicTip`); tooltip `Sync Only Segmentation` liệt kê mọi segmentation đang mở theo BR-04 (BR-22, US-06-AC-01, thêm US-06-AC-11, US-08-AC-01).<br>(2) Ghi chú `sync.modeNote` có tooltip `sync.modeNoteTip` giải thích cổng lock Restricted Industries (BR-24).<br>(3) `Action history`: nhãn `Set` / `Cleared` thay `set_field` / `clear_field`, value đã gỡ hiện `—` thay `null` (BR-19, S5.1, S5.3, US-03, US-04, US-05). Mã action lưu audit log phía Dev không đổi.<br>(4) Bỏ chữ "field" khỏi chuỗi hiển thị: dropdown `Field` / `Fields to clear` đổi thành `Segmentation`; sửa `field.loadError`, `value.hintTextMore`, `err.notNumber`, `err.notText`, `set.selectFieldFirst`, `set.fieldRequired`, `clear.fieldRequired`, `clear.impact`, `clear.nothing`.<br>(5) Sửa chữ EN: `job.empty` → `No running jobs` (chuỗi dùng chung với job nền đang chạy), `toast.updated`, `toast.updateFailed`, `filter.chipUnset` → `[FIELD]: Not set`.<br>(6) Prototype sửa theo; chụp lại ảnh `_assets/` bị ảnh hưởng. |
| 1.5 | 01/12/2026 | NhungNTC + AI | Sửa theo góp ý UX (tên hiển thị chung giữ `Segmentation`, không dùng "Attribute"):<br>(1) S5.2 `field.columnHint`: tooltip header cột segmentation chỉ còn gợi ý nhập theo kiểu (vd `Number · 0 – 1000000`), bỏ tiền tố `Segmentation ·`.<br>(2) Column picker: bỏ tooltip `Segmentation` trên tên field — tên nhóm đã nằm ngay trên. Menu `⋮` giữ `View segmentation detail` vì popup gồm cả `Current values` lẫn `Action history`.<br>(3) Chụp lại 13 ảnh `_assets/` theo prototype hiện tại; `03-filter-dynamic.png` đổi tên thành `03-filter-segmentation.png`.<br>(4) Header `PRD Ref` trỏ record 1.10. |
| 1.4 | 01/12/2026 | NhungNTC + AI | BR-25, US-06-AC-07: trần Product ID của một sync request đổi **1.000 → 5.000**, theo trần 2 mode sync đang chạy. Ngưỡng chạy nền 1.000 PI (BR-16) và trần 50.000 PI / lượt hàng loạt (BR-11) giữ nguyên. |
| 1.3 | 25/11/2026 | NhungNTC + AI | Đồng bộ tên gọi nhóm cột và các thao tác nghiệp vụ trên UI từ "Dynamic field" sang "Segmentation" theo yêu cầu PO/BA:<br>(1) Column picker: nhóm `Dynamic field` đổi thành `Segmentation`; tooltip tên cột đổi thành `Segmentation`.<br>(2) Table Header & Tooltip: `field.columnHint` đổi thành `Segmentation · [gợi ý theo kiểu]`.<br>(3) Panel Filter By: nhóm `Dynamic field` đổi thành `Segmentation`.<br>(4) Nút & Popup hàng loạt: đổi thành `Set Segmentation` / `Clear Segmentation` (và `Clear Segmentation value`).<br>(5) Menu ngữ cảnh & Chi tiết: `View segmentation detail` và `Segmentation detail`.<br>(6) Report Synchronization: Sync Mode thứ 3 đổi tên thành `Sync Only Segmentation` (cập nhật S1, S2 BR-22 → BR-25, S3 EC-11/EC-13, S5, S6 US-06, S7, S8).<br>(7) S3 EC, S5 Copy Deck & UI States, S6 User Stories (US-01, US-02, US-04, US-05, US-07, US-08), S8 đồng bộ theo tên mới; Prototype đồng bộ bản dịch EN/VN. |
| 1.2 | 25/11/2026 | NhungNTC + AI | Đồng bộ PRD-07 record 1.8 theo Phương án 2 (không giới hạn số chữ số thập phân field Number):<br>(1) S2 bảng quy tắc nhận value: bỏ giới hạn tối đa 2 chữ số thập phân; nhận mọi số thực hợp lệ 0 – 1.000.000; thứ tự kiểm lỗi bỏ `err.decimals`; `1.500` lưu thành `1.5`.<br>(2) S2 nhóm 3: bước nhảy ô lọc min/max thành `any`.<br>(3) S5.2 UI messages: `value.hintNumber` bỏ `up to 2 decimals`; `value.hintNumberMore` bỏ câu giới hạn 2 decimals; bỏ mã lỗi `err.decimals` (S5.2 còn **66 message key**).<br>(4) S6 US-03-AC-01: cập nhật Examples — `1.505` lưu 1.505, `1.500` lưu 1.5, `0.12345` lưu 0.12345, `2000000.555` báo `err.range`. |
| 1.1 | 21/10/2026 | Vuong Ngoc (taivn) + Claude (AI) | Sửa theo review vòng 5 (incremental, 9/10 — [`_review-07-F01-…`](#review-frd-07-f01)):<br>(1) S5.2 thêm `detail.loadErrorTitle`, `detail.loadErrorDesc` cho EC-16, chuỗi lấy từ prototype; EC-16 và US-01-AC-09 trỏ 2 key này (`P-07`).<br>(2) US-07-AC-08 thành Scenario Outline phủ cả `job.failedSkipped` khi quá trần một lượt (`B-17`).<br>(3) US-01-AC-02 thêm dòng áp cột rồi nạp lại trang; S8 regression Column picker gồm việc lưu danh sách cột (`B-19`).<br>(4) US-04-AC-10 chỉ còn popup `Set Dynamic Field`; dòng popup `Clear Dynamic Field value` chuyển sang AC mới US-05-AC-08 (`B-20`).<br>(5) S8 *Không đổi* thêm phạm vi job trong ô `Progress` và nơi hiện toast (`B-08`). SPEC-INDEX sửa Status dòng initiative (`B-21`).<br>(6) Chốt `B-18` theo hướng A: ô bảng báo lỗi lần đầu lúc lưu; ô đang hiện lỗi thì kiểm lại sau mỗi lần sửa — hết vi phạm thì xóa lỗi, còn vi phạm thì hiện thông báo của luật đầu tiên còn vi phạm. Sửa bảng *Kiểu field & quy tắc nhận value* (tách ô bảng với popup `Set Dynamic Field`, đóng `B-03`), BR-10, S5.3; US-03-AC-04 thêm 1 Scenario, vẫn 76 AC. Prototype: ô bảng kiểm lại value khi đang có lỗi, thay cho xóa lỗi ngay khi gõ.<br>(7) Cross-review lần 3 (21/10/2026, đạt done-bar): header `PRD Ref` trỏ PRD-07 record 1.7 — PRD bỏ chữ "export" ở S6 mục Number cho khớp S5.1 (`C1-03`).<br>S5.2 lên **67 message key**, S6 lên **76 AC**. |
| 1.0 | 19/10/2026 | NhungNTC + Claude (AI) | Sửa theo QC review v3 lần #1 (skill `ynm-qc-review-docs-v3`, 19/10/2026), BA đồng ý hướng đề xuất cho cả 12 finding:<br>(1) Field Text dài tối đa **255 ký tự** sau khi trim, vượt thì `err.tooLong` (G-01). Value vi phạm nhiều luật chỉ hiện thông báo của luật đầu tiên theo thứ tự kiểm cố định cho Number và Text (G-05).<br>(2) BR-16 định nghĩa `[FAIL]` không gồm PI bị bỏ qua; thêm `job.failedSkipped` cho job `Failed` có PI bị bỏ qua; US-07-AC-07 sửa công thức (G-02, đóng review nội bộ `B-11`).<br>(3) EC-05 mở rộng sang lượt ghi ngay (bỏ qua PI, toast `bulk.updatedSkipped`) và lưu một PI trên ô bảng (không lưu, như EC-14); thêm US-03-AC-11, US-04-AC-10 — US-04-AC-10 chỉ áp cho phạm vi tick từng PI (G-03; QC review lần #2 G-01).<br>(4) BR-17, S8: phạm vi job và nơi hiện toast giữ như ô `Progress` đang chạy; user không nhận toast thì không xem lại được kết quả — hạn chế đã biết, ECI kiểm lại bằng bộ lọc field (G-04).<br>(5) S4, EC-01: trần treo 60 phút tính cho **mỗi lần treo**, giãn cách thử lại tính lại từ 1 phút sau mỗi lần resume; thêm US-07-AC-14 (G-06).<br>(6) Thêm EC-16 + US-01-AC-09: lỗi khi mở chi tiết PI dùng pattern Error của `ux-standards.md` (G-08, đóng `B-12`). BR-06: `Contains ...` trim chuỗi tìm, có phân biệt dấu; BR-10: so value Text phân biệt hoa / thường (G-09). BR-03: danh sách cột lưu như cột hệ thống (G-10). S5.1 bỏ chữ "export" — 07-F01 không có chức năng export (G-07). US-05-AC-05 viết thành Gherkin đầy đủ (V-01). PRD-07 lên 1.6 (XD-01).<br>S3 lên **16 EC**, S6 lên **75 AC**, S5.2 thêm 3 message key. |
| 0.9 | 19/10/2026 | NhungNTC + Claude (AI) | BA chốt review `D-08`, `D-09` theo hướng B ([`_review-07-F01-…`](#review-frd-07-f01)); đồng bộ PRD-07 record 1.5. Value dynamic field đi cùng các luồng đang chép thông tin PI xuống PIW / PIM:<br>(1) BR-27: `Sync All Fields` ghi thêm value dynamic field cùng mapping và `labels`, qua cùng cổng lock; `Sync Only Labels` không chạm cột này. EC-13, US-06-AC-10: cột dynamic field mang value của lượt hoàn tất sau cùng, bất kể mode.<br>(2) BR-28: job tính WS/MS chụp value dynamic field vào record kỳ mới tính; tuần tính lại không chụp lại. Job do team Data Pipeline sở hữu, App chịu trách nhiệm phần này (PRD-07 S11 #27). S1, S4 Data freshness, S7, S8 theo đó.<br>(3) BR-29: Sync industry chỉ định được value dynamic field như các field khác, dùng cách chỉ định field đang có — luồng không phải sửa (PRD-07 S11 #26).<br>(4) Thêm US-09 (6 AC) — S6 lên **9 US · 71 AC**.<br>(5) PO bỏ khối `Snapshot history (weekly)` khỏi popup chi tiết PI (đóng review `D-10`): BR-20 còn 2 khối `Current values` · `Action history`; S1, BR-05, S4 NFR, S5.1, US-01-AC-05/06 theo đó; bỏ message key `detail.noSnapshot`. Snapshot vẫn ghi xuống PIW / PIM (BR-23, BR-27, BR-28). Prototype bỏ khối, chụp lại ảnh `06-detail.png`.<br>(6) Đóng review `P-06`: BA đối chiếu màn đang chạy 19/10/2026 — dải chip phía trên bảng **đã có** (link `Remove All`), nút `Filter` chỉ có **chấm cam**, không có số. Theo màn thật: BR-07, BR-08, S5.3, US-02-AC-04 (thêm Scenario `Remove All`), US-02-AC-05 và S8 đổi `Clear all` → `Remove All`, badge số → chấm cam; S8 ghi dải chip và chấm cam là phần đang có. Prototype đổi theo.<br>(7) BA xác nhận bản sửa `P-04` (ảnh 13), `P-05` (disable nút xác nhận lúc đang đếm) của record 0.7 — không đổi nội dung.<br>(8) Review vòng 4 (10/10): sửa câu chữ `B-15` (S1 *Ngoài scope* — snapshot trên màn chi tiết PI) và `B-16` (US-09 `Pre-condition` tách sync / job tính WS/MS). Đổi số Initiative 06 → 07 (19/10/2026, merge `development`: 06 thuộc Product Item Vouchers): thư mục, Feature ID, PRD Ref và link đổi theo, nội dung không đổi. |
| 0.8 | 16/10/2026 | Vuong Ngoc (taivn) + Claude (AI) | Đóng cross-review `E6-01` ([`_cross-review-PRD-07.md`](#cross-review)): PO xác nhận một sync request nhận tối đa 1.000 Product ID. BR-25 thêm vế chia nhiều request khi phạm vi lớn hơn; US-06-AC-07 thêm bước kiểm trần; context `eci-data-processing.md` mục 6 ghi lại con số. |
| 0.7 | 16/10/2026 | Vuong Ngoc (taivn) + Claude (AI) | Sửa theo review 16/10/2026 (`P-04` → `P-06`, `B-14` — [`_review-07-F01-…`](#review-frd-07-f01)), chờ BA xác nhận. `D-08` → `D-10` chưa chốt nên chưa sửa:<br>(1) BR-14, BR-15, S5.3, US-04-AC-04, US-05-AC-02: lúc đang đếm số PI xem trước thì chỗ con số hiện skeleton, nút xác nhận disable tới khi đếm xong — cùng nguyên tắc EC-15. Thêm 1 `Scenario` vào mỗi AC, vẫn 65 AC.<br>(2) S8: khai báo việc chia lại panel `Filter By` theo prototype — 6 nhóm, ô tìm nhanh, 8 cờ sản phẩm đặc biệt gom 1 multi-select — kèm regression. S5.3: nhóm `Classification` và `Dynamic field` mở sẵn lần đầu như prototype.<br>(3) Chụp lại ảnh `13-toasts.png` (toast PI bị bỏ qua hiện "deleted or archived" như S5.2) và `03-filter-dynamic.png` (panel `Filter By` lúc mở lần đầu, sửa caption).<br>(4) Ghi bù: commit `7ab809eb` ngày 16/10/2026 đổi số initiative 05 → 06 vì 05 đã thuộc Country Prefix ID trên `development` — Feature ID, PRD Ref và link đổi theo, nội dung không đổi. |
| 0.6 | 13/10/2026 | NhungNTC + AI | Sửa theo review 12/10/2026 (P-01 → P-03, D-01 → D-07):<br>(1) BR-03, US-01-AC-03: cột dynamic field đứng sau cột `Label`, trước cột `AI Standard Category`, xếp theo thứ tự tạo field; prototype dời cột theo, chụp lại ảnh `01-list-edit-mode.png` · `02-column-picker.png`.<br>(2) S5.2: tách placeholder chip bộ lọc `[FROM]` / `[TO]` / `[TEXT]` khỏi `[MIN]` / `[MAX]` / `[N]`; `[FIELD]` của lượt gỡ nhiều field nối tên bằng `, ` (BR-17, US-07-AC-02, US-07-AC-03); cận Number viết `1000000`, không dấu phân cách.<br>(3) BR-16: định nghĩa *số PI đã cập nhật* — mọi PI lượt đã xử lý xong, kể cả PI value không đổi, không gồm PI bị bỏ qua.<br>(4) EC-14 + `toast.updateFailed` + US-03-AC-10: lưu value một PI lỗi thì ô giữ trạng thái sửa với value vừa gõ.<br>(5) EC-15 + `preview.countError` + US-04-AC-09, US-05-AC-07: đếm số PI xem trước lỗi thì báo tại chỗ kèm `Retry`, disable nút xác nhận.<br>(6) EC-05, US-07-AC-09: bỏ case "ra khỏi phạm vi", chỉ bỏ qua PI bị xóa hoặc archive; toast `job.doneSkipped*` đổi thành "deleted or archived".<br>(7) BR-02, EC-07, US-03-AC-08, US-07-AC-12: quyền bị gỡ giữa phiên thì màn hình nhận biết ở lần ghi kế tiếp hoặc khi nạp lại trang.<br>(8) BR-25 giữ nguyên — Report Synchronization chỉ có `By Specific Product Id` (BA xác nhận trên màn thật); PRD-07 lên 1.4 sửa câu Out of Scope.<br>(9) Review incremental 13/10/2026: S1 Non-Goal viết lại câu cách chọn PI theo PRD-07 1.4; US-03-AC-08 "thao tác kế tiếp" → "lần ghi kế tiếp hoặc khi nạp lại trang" cho khớp BR-02; US-01-AC-03 thêm Given thứ tự tạo field.<br>(10) Prototype: thêm nhóm `Server error` trên thanh Prototype Controls để xem EC-14 (`Save 1 PI`) và EC-15 (`Preview count`).<br>S3 lên **15 EC**, S6 lên **65 AC**. |
| 0.5 | 12/10/2026 | NhungNTC + AI | Ô `Progress` (BR-16, EC-09, S5.3, US-07-AC-10): `N` tính mọi job chưa kết thúc, **gồm cả job đang chờ**; UI không phân biệt job chờ với job đang chạy — theo cách ô `Progress` hiện tại đang hiển thị.<br>US-05-AC-06: phủ EC-06 cho popup `Clear Dynamic Field value` — S6 lên **62 AC**.<br>Bỏ section Open Questions: câu PM đã chốt vào BR / S4; 2 việc còn lại của Dev (xác nhận và nghiệm thu mốc S4, trần job song song) chuyển sang technical spec. |
| 0.4 | 12/10/2026 | NhungNTC + AI | (1) Sinh Phase 2: S6 **8 US · 61 AC** (US-01 xem · US-02 lọc · US-03 sửa từng PI · US-04 gắn hàng loạt · US-05 gỡ hàng loạt · US-06 `Sync Only Dynamic Fields` · US-07 job nền · US-08 vòng đời field); S7 Dependency; S8 Impact Analysis.<br>(2) Bộ lọc `min` / `max` (S2 nhóm 3): ngoài 0 – 1.000.000 thì tự kẹp về biên, không báo lỗi; không giới hạn số chữ số thập phân, so theo giá trị số, không làm tròn — làm tròn sẽ lọc sai (`max = 1.555` làm tròn thành `1.56` thì lọt PI value `1.56`).<br>(3) EC-05: thêm message `job.doneSkippedClear` cho job gỡ value có PI bị bỏ qua; `US-07-AC-09` phủ cả job gắn lẫn job gỡ; prototype thêm nút demo `Job cleared (skipped)`.<br>(4) S5.2 `err.notNumber`: ngữ cảnh gồm cả value thiếu chữ số ở một bên dấu chấm (`.5` · `5.`), khớp prototype. |
| 0.3 | 12/10/2026 | NhungNTC + AI | PM duyệt S1–S5 và chốt Open Questions #1, #2, #3 (phần PM):<br>(1) BR-16, BR-17, S5.3: ô `Progress` **không** giữ job đã kết thúc — báo toast kết quả xong thì gỡ job khỏi ô, số đếm về 0. Bỏ 4 message key `job.recent` · `job.result` · `job.statusDone` · `job.statusFailed` và placeholder `[H]`; prototype bỏ khối "đã kết thúc", chụp lại ảnh `12-progress-jobs.png`.<br>(2) BR-26: cột `Sync Mode` đứng ngay sau `Title`.<br>(3) S4: PM chốt giữ nguyên toàn bộ số liệu (trần một lượt 60 phút, trần treo 60 phút, P50 / P95 job 50.000 PI, các mốc màn hình); bỏ ghi chú "đề xuất của BA, chưa nghiệm thu", còn chờ Dev Lead nghiệm thu. |
| 0.2 | 11/10/2026 | NhungNTC + AI | Đồng bộ theo PRD-07 record 1.3:<br>(1) Header `PRD Ref` trỏ record 1.3.<br>(2) BR-24: lý do áp lock theo PRD-07 S9 — value field đi theo title PI, mỗi snapshot chỉ giữ 1 value nên business cần khóa; label dùng chung nhiều mục đích nên `Sync Only Labels` không khóa. Thêm: cần sync lại period đã chốt thì mở lock industry.<br>(3) S1 user journey bước 7: thêm đường mở lock industry để sync lại period đã chốt.<br>(4) Field Number (PM chốt 11/10/2026): value là giá trị số, hiển thị dạng tối giản — bỏ số 0 thừa ở cuối (`1500.50` → `1500.5` · `20.00` → `20`) và ở đầu (`007` → `7`); không nhận value thiếu chữ số ở một bên dấu chấm (`.5` · `5.`); số chữ số thập phân đếm theo chuỗi gõ, kể cả số 0 ở cuối (`1.500` không nhận); so sánh theo giá trị số (BR-10). Sửa tooltip `value.hintNumberMore` — bỏ câu "lưu đúng như gõ". |
| 0.1 | 09/10/2026 | NhungNTC + AI | Sinh lại Phase 1 (S1–S5) từ PRD-07 record 1.1, thay bản nháp đã xóa 05/10/2026. **26 BR · 13 EC · 11 mốc NFR (đề xuất) · 64 message key · 13 ảnh**. Quyết định nền kế thừa từ PRD-07 và các vòng chốt 24/09 → 05/10/2026: quy tắc nhận value Number / Text (whitelist ký tự, chặn dấu phẩy, không làm tròn) · hàng loạt ≤ 50.000 PI, chạy nền từ 1.000 PI, toast xanh lá / đỏ nhạt nêu cả số thành công và thất bại · job nền treo khi lỗi hạ tầng, tự thử lại 1 → 5 → 15 phút, không có `Cancel`, giữ phần đã ghi · last-write-wins không cảnh báo · chỉ xóa field khi 0 value (BR-21) · `Sync Only Dynamic Fields` ghi trống xuống record khi field trống, SKIP PI chưa có record, áp cổng lock 02-F01 · cột `Sync Mode` trên danh sách. Còn 2 TBD (giờ giữ job đã kết thúc · vị trí cột `Sync Mode`) và số liệu S4 chờ PM chốt. Chi tiết từng vòng: git history. |

---

<a id="brainstorm"></a>

# Phần 3 — Brainstorm

> Nguồn: [working-specs/_brainstorm-dynamic-field-product-management.md](https://git.portal.younetmedia.com/YNM/product-ai-docs/-/blob/feature/dynamic-field/EcomHeat/specs/07-dynamic-field/working-specs/_brainstorm-dynamic-field-product-management.md)

# Brainstorm Summary — Product Management: Dynamic Field & Label Governance

> Ngày: 24/06/2026 (cập nhật 25/06/2026) · Đồng bộ theo PRD-07 record 0.8: 17/09/2026, record 1.1: 09/10/2026 · Người tham gia: PM/BA (YouNet) + AI  
> Trạng thái: **Done** — đã chuyển thành [PRD-07](#prd-07). Hai file lệch nhau thì **lấy theo PRD-07**.

---

## Thay đổi khi đồng bộ PRD-07 (17/09/2026)

| Điểm | Brainstorm 25/06/2026 | Theo PRD-07 record 0.8 |
|---|---|---|
| Baseline QC của ECI | ~3 ngày / nhóm | **~nửa ngày / nhóm**; target **≤ 1 giờ cho toàn bộ các nhóm** |
| Nhu cầu mở field | ≥ 2 field / tuần | **2–3 field / quý** |
| Pain phía Product | Chưa có số liệu | Convert tên label → cột đơn trị; **~200 PI lỗi / category / đợt**, truy lỗi **1–2 giờ / đợt** |
| Field go-live | Pilot riêng Pack Size | 4 field: `Pack Size`, `Base Size`, `Bundle` (Number) · `Pack Type` (Text) |
| Field Text | Chuẩn hóa bằng enum / danh sách value cố định | Nhập tay theo **danh sách ký tự cho phép** (chữ cái, chữ số, khoảng trắng, `.` `,` `-` `_` — PRD-07 record 1.0), trim đầu / cuối, không nhận value dạng số |
| Quy trình mở field | Duyệt ≤ 4 giờ effort / request; field-ready chờ Dev | **2 chặng, mỗi chặng < 2 giờ làm việc**: Product xét duyệt ticket · Dev mở field ở database (PRD-07 record 1.1, S11 #15) |
| Sync | Phase 2 | Sync Mode `Sync Only Dynamic Fields` ở **Phase 0**, có áp Restricted Industries |
| Chia phase | Phase 1 / Phase 2, timeline TBD | **Phase 0** (07-F01) / **Phase 1** (07-F02), cùng **Q4/2026** |
| Thao tác hàng loạt | 50k PI, ngưỡng xử lý TBD | ≤ **50.000 PI / lượt**; từ **1.000 PI** chạy nền |

---

## Problem

### Persona bị ảnh hưởng

**ECI Data** — team nội bộ YouNet (~11 người, mỗi người phụ trách 1 industry on-track). Verify, mapping và gắn thuộc tính cho product items, từng PI lẫn hàng loạt.

- Dùng **labels** để biểu diễn thuộc tính đơn trị (VD: size tã/bỉm, pack size).
- Hệ thống **không chặn** một PI gắn nhiều label cùng nhóm (VD: cùng lúc Size S và Size M) — lỗi xảy ra **không có cảnh báo**.
- QC thủ công trên Product Management mất **~nửa ngày / nhóm**. ECI phải check **toàn bộ label** trong nhóm rồi sửa tay từng PI, nên **vẫn sót**.
- Nhóm lớn nhất là **Pack Size ~900 label**.

**PM / BA nội bộ (Product — P&R)** — quản lý governance nhóm thuộc tính sản phẩm, chịu trách nhiệm số liệu extract data và Looker giao khách.

- Mỗi đợt xuất report phải **convert tên label thành cột đơn trị**. PI gắn > 1 label cùng nhóm làm bước convert **lỗi**.
- Khoảng **200 PI lỗi / category / đợt**, rải rác ở nhiều period. Truy ra data sai mất **1–2 giờ / đợt**.
- Dữ liệu gốc không có ràng buộc 1 PI = 1 value, nên không đảm bảo **data nhất quán** giữa định nghĩa nhóm thuộc tính và giá trị thực tế trên PI.

### Cách hiện tại chưa đủ

- Từ 21/09/2026 có **03-F01 Label Validation**: quét trùng theo prefix tên label **sau khi** đã gắn, xuất file vi phạm để ECI sửa tay. Lỗi vẫn phát sinh, chỉ bị phát hiện muộn.
- Label không ép kiểu dữ liệu. Value dạng số (pack size) vẫn là chuỗi tên label, không lọc được theo khoảng giá trị.

### Pain cụ thể

| # | Pain | Mô tả |
|---|------|--------|
| P1 | Effort QC labels | ECI QC thủ công ~nửa ngày / nhóm, phải check toàn bộ label và sửa tay từng PI → vẫn sót, lỗi lọt thẳng xuống report. |
| P2 | Thiếu ràng buộc 1 PI = 1 value / group | Sản phẩm không có cơ chế ràng buộc 1 PI chỉ nhận **1 value duy nhất** trong cùng một label group. |
| P3 | Export / deliverable sai lệch | PI chứa nhiều labels cùng group → convert label thành cột lỗi, ~200 PI lỗi / category / đợt, Product mất 1–2 giờ / đợt truy lỗi. |

### Tiêu chí chọn phương án

Các yếu tố dưới đây vừa là lý do cần giải quyết bây giờ, vừa là khung so sánh khi chốt hướng giải pháp.

| # | Tiêu chí | Mô tả |
|---|----------|--------|
| C1 | Giảm effort QC labels | Giải pháp phải giúp ECI bớt check thủ công toàn bộ label trong nhóm (hiện ~nửa ngày / nhóm mà vẫn sót). |
| C2 | Ràng buộc 1 PI = 1 value / group | Mỗi PI chỉ nhận đúng 1 value trong cùng nhóm thuộc tính; hệ thống phải enforce — không để lỗi im lặng. |
| C3 | Governance & data nhất quán | PM/BA kiểm soát được định nghĩa nhóm thuộc tính; extract data / Looker / deliverable khách không bị sai do duplicate label trên cùng PI. |
| C4 | Linh động (timeline ECI & khách) | Khi Product duyệt mở field mới, field phải dùng được mà không đi chuỗi request → define → dev → release cho từng field. Nhu cầu dự kiến **2–3 field / quý**. |

---

## Hướng giải pháp (đã ghi nhận — đã chốt GP3)

### Giải pháp 1: Hard Field (field cứng)

**Mô tả**

Khi ECI cần một field mới, team tiến hành request và Product tiếp nhận xử lý. Field mới đi qua quy trình technical chuẩn:

```
Define requirement → Implement (Dev) → QC Test → Release
```

Mỗi field cứng được define với kiểu dữ liệu cố định (number, text, …) và mapping trực tiếp lên PI — thay cho cách biểu diễn bằng label group hiện tại.

**Ưu điểm (đã xác nhận)**

| # | Ưu điểm |
|---|---------|
| U1-1 | Mỗi field có **kiểu dữ liệu duy nhất** (number, text, …) → ép kiểu input từ user → giảm gắn nhầm / gõ nhầm. |
| U1-2 | ECI **filter trực tiếp theo field** thay vì verify label phức tạp → giảm effort QC; đồng thời đảm bảo **1 PI chỉ có 1 value** trên field đó. |
| U1-3 | **Governance rõ** ở tầng định nghĩa field — PM/BA và Dev cùng một contract cố định trước khi field vào production. |

**Nhược điểm (đã xác nhận)**

| # | Nhược điểm |
|---|------------|
| D1-1 | **Linh động thấp** — mỗi field mới phải đi full cycle define → dev → QC → release. |
| D1-2 | **Không đáp ứng timeline khách** khi cần field mới gấp. |
| D1-3 | **Chi phí triển khai cộng dồn** theo số field — với nhu cầu dự kiến **2–3 field / quý**, mỗi field ≈ một chu kỳ define → dev → QC → release (kèm thay đổi cấu trúc dữ liệu). |
| D1-4 | ~~Không scale khi ECI cần tạo từ 2 field trở lên trong cùng một tuần~~ — bỏ khi đồng bộ PRD-07: nhu cầu thực tế là 2–3 field / quý. Nhược điểm còn lại nằm ở D1-3. |

---

### Giải pháp 2: Single Select Labels (cơ chế group labels)

**Mô tả**

Nhóm các labels đang có thành **một group**. Khi user gắn nhiều label id cho một PI, hệ thống **check** các label id vừa gắn có thuộc **cùng một group** hay không — nếu trùng group thì chặn / xử lý theo rule single-select (1 PI chỉ 1 label trong group).

**Ưu điểm (đã xác nhận)**

| # | Ưu điểm |
|---|---------|
| U2-1 | **Không phát sinh nhiều cột** về lâu dài — tận dụng label hiện có, chỉ cần nhóm label thành group. |
| U2-2 | **Tiết kiệm effort ECI** — bớt check thủ công toàn bộ label trong nhóm; hệ thống tự kiểm tra trùng group khi gắn. |
| U2-3 | **Governance rõ** — định nghĩa group label là contract chung cho PM/BA và ECI trước khi vận hành. |

**Nhược điểm (đã xác nhận)**

| # | Nhược điểm |
|---|------------|
| D2-1 | Hệ thống **không tự nhận biết** label nào thuộc group nào — phụ thuộc **ECI khai báo theo file** (import / cấu hình group). |
| D2-2 | Khi ECI gắn **bulk/massive PI**, user chọn tối đa **50.000 product item** một lần → hệ thống phải xử lý tương ứng **50.000 lần check** label trùng trong cùng group — rủi ro chậm / quá tải khi volume lớn. |
| D2-3 | Vẫn phải **convert tên label thành cột** khi xuất report — không bỏ được pain phía Product (P3). |

---

### Giải pháp 3: Custom Field (Dynamic field) trên product item

**Mô tả**

Bổ sung **cơ chế field động** trên product item. Khi ECI có nhu cầu và **Product duyệt** theo tiêu chí TC-1 / TC-2 → Dev / Data **tạo field mới** ở tầng lưu trữ PI, field xuất hiện ngay trên Product Management để ECI gắn value — không phải build từng field riêng như field cứng.

**Ưu điểm (đã xác nhận)**

| # | Ưu điểm |
|---|---------|
| U3-1 | **Linh động cao (C4)** — sau khi Product duyệt, field dùng được mà không đi quy trình define → dev → release từng field cứng. |
| U3-2 | **Theo kịp nhu cầu ECI & khách** — đáp ứng **2–3 field / quý** mà chi phí dev không cộng dồn theo từng field như Hard Field. |
| U3-3 | **Giảm effort QC (C1, C2)** — field enforce **1 PI = 1 value**; ECI lọc trực tiếp theo field (khoảng giá trị, PI chưa gắn) thay vì check toàn bộ label. |
| U3-4 | **Không phụ thuộc file khai báo group** như Single Select Labels — ECI không phải tự map label vào group bằng file import. |
| U3-5 | **Vẫn có governance (C3)** — field chỉ được tạo khi Product duyệt theo tiêu chí; không phải ai cũng tạo tùy ý. |
| U3-6 | **Bulk/massive PI phù hợp hơn GP2** — user chọn **nhiều PI cùng lúc** và gắn value cho field động; không vướng bước kiểm tra label trùng trong cùng group như Single Select Labels (GP2 phải check từng PI khi gắn label). |
| U3-7 | **Bỏ bước convert label → cột (C3)** — value field đã là cột đơn trị, đi thẳng xuống record doanh số tuần / tháng, extract data, Looker. |

**Nhược điểm (đã xác nhận)**

| # | Nhược điểm |
|---|------------|
| D3-1 | Dù là dynamic field, **bản chất vẫn lưu trữ như một field thông thường** phía dưới → cần **governance kỹ**; chỉ những field **đáp ứng đủ tiêu chí** đề ra mới được Product duyệt tạo. |
| D3-2 | **Kiểu text** vẫn có khả năng value **trùng / không thống nhất** (VD gõ khác cách cho cùng một ý nghĩa); **kiểu number** thì hệ thống vẫn **ép kiểu data** được. |

---

## Direction (chốt phương án)

### So sánh 3 phương án theo tiêu chí C1–C4

Thang đánh giá: ✅ Đáp ứng · ⚠️ Đáp ứng một phần / có điều kiện · ❌ Không đáp ứng.

| Tiêu chí | GP1 — Hard Field | GP2 — Single Select Labels | GP3 — Custom / Dynamic Field |
|----------|------------------|----------------------------|------------------------------|
| **C1 — Giảm effort QC labels** | ✅ Filter trực tiếp theo field | ✅ Hệ thống tự check trùng group | ✅ Filter trực tiếp + rule sẵn, không cần khai báo file group |
| **C2 — 1 PI = 1 value / group** | ✅ Ép kiểu chặt nhất | ⚠️ Có chặn trùng nhưng kiểu text vẫn có rủi ro | ⚠️ Number ép kiểu được; text vẫn có thể trùng |
| **C3 — Governance & data nhất quán** | ✅ Contract cố định từ define | ⚠️ Group label là contract chung, nhưng report vẫn phải convert label → cột | ⚠️ Phụ thuộc tiêu chí duyệt field phải đủ chặt |
| **C4 — Linh động (timeline ECI & khách)** | ❌ Mỗi field phải qua full cycle dev → release | ⚠️ Không dev từng field nhưng phụ thuộc ECI khai báo group theo file | ✅ Duyệt xong là field dùng được, đáp ứng 2–3 field / quý |
| **Bulk / massive PI (50.000)** | ✅ Gắn value theo field, không check trùng | ❌ Phải check trùng group từng PI → rủi ro chậm/quá tải | ✅ Gắn value cho nhiều PI cùng lúc, không vướng check trùng group |

### Kết luận — chốt **GP3: Custom / Dynamic Field**

**Lý do chọn:**
- Là phương án duy nhất đáp ứng **C4 (linh động)** — mở field theo nhu cầu mà không dev từng field.
- Xử lý **bulk/massive PI** (50.000) mà GP2 bị nghẽn do phải check trùng group từng PI.
- Bỏ được bước convert label → cột khi xuất report (P3).
- Vẫn đạt **C1** (giảm QC) và **C2/C3 ở mức chấp nhận được** nếu kiểm soát 2 điểm: (1) tiêu chí duyệt field đủ chặt (D3-1); (2) quy tắc nhận value theo kiểu Number / Text để hạn chế value sai kiểu (D3-2).

**Vì sao loại GP1 & GP2:**
- **GP1 (Hard Field):** governance & ép kiểu mạnh nhất nhưng **fail C4** — chi phí dev cộng dồn theo từng field, không đáp ứng khi cần field gấp.
- **GP2 (Single Select Labels):** tận dụng label sẵn có nhưng **nghẽn ở bulk 50.000 PI**, **phụ thuộc ECI khai báo group theo file** và vẫn phải convert label → cột khi xuất report.

**Điều kiện kèm theo khi triển khai GP3:** áp dụng **bộ tiêu chí duyệt field** (TC-1, TC-2) và **quy tắc nhận value Number / Text** (S5) để bù 2 nhược điểm D3-1, D3-2.

---

## Scope & Features

### Feature (theo PRD-07 S7)

| Feature ID | Feature | Priority | Phase |
|---|---|---|---|
| 07-F01 | Dynamic Field on Product Management & Sync | P0 | Phase 0 |
| 07-F02 | Label Migration & Downstream | P0 | Phase 1 |

> Ranh giới FRD chia theo team sở hữu module (chốt 18/09/2026): team Product Management làm cả Report Synchronization → 07-F01; team Data làm cả migration và pipeline extract data / BigQuery / Looker → 07-F02.

### IN

| # | Hạng mục | Ghi chú | Feature |
|---|----------|---------|---|
| S1 | **Xem & lọc field trên Product Management** | Dynamic field là cột bật / tắt được trong danh sách cột (mặc định ẩn). Lọc PI theo field: khoảng min–max với Number, chứa chuỗi với Text, hoặc chỉ PI chưa gắn value. | 07-F01 |
| S2 | **Gắn value từng PI** | Trong Edit Mode, gắn / sửa / gỡ value ngay trên bảng. Value sai kiểu hoặc ngoài giới hạn thì không lưu. | 07-F01 |
| S3 | **Gắn / gỡ hàng loạt** | Chọn nhiều PI, hoặc toàn bộ PI khớp bộ lọc khi tổng ≤ **50.000 PI**.<br>Gắn 1 value cho 1 field — ghi đè value cũ.<br>Gỡ value của 1 hoặc nhiều field, xem trước số PI thật sự mất value.<br>Lượt từ **1.000 PI** trở lên chạy nền, theo dõi ở ô Progress trên header. | 07-F01 |
| S4 | **Bộ tiêu chí duyệt field (governance)** | Field chỉ được tạo khi đáp ứng đủ **TC-1, TC-2** — xem mục [Tiêu chí duyệt mở dynamic field](#tiêu-chí-duyệt-mở-dynamic-field-đã-xác-nhận). Quy trình ticket 4 bước ở CR-3, không có màn hình. | Quy trình |
| S5 | **Quy tắc nhận value Number / Text** | **Number:** số từ **0 đến 1.000.000**, value `0` hợp lệ và khác trống.<br>Tối đa **2 chữ số thập phân**; nhập quá thì không nhận, không làm tròn.<br>Dấu chấm là dấu thập phân duy nhất; value có **dấu phẩy** ở bất kỳ vị trí nào thì không nhận.<br>Hiển thị đúng như lưu, không chèn dấu phân cách hàng nghìn.<br>**Text:** chỉ nhận ký tự trong **danh sách cho phép** (chữ cái mọi hệ chữ, chữ số, khoảng trắng, `.` `,` `-` `_`), trim khoảng trắng đầu / cuối, **không nhận value dạng số** (định nghĩa ở PRD-07 S6). | 07-F01 |
| S6 | **Tích hợp extract data / Looker** | Extraction của khách hàng **Nestle**, **Danone** và Looker của khách hàng **Enfa** lấy value dynamic field trực tiếp, không convert label. | 07-F02 |
| S7 | **Chi tiết dynamic field của một PI** | Value hiện tại, snapshot value theo tuần, lịch sử thao tác (thời điểm · người · gắn / gỡ · field · value). | 07-F01 |
| S8 | **Sync Only Dynamic Fields** | Sync Mode thứ 3 trên Report Synchronization — chỉ cập nhật value dynamic field xuống PIW / PIM, không đổi mapping và labels, **có áp Restricted Industries**. Lọc được danh sách sync request theo Sync Mode này. | 07-F01 |
| S9 | **Label Migration** | Migrate label của các nhóm thuộc tính go-live (tổng > 1.000 label, riêng Pack Size ~900) sang value dynamic field tương ứng. Giữ label cũ **1 tuần** để ECI đối chiếu; đúng thì xóa label. | 07-F02 |
| S10 | **Phân quyền** | Dùng lại 2 quyền đang có, không định nghĩa quyền mới — xem CR-4. | 07-F01 |

### OUT (không làm lần này)

| # | Hạng mục | Lý do |
|---|----------|-------|
| O1 | **Màn hình self-service tạo / sửa định nghĩa / xóa dynamic field** | Với 2–3 field / quý, Dev / Data tạo ở tầng dữ liệu là đủ đáp ứng. Cân nhắc lại khi nhu cầu mở field tăng. |
| O2 | Giới hạn min–max riêng cho từng field Number | Mọi field Number dùng chung khoảng 0 – 1.000.000. |
| O3 | Thao tác hàng loạt trên > 50.000 PI một lượt | User thu hẹp bộ lọc. |
| O4 | Sắp xếp danh sách PI theo dynamic field | Không nằm trong scope PRD-07. |
| O5 | Xem snapshot theo tháng trên màn chi tiết PI | Chỉ hiện snapshot tuần. |
| O6 | Data Set khác `By Specific Product Id` cho Sync Mode mới | Giữ cách chọn PI như Report Synchronization hiện tại. |
| O7 | Extraction / Looker của khách hàng ngoài Nestle, Danone, Enfa | Phase 1 chỉ phục vụ 3 khách hàng này. |
| O8 | Dynamic field cho thuộc tính **đa trị** | Vẫn dùng label (TC-2). |
| O9 | Field chỉ có nghĩa với **một ngành hàng / một khách hàng** | Không đạt TC-1. |
| O10 | Thay label cho mọi nhóm label hiện có | Chỉ nhóm thuộc tính đạt TC-1 / TC-2 mới chuyển. |
| O11 | Lưu và hiển thị **đơn vị đo** của value | Đơn vị do ECI quy ước theo từng field. |
| O12 | Chặn gắn trùng label cùng nhóm tại lúc ghi | Nhóm label chưa chuyển sang field vẫn QC bằng 03-F01 Label Validation. |

### Field go-live đợt đầu

- `Pack Size`, `Base Size`, `Bundle` (Number) · `Pack Type` (Text).
- Pack Size (~900 label) vẫn là nhóm pain lớn nhất của ECI. Tổng label của các nhóm go-live > 1.000.

### Phase

Chia **2 phase**, cùng trong **Q4/2026**, chưa chốt ngày.

| Phase | Feature | Scope / Constraint | Timeline | Mục tiêu (Success / Risk) |
|-------|---------|--------------------|----------|---------------------------|
| **Phase 0 — Field dùng được + Sync** | 07-F01 | S1, S2, S3, S4, S5, S7, S8, S10 · CR-1 → CR-5, CR-7 | Q4/2026 — chưa chốt ngày | 4 field go-live gắn và lọc được từng PI và hàng loạt; value đồng bộ xuống PIW / PIM, có áp Restricted Industries; quy trình duyệt TC-1 / TC-2 chạy thật → **SC-1, SC-2, SC-3**. Xử lý **RISK-1, RISK-2, RISK-4**. |
| **Phase 1 — Label Migration + Downstream** | 07-F02 | S6, S9 · CR-6 | Release ngay sau Phase 0, trong Q4/2026 | Label các nhóm go-live migrate sang value field, 1 tuần đối chiếu rồi xóa label; extraction Nestle, Danone và Looker Enfa lấy value field → **SC-4, SC-5**. Xử lý **RISK-3**. |

**Lý do chia:**
- Tách "field dùng được" khỏi migration và downstream → validate cơ chế dynamic field + bộ tiêu chí duyệt **trước khi** migrate > 1.000 label và đổi pipeline report.
- Sync (Sync Mode thứ 3, nằm trong 07-F01) **bắt buộc ở Phase 0**: thiếu sync thì value field không xuống record doanh số tuần / tháng, ECI phải chuyển tay > 1.000 label.
- Migration đi **sau**: chỉ migrate khi cơ chế gắn value + đối chiếu mapping (RISK-3) đã ổn ở Phase 0.
- Không tách single/bulk thành 2 phase: ECI làm theo lô, chỉ single thì chưa giải pain → gộp single + bulk vào Phase 0.

---

## Tiêu chí duyệt mở dynamic field (đã xác nhận)

Product chỉ duyệt tạo field mới khi request **đáp ứng đủ** 2 tiêu chí sau. Mục đích: field tạo ra phải dùng chung được, nhất quán — không phình danh mục field theo từng ngành hàng / khách riêng lẻ.

| # | Tiêu chí | Diễn giải (business) |
|---|----------|----------------------|
| TC-1 | **Field dùng chung cho mọi khách hàng** | Chỉ duyệt field **quy ước sử dụng chung** — bất kể khách nào mua data đều có thể dùng field này. **Không duyệt** field chỉ có ý nghĩa ở một ngành hàng / category (VD: field A chỉ hiện khi filter category A, filter category B thì không có field → không duyệt). |
| TC-2 | **Mỗi sản phẩm chỉ một giá trị** | Field phải biểu diễn thuộc tính mà **một product item chỉ có đúng một giá trị** (VD: pack size, size tã/bỉm). Không dùng dynamic field cho thuộc tính một sản phẩm có thể gắn nhiều giá trị cùng lúc. |

---

## Constraints & Risks

### Ràng buộc (Constraints)

| # | Nhóm | Ràng buộc |
|---|------|-----------|
| CR-1 | Tech / Storage | Value dynamic field lưu trên **Product Item** (Solr). Mỗi PI giữ tối đa **1 value / field**; gỡ value = trả field về trống. Field mới mở thì trống trên mọi PI cho tới khi ECI gắn hoặc migrate.<br>Sync ghi **snapshot** xuống PIW / PIM (`product_item_weekly`, `product_item_monthly`) để giữ lịch sử theo tuần / tháng.<br>Number chỉ lưu con số, không lưu đơn vị.<br>Mỗi lần value **thực sự đổi** ghi 1 dòng lịch sử: thời điểm · người thao tác · gắn / gỡ · field · value (gỡ lưu `null`). |
| CR-2 | Tạo field | Chưa có UI self-service (O1) → **mỗi field mới do Dev / Data tạo ở tầng lưu trữ PI**. Field-ready: Dev mở field ở database **< 2 giờ làm việc** sau khi Product duyệt (PRD-07 S11 #15). |
| CR-3 | Quy trình duyệt (4 bước) | (1) ECI gửi request qua **ticket**.<br>(2) Product **verify theo TC-1 / TC-2**; không đạt → dừng, báo requestor.<br>(3) Dev / Data tạo field.<br>(4) Field xuất hiện trên Product Management.<br>Duyệt là quy trình ticket ngoài hệ thống — không có quyền trên UI. |
| CR-4 | Phân quyền (tái dùng quyền sẵn có, **không define mới**) | (1) `Can view product item management`: xem cột dynamic field, lọc, xem value và chi tiết PI.<br>(2) `Can view product item management` + `Can edit product item`: vào Edit Mode, gắn / sửa / gỡ value từng PI và hàng loạt.<br>Thiếu (2) thì màn hình chỉ xem, nút Edit Mode bị disable.<br>Quyền tạo sync request trên Report Synchronization giữ nguyên. |
| CR-5 | Sync | Thêm Sync Mode thứ 3 `Sync Only Dynamic Fields` cạnh `Sync All Fields` / `Sync Only Labels`.<br>Mode này không đổi industry, model, brand, product line và labels của record.<br>Áp cổng lock Restricted Industries của 02-F01: record thuộc industry lock ở period đã chốt giữ nguyên. |
| CR-6 | Data / Migration | Label của các nhóm go-live (> 1.000 label, riêng Pack Size ~900) migrate sang value field tương ứng.<br>Label cũ giữ nguyên **1 tuần** để ECI đối chiếu, rồi mới xóa.<br>Phát hiện sai mapping → **xóa toàn bộ value của field đó** rồi migrate lại. |
| CR-7 | Thao tác hàng loạt | Trần **50.000 PI / lượt**, theo trần chọn PI hàng loạt hiện có của Product Management.<br>Lượt từ **1.000 PI** trở lên chạy nền, không khóa màn hình (đúng 1.000 PI cũng chạy nền); dưới 1.000 PI ghi ngay.<br>Tập PI chốt tại lúc user bấm xác nhận — đổi bộ lọc hay bỏ chọn sau đó không đổi lượt đang chạy.<br>Số PI mất value ở popup gỡ hàng loạt tính tại lúc mở popup, trên toàn bộ phạm vi đã chọn. |
| CR-8 | Dependency | Product Management (cột, bộ lọc, 2 thao tác hàng loạt, chi tiết PI, ô Progress sẵn có).<br>Report Synchronization và cổng lock của 02-F01.<br>Dev / Data Team — tạo field cho từng request đã duyệt.<br>Pipeline extraction Nestle, Danone và Looker Enfa; value field lên Looker Enfa đi qua BigQuery (07-F02).<br>03-F01 Label Validation — tiếp tục QC các nhóm label chưa chuyển sang field. |

### Rủi ro & Edge case (Risks)

| # | Risk | Ưu tiên design | Hướng giảm thiểu |
|---|------|----------------|------------------|
| RISK-1 | **Governance lỏng → phình field** theo từng khách / ngành hàng (D3-1) | 🔴 Cao | Siết **TC-1** (dùng chung mọi khách) + **TC-2** (1 PI = 1 value); Product gác cổng ở bước (2) của CR-3. |
| RISK-2 | **Kiểu text trùng / không nhất quán** (D3-2) | 🔴 Cao | 3 / 4 field go-live là **Number** (ép kiểu). Field Text chỉ nhận ký tự trong danh sách cho phép, trim đầu / cuối và không nhận value dạng số (S5).<br>Rủi ro gõ khác cách cho cùng một nghĩa **vẫn còn** — PRD-07 chọn nhập tay có siết bộ ký tự thay vì danh sách value cố định (S11 #4). |
| RISK-3 | Migrate > 1.000 label **sai mapping** → sai export / Looker | 🟡 Trung bình | Giữ label cũ 1 tuần để ECI đối chiếu trước khi xóa; sai mapping thì xóa toàn bộ value của field rồi migrate lại (CR-6). |
| RISK-4 | **Bulk 50.000 PI** quá tải khi gán value | 🟡 Trung bình | Trần 50.000 PI / lượt; từ 1.000 PI chạy nền, user theo dõi ở ô Progress (CR-7). |

## Success Criteria

| # | Persona | Metric | Baseline (hiện tại) | Target (sau ship) |
|---|---------|--------|---------------------|-------------------|
| SC-1 | ECI Data | Effort QC các nhóm thuộc tính đã chuyển sang field | ~nửa ngày / nhóm, check toàn bộ label, sửa tay vẫn sót | **≤ 1 giờ cho toàn bộ các nhóm** + verify **100%** PI bằng lọc theo field |
| SC-2 | ECI Data | Số PI mang > 1 value trên cùng một dynamic field | Không kiểm soát, lỗi im lặng | **0** — ràng buộc nằm ở cấu trúc field |
| SC-3 | Product | Duyệt và mở field mới | Full cycle dev (GP1) cho từng field | Product xét duyệt ticket **< 2 giờ làm việc** · Dev mở field ở database **< 2 giờ làm việc** sau khi duyệt · đáp ứng **2–3 field / quý** (PRD-07 S5, S11 #15) |
| SC-4 | PM / BA (Product — P&R) | PI lỗi convert và thời gian truy lỗi mỗi đợt xuất report, trên nhóm đã chuyển sang field | ~200 PI lỗi / category / đợt, truy lỗi 1–2 giờ / đợt | **0 PI lỗi**, **0 giờ** truy lỗi — đo từ đợt extraction Nestle, Danone và Looker Enfa đầu tiên sau Phase 1 |
| SC-5 | ECI Data / Product | Label Migration các nhóm go-live | > 1.000 label (Pack Size ~900) | **100%** đúng mapping, xác nhận trong **1 tuần** đối chiếu trước khi xóa label |

---

## Open Questions

| # | Câu hỏi | Ghi chú |
|---|---------|---------|
| OQ-1 | ~~So sánh 3 giải pháp theo C1–C4 và chốt hướng nào?~~ | ✅ Đã chốt GP3 |
| OQ-2 | ~~Nhóm label nào áp dụng trước (P0)?~~ | ✅ 4 field go-live: Pack Size, Base Size, Bundle, Pack Type (PRD-07 S11 #3) |
| OQ-3 | ~~Hành vi mong muốn khi user cố gắn label thứ 2 cùng group: block, warn + replace, hay queue QC?~~ | ✅ Đóng. Dynamic field giữ 1 value / field; gắn value mới ghi đè value cũ. Nhóm label chưa chuyển sang field **không chặn tại lúc ghi**, QC bằng 03-F01 (PRD-07 S5 Non-Goals) |
| OQ-4 | ~~Bulk mapping hiện tại hoạt động thế nào và failure mode nào hay gặp nhất?~~ | ✅ Đóng. PRD-07 không phân tích failure mode bulk mapping hiện tại; chốt thay bằng trần 50.000 PI / lượt và chạy nền từ 1.000 PI (CR-7) |
| OQ-5 | ~~Extract / Looker bị ảnh hưởng cụ thể ở pipeline nào — cần metric baseline trước/sau?~~ | ✅ Extraction Nestle, Danone; Looker Enfa. Baseline ~200 PI lỗi / category / đợt, truy lỗi 1–2 giờ (SC-4) |

Câu hỏi phát sinh khi viết PRD: xem PRD-07 S11 #1–#14 — đã chốt toàn bộ.

---

## Exit criteria (brainstorm)

| # | Điều kiện | Trạng thái |
|---|-----------|------------|
| EC-1 | Problem rõ (persona + pain + lý do làm bây giờ) | ✅ |
| EC-2 | Direction chốt (1 hướng từ 2–3 options) | ✅ GP3 — Custom / Dynamic Field |
| EC-3 | Scope & ranh giới rõ (IN/OUT, P0/P1/P2) | ✅ IN S1–S10, OUT O1–O12, 4 field go-live, TC-1/TC-2, Phase 0 / Phase 1 trong Q4/2026 |
| EC-4 | Constraints không block | ✅ CR-1 → CR-8, RISK-1 → RISK-4. Field-ready đã chốt < 2 giờ làm việc (PRD-07 S11 #15) |

---

**Bước tiếp:** PRD-07 (record 0.9) đã chốt toàn bộ Open Question. Conversation mới viết FRD 07-F01 và 07-F02 (skill `yn-write-frd`), lấy **PRD-07** làm input chính; file này chỉ giữ lý do chọn GP3.

---

<a id="review-prd-07"></a>

# Phần 4 — Review PRD-07

> Nguồn: [working-specs/_review-PRD-07-dynamic-field-product-management.md](https://git.portal.younetmedia.com/YNM/product-ai-docs/-/blob/feature/dynamic-field/EcomHeat/specs/07-dynamic-field/working-specs/_review-PRD-07-dynamic-field-product-management.md)

# Review PRD-07 — Dynamic Field Product Management

> Ngày: 25/09/2026 · Người review: AI (skill `yn-write-prd`, checklist 12 điểm) · Đối tượng: [`PRD-07-dynamic-field-product-management.md`](#prd-07) bản 0.9
> **Vòng 2:** 09/10/2026, review bản 1.1 — xem mục 5
> Đối chiếu thêm: [brainstorm](#brainstorm) · FRD 07-F01 bản nháp cũ (đã xóa 05/10/2026, sinh lại sau khi PRD hoàn thiện) · [`_context/glossary/ecommerce.md`](https://git.portal.younetmedia.com/YNM/product-ai-docs/-/blob/feature/dynamic-field/_context/glossary/ecommerce.md)

---

## 1. Kết quả 12 điểm

| # | Điểm kiểm tra | Status | Ghi chú |
|---|---|---|---|
| 1 | Vision rõ ràng | ✅ | 2 đoạn, nêu rõ đổi label → field và hướng tới downstream |
| 2 | Problem Statement đủ | ✅ | Có số: ~900 label, ~200 PI lỗi / category, 1–2 giờ / đợt, nửa ngày / nhóm |
| 3 | Target Users đúng | ✅ | 2 persona, khớp brainstorm và PRD-03 |
| 4 | Value Proposition có metric | ✅ | Mỗi persona có số. Riêng "field-ready" còn TBD, xem điểm 11 |
| 5 | Goals đo được | ✅ | 5 goal đều có metric và target. Non-Goals tách khỏi Out of Scope |
| 6 | Scope IN / OUT rõ | ✅ | Không overlap. Lưu ý nhỏ: quy tắc nhận value Number / Text ở S6 chi tiết tới mức BR, nên nằm ở FRD. Không bắt buộc sửa |
| 7 | Feature List đúng format | ✅ | 07-F01, 07-F02 có Priority, mục tiêu mô tả hành vi |
| 8 | User Journey high-level | ✅ | Tách theo 2 persona. Bước 5 của ECI có "nhận thông báo khi xong" nhưng S6 chưa nêu thông báo — xem `P-03` |
| 9 | Constraints đủ | ✅ | Đủ 4 loại |
| 10 | Glossary ≥ 5 terms | ✅ | 13 term. PI / PIW / PIM / Restricted Industries khớp glossary chung |
| 11 | Open Questions tracked | ❌ | `[TBD - cần Dev review]` (thời gian field-ready) xuất hiện ở S4, S5, S9 nhưng S11 không có dòng nào. Header lại ghi "S11 đã chốt toàn bộ" — xem `P-01` |
| 12 | Không từ mơ hồ | ❌ | S6 Out of Scope: "là **đủ** đáp ứng", "cân nhắc lại khi nhu cầu mở field **tăng**" — không có số — xem `P-02` |

**Kết quả: 10/12 PASS.**

Hai điểm fail là lỗi trình bày, sửa nhanh. Phần đáng lo hơn là **4 lỗ hổng nghiệp vụ ở Phase 1** (mục 3). 12 điểm checklist không bắt được các lỗ hổng này, nhưng chúng quyết định 07-F02 có viết được hay không.

---

## 2. Sửa trình bày (không cần quyết định nghiệp vụ)

| ID | Vị trí | Vấn đề | Đề xuất sửa |
|---|---|---|---|
| `P-01` | S11, header | TBD field-ready không có dòng Open Question. Header ghi "S11 đã chốt toàn bộ" là sai | Thêm S11 #15: "Thời gian từ lúc duyệt đến lúc field dùng được?" · Owner Dev · Open. Header đổi thành "S11 còn 1 câu chờ Dev (#15), không chặn 07-F01" |
| `P-02` | S6 Out of Scope, dòng self-service | "đủ đáp ứng", "khi nhu cầu tăng" không có số | Viết: "Nhu cầu 2–3 field / quý thì Dev / Data tạo ở tầng dữ liệu. Cân nhắc màn hình self-service khi nhu cầu vượt **[số — PM chốt]** field / quý" |
| `P-03` | S6 gắn / gỡ hàng loạt · S8 bước 5 | S8 nói "nhận thông báo khi xong", S6 chỉ nói theo dõi ở ô Progress | Thêm vào S6 một ý: lượt chạy nền xong thì báo user qua ô Progress. Hoặc bỏ cụm "nhận thông báo" ở S8 nếu FRD không có thông báo riêng |

---

## 3. Quyết định nghiệp vụ chờ BA

Cả 4 mục đều thuộc Phase 1 (07-F02). Không chặn 07-F01, nhưng cần chốt trước khi viết 07-F02.

### `D-01` — PI đang gắn nhiều label cùng nhóm thì migrate ra value nào?

**Vấn đề:** Lý do có dynamic field chính là PI gắn > 1 label cùng nhóm (~200 PI lỗi / category / đợt). Khi migrate, những PI này có 2 value ứng viên, ví dụ label `Pack Size 20` và `Pack Size 1`. Field chỉ giữ 1 value. PRD chưa nói chọn value nào.

**Hậu quả nếu không chốt:** Team Data tự chọn một cách. Value sai đi thẳng xuống extraction Nestle / Danone và Looker Enfa. Metric "100% đúng mapping" (S5) không đo được, vì không có "đúng" để so.

| Hướng | Cách làm | Được | Mất |
|---|---|---|---|
| A | Để trống field, xuất danh sách PI xung đột cho ECI gắn tay trong tuần đối chiếu | Không đoán sai. ECI biết chính xác PI nào cần xử lý | ECI phải gắn tay, có thể vài trăm PI / category |
| B | Tự chọn theo quy tắc, ví dụ label gắn gần nhất | Không có PI trống | Có thể chọn sai mà không ai biết. Lỗi cũ bị giấu đi thay vì được sửa |
| C | Chặn migration nhóm đó cho tới khi ECI dọn hết PI xung đột bằng 03-F01 | Dữ liệu sạch trước khi migrate | Phase 1 phụ thuộc tiến độ dọn dữ liệu, dễ trễ Q4/2026 |

**Đề xuất AI:** hướng **A**. Thêm vào S9: "PI có > 1 label cùng nhóm → field để trống, đưa vào danh sách đối chiếu". Metric S5 tính 100% trên các PI chỉ có 1 label.

### `D-02` — Value ECI đã gắn tay ở Phase 0 bị migration ghi đè hoặc xóa?

**Vấn đề:** Phase 0 cho ECI gắn value 4 field trên Product Management **trước** khi migrate ở Phase 1. Có 2 chỗ va chạm:

1. PI đã có value gắn tay, đồng thời có label khác value đó. Migration ghi đè hay giữ?
2. S9 ghi "phát hiện sai mapping thì **xóa toàn bộ value của field đó** rồi migrate lại". Câu này sẽ xóa luôn value ECI gắn tay ở Phase 0 và trong tuần đối chiếu.

**Hậu quả nếu không chốt:** Công gắn tay của ECI bị mất khi migrate lại. Không ai biết vì lịch sử chỉ ghi "gỡ".

| Hướng | Cách làm | Được | Mất |
|---|---|---|---|
| A | Migration không ghi đè value đã có. PI có value khác label thì vào danh sách đối chiếu. Migrate lại chỉ xóa value **do migration ghi** | Giữ công của ECI. Lịch sử phân biệt được nguồn value | Cần đánh dấu nguồn value (người gắn = migration) |
| B | Migration luôn ghi đè theo label | Đơn giản | Mất value gắn tay. Label có thể là cái sai |
| C | Khóa gắn tay 4 field go-live cho tới hết Phase 1 | Không va chạm | Phase 0 không dùng được cho 4 field chính, mất ý nghĩa Phase 0 |

**Đề xuất AI:** hướng **A**. Sửa câu S9 "xóa toàn bộ value của field đó" thành "xóa value do migration ghi của field đó".

### `D-03` — Report các period cũ lấy thuộc tính từ đâu sau khi xóa label?

**Vấn đề:** Downstream (Nestle, Danone, Looker Enfa) đọc value field từ record PIW / PIM. Record các period trước khi có field chưa có snapshot value. Muốn có thì phải sync lại bằng `Sync Only Dynamic Fields`. Nhưng mode này **có áp Restricted Industries** (S11 #5), nên record của industry lock ở period đã chốt sẽ bị bỏ qua. Sau 1 tuần, label cũng bị xóa.

**Hậu quả nếu không chốt:** Report nhiều period (S2 nêu lỗi "rải rác ở nhiều period") có cột Pack Size **trống** ở mọi period đã chốt của industry lock. Metric "0 PI lỗi convert" đạt về hình thức, nhưng cột thuộc tính mất dữ liệu lịch sử.

| Hướng | Cách làm | Được | Mất |
|---|---|---|---|
| A | 07-F02 có một lần ghi value field vào record lịch sử, không qua cổng lock. Lý do: chỉ ghi thêm thuộc tính, không đổi GMV / Sold đã verify | Report mọi period có cột thuộc tính | Ngoại lệ với luật lock. Cần PM xác nhận không trái mục đích lock |
| B | Period cũ đọc label snapshot trên record, period mới đọc field | Không đụng luật lock | Downstream vẫn phải convert label cho period cũ, trái Goal "bỏ bước convert" |
| C | Chấp nhận period cũ để trống | Không làm thêm | Report lịch sử mất thuộc tính. Khách hàng có thể thấy thiếu dữ liệu |

**Đề xuất AI:** hướng **A**. Ghi vào S6 Phase 1 và S9: phạm vi period được ghi value, và quan hệ với luật lock.

### `D-04` — Tên label không đổi được thành số thì sao? Ai giữ bảng mapping?

**Vấn đề:** Pack Size, Base Size, Bundle là field Number, không lưu đơn vị. Tên label có thể có đơn vị khác nhau, ví dụ `Base Size 1.5kg` và `Base Size 1500g`, hoặc không chứa số rõ ràng. PRD nói ECI đối chiếu 100% mapping, nhưng chưa nói:

- Ai lập bảng label → value, ai duyệt trước khi chạy.
- Label không quy được về số theo đơn vị ECI quy ước thì xử lý thế nào.

**Hậu quả nếu không chốt:** `1.5` và `1500` cùng nằm trong field Base Size. Lọc theo khoảng min–max ra kết quả sai.

| Hướng | Cách làm | Được | Mất |
|---|---|---|---|
| A | Team Data lập bảng mapping, ECI duyệt bảng **trước** khi migrate. Label không quy được → không migrate, vào danh sách đối chiếu | Sai mapping bị chặn trước khi ghi. Giảm lần phải migrate lại | Thêm 1 bước duyệt trước Phase 1 |
| B | Migrate theo quy tắc tự động, chỉ đối chiếu sau khi ghi | Nhanh hơn | Sai hàng loạt thì phải xóa và migrate lại cả field |

**Đề xuất AI:** hướng **A**. Thêm vào S6 Phase 1: đơn vị chuẩn của từng field Number go-live, và bước ECI duyệt bảng mapping.

---

## 4. Open Actions

| ID | Việc | Owner | Trạng thái |
|---|---|---|---|
| `P-01` | Thêm S11 #15 field-ready, sửa header | BA | Đã sửa 05/10/2026 — 2 chặng, mỗi chặng < 2 giờ làm việc (Product duyệt · Dev mở field) |
| `P-02` | Bỏ từ mơ hồ ở S6 Out of Scope, PM chốt ngưỡng số field / quý | BA / PM | Đã sửa 05/10/2026 — ngưỡng vượt 3 field / tháng |
| `P-03` | Thống nhất "thông báo khi xong" giữa S6 và S8 | BA | Đã sửa 05/10/2026 — toast xanh lá / đỏ nhạt kèm số PI |
| `D-01` | PI nhiều label cùng nhóm khi migrate | BA | Đã sửa 05/10/2026 — hướng A: để trống, vào danh sách đối chiếu; metric S5 chỉ tính PI có 1 label |
| `D-02` | Value gắn tay Phase 0 và migration / migrate lại | BA | Đã sửa 05/10/2026 — hướng A: không ghi đè, ghi bằng tài khoản hệ thống riêng, migrate lại chỉ xóa value do migration ghi (S9, S11 #12) |
| `D-03` | Value field cho record period cũ và luật lock | BA / PM | Đã sửa 05/10/2026 — hướng A: ghi một lần, không qua cổng lock (S6, S9, S11 #17) |
| `D-04` | Bảng mapping label → số, đơn vị chuẩn | BA | Đã sửa 05/10/2026 — hướng A, bỏ đơn vị chuẩn: label có đơn vị / không phải số thuần → báo lỗi, vào danh sách đối chiếu, không quy đổi; ECI duyệt bảng mapping trước lần chạy đầu (S6, S11 #18) |

`P-01` → `P-03`, `D-01` → `D-04` đã xử lý đủ. 07-F01 và 07-F02 sinh từ PRD bản này.

---

## 5. Vòng 2 — review bản 1.1 (09/10/2026)

> Người review: AI (skill `yn-write-prd`, checklist 12 điểm). Đối chiếu thêm: [`eci-data-processing.md`](https://git.portal.younetmedia.com/YNM/product-ai-docs/-/blob/feature/dynamic-field/_context/products/ecomheat/eci-data-processing.md) mục Label và mục Sync · [`ecommerce.md`](https://git.portal.younetmedia.com/YNM/product-ai-docs/-/blob/feature/dynamic-field/_context/glossary/ecommerce.md) phần Restricted Industries · [`overview.md`](https://git.portal.younetmedia.com/YNM/product-ai-docs/-/blob/feature/dynamic-field/_context/products/ecomheat/overview.md) mục 4.

### 5.1 Kết quả 12 điểm

| # | Điểm kiểm tra | Status | Ghi chú |
|---|---|---|---|
| 1 | Vision rõ ràng | ✅ | |
| 2 | Problem Statement đủ | ✅ | |
| 3 | Target Users đúng | ✅ | Lưu ý nhỏ, xem `P-07` |
| 4 | Value Proposition có metric | ✅ | Metric migration ở S4 thiếu điều kiện như S5, xem `P-05` |
| 5 | Goals đo được | ✅ | Effort QC chưa nêu cách đo, xem `P-06` |
| 6 | Scope IN / OUT rõ | ✅ | |
| 7 | Feature List đúng format | ✅ | |
| 8 | User Journey high-level | ✅ | |
| 9 | Constraints đủ | ✅ | |
| 10 | Glossary ≥ 5 terms | ✅ | 13 term, đúng thứ tự alphabet, khớp glossary chung |
| 11 | Open Questions tracked | ✅ | S11 #1–#18 đều Resolved. Header đủ link Context, Prototype, FRD |
| 12 | Không từ mơ hồ | ✅ | |

**Kết quả: 12/12 PASS.** Checklist không bắt được 3 điểm nghiệp vụ ở mục 5.3:

- `D-06`, `D-07` chặn 07-F02.
- `D-05` cần PM xác nhận trước khi viết phần Sync của 07-F01.

### 5.2 Sửa trình bày (không cần quyết định nghiệp vụ)

| ID | Vị trí | Vấn đề | Đề xuất sửa |
|---|---|---|---|
| `P-04` | Header | `Version` ghi `1.1 Draft`, gộp 2 thông tin. Template tách dòng `Version` và `Status` | Tách thành `Version` = `1.1` và `Status` = `Draft` |
| `P-05` | S4, dòng ECI Data, metric migration | S4 ghi "100% đúng mapping". S5 giới hạn "trên các PI chỉ gắn 1 label của nhóm" | Thêm điều kiện của S5 vào S4 |
| `P-06` | S4, S5 — effort QC ≤ 1 giờ | Chưa nói đo bằng cách nào, đo lúc nào | Thêm cách đo, ví dụ: ECI ghi thời gian QC 4 field go-live ở kỳ QC đầu tiên sau Phase 0 |
| `P-07` | S3 | Overview EcomHeat ghi team P&R là team phát triển, không phải người dùng. PRD đưa Product — P&R làm persona | Thêm 1 câu: persona này dùng Product Management với vai trò quản trị thuộc tính. Hoặc cập nhật overview |

### 5.3 Quyết định nghiệp vụ chờ BA / PM

#### `D-05` — Vì sao `Sync Only Dynamic Fields` áp lock, còn `Sync Only Labels` thì không?

**Vấn đề:** Context EcomHeat ghi `Sync Only Labels` không bị Restricted Industries chặn "vì không đổi số". `Sync Only Dynamic Fields` cũng không đổi GMV / Sold, nhưng PRD chọn **có áp** lock (S11 #5). PRD chưa ghi lý do hai mode xử lý khác nhau.

**Hệ quả của lựa chọn hiện tại:**

- Sau khi kỳ đã chốt, ECI sửa một value sai (ví dụ Pack Size của 1 PI) thì value mới **không xuống** record kỳ đó của industry lock. Extraction Nestle, Danone và Looker Enfa đọc kỳ đó vẫn ra value cũ. Cùng tình huống với label thì sửa được.
- Phase 1 phải mở ngoại lệ một lần để ghi lịch sử (S11 #17), chính vì lock này.

| Hướng | Cách làm | Được | Mất |
|---|---|---|---|
| A | Giữ áp lock. Ghi rõ lý do vào S9, ví dụ: thuộc tính đã giao khách ở kỳ chốt thì không đổi nữa | Số và thuộc tính đã giao khách đứng yên | Không sửa được value sai ở kỳ đã chốt. Khác cách label đang chạy |
| B | Không áp lock, giống `Sync Only Labels` | Sửa value sai xuống được mọi kỳ. Bỏ được ngoại lệ ở Phase 1 | Thuộc tính trong report kỳ đã giao có thể đổi sau khi giao |

**Đề xuất AI:** PM xác nhận lại. Nếu giữ hướng A thì ghi lý do và hệ quả vào S9, để Dev, QC và ECI không hiểu nhầm là lỗi.

#### `D-06` — Ghi lịch sử ở Phase 1: value lấy từ đâu, cho những kỳ nào?

**Vấn đề:** S6 Phase 1 ghi value field "một lần vào record PIW / PIM của các period cũ", "chỉ các period mà extraction … có lấy". PRD chưa nói:

1. Value ghi vào record kỳ cũ lấy từ **value hiện tại trên PI**, hay từ **label lưu trên chính record kỳ đó**. Record PIW / PIM có lưu label của PI tại lúc tính.
2. Cụ thể từ kỳ nào tới kỳ nào.

**Ví dụ hậu quả:** một PI đổi quy cách giữa chừng. Tháng 3 PI mang label `Pack Size 24`, tháng 6 ECI sửa thành `Pack Size 48`. Nếu lấy value hiện tại thì mọi kỳ cũ đều ghi 48, kể cả tháng 3. Report lịch sử khác report đã giao khách.

| Hướng | Cách làm | Được | Mất |
|---|---|---|---|
| A | Mỗi record kỳ cũ lấy value từ label lưu trên chính record đó, qua cùng bảng mapping | Lịch sử đúng với lúc tính, khớp report đã giao | Phải áp mapping trên label của từng record. Record có > 1 label cùng nhóm cũng để trống |
| B | Lấy value hiện tại trên PI cho mọi kỳ | Đơn giản | Viết lại lịch sử bằng giá trị hôm nay |

**Đề xuất AI:** hướng **A**. Ghi rõ kỳ bắt đầu, ví dụ kỳ sớm nhất mà 3 khách hàng đang lấy.

#### `D-07` — Xóa label 4 nhóm sau 1 tuần: còn nơi nào đang dùng label đó?

**Vấn đề:** S6 Phase 1 xóa label sau 1 tuần đối chiếu. PRD chỉ chuyển downstream của Nestle, Danone và Looker Enfa; extraction và Looker của khách khác nằm ở Out of Scope. Context EcomHeat cho thấy label còn được dùng ở:

- Báo cáo chuyên sâu theo yêu cầu khách, vốn là mục đích của label.
- Điều kiện Auto-Labeling. Label nằm trong điều kiện tự gắn thì **phải gỡ khỏi điều kiện trước mới xóa được**.
- Request kiểm tra label của 03-F01. Prefix không còn khớp label nào thì request bị chặn chạy.

**Hậu quả nếu không rà:** xóa label xong, report của khách ngoài 3 khách trên mất cột thuộc tính. Bước xóa cũng có thể bị chặn ngay lúc chạy vì label còn nằm trong Auto-Labeling.

| Hướng | Cách làm | Được | Mất |
|---|---|---|---|
| A | Thêm bước trước khi xóa: rà mọi nơi đang dùng label 4 nhóm. Nơi nào chưa chuyển sang field thì giữ label tới khi chuyển xong | Không làm gãy report khác | Label có thể sống lâu hơn 1 tuần |
| B | Xóa đúng hạn 1 tuần, chấp nhận nơi khác mất label | Đúng timeline | Rủi ro mất dữ liệu ở report ngoài phạm vi |

**Đề xuất AI:** hướng **A**. Thêm vào S6 Phase 1 điều kiện để xóa label: đã gỡ khỏi Auto-Labeling và request 03-F01, không còn report nào ngoài 3 khách trên đọc label đó.

### 5.4 Open Actions vòng 2

| ID | Việc | Owner | Trạng thái |
|---|---|---|---|
| `P-04` | Tách `Version` / `Status` ở header | BA | Đã sửa 11/10/2026 — header tách `Version` = `1.2`, `Status` = `Draft` |
| `P-05` | Đồng bộ điều kiện metric migration giữa S4 và S5 | BA | Đã sửa 11/10/2026 — S4 thêm điều kiện "chỉ gắn 1 label" |
| `P-06` | Thêm cách đo effort QC | BA | Đã sửa 11/10/2026 — S5: ECI ghi thời gian QC 4 field go-live ở kỳ QC đầu tiên sau Phase 1 |
| `P-07` | Làm rõ persona Product — P&R | BA | Đã sửa 11/10/2026 — S3 thêm 1 câu: người dùng Product Management với vai trò quản trị thuộc tính |
| `D-05` | Lock với `Sync Only Dynamic Fields` | PM | Đã chốt 10/10/2026 — hướng A, giữ lock. Lý do: value field đi theo title, mỗi snapshot chỉ giữ 1 value nên business cần khóa; label dùng chung nhiều mục đích nên không khóa. Cần sync lại thì mở lock industry (S9, S11 #5) |
| `D-06` | Nguồn value và phạm vi kỳ khi ghi lịch sử ở Phase 1 | BA / PM | Đã chốt 10/10/2026 — khác cả 2 hướng: bỏ bước ghi lịch sử. Migration chỉ ghi value vào PI từ label trên PI; PIW / PIM period cũ để trống, ECI quyết định sync. Downstream đọc value field trên PI; data quá khứ vẫn convert label. Thay S11 #17 bằng #19, #20 |
| `D-07` | Điều kiện trước khi xóa label | BA | Đã chốt 10–11/10/2026 — report không ảnh hưởng vì label trên PIW / PIM giữ nguyên; request 03-F01 hết label thì ECI xóa (S11 #21). Label trong điều kiện Auto-Labeling: ECI gỡ trước khi xóa, bắt buộc; hiện 4 nhóm go-live không nằm trong điều kiện nào (S11 #22) |

`P-04` → `P-07`, `D-05` → `D-07` đã xử lý đủ trong PRD bản 1.2.

**Ngoài PRD:** khi 07-F01 phát hành, cập nhật `_context/glossary/ecommerce.md` (Restricted Industries, Report Synchronization) và `_context/products/ecomheat/eci-data-processing.md` (Sync Mode) cho Sync Mode thứ 3.

---

<a id="review-frd-07-f01"></a>

# Phần 5 — Review FRD 07-F01

> Nguồn: [working-specs/_review-07-F01-dynamic-field-product-management.md](https://git.portal.younetmedia.com/YNM/product-ai-docs/-/blob/feature/dynamic-field/EcomHeat/specs/07-dynamic-field/working-specs/_review-07-F01-dynamic-field-product-management.md)

# Review FRD 07-F01 — Dynamic Field on Product Management & Sync

> Vòng mới nhất: **01/12/2026** (vòng 6, FRD 1.6 → 1.7) · Người review: AI (skill `yn-write-frd`, checklist 10 điểm) · Đối tượng: [`07-F01-dynamic-field-product-management.md`](#frd-07-f01) bản 1.0 — `Ready for Review`, commit `d07f8db8`. Vòng 2 chạy trên bản 0.6, commit `7ab809eb`
> Loại review vòng 2: **full** — máy review không có review log của vòng 1 (`_review-log-07-F01.md` bị gitignore). Từ commit `a351953e` (14/10/2026) tới nay FRD chỉ đổi số 05 → 06. Mốc so sánh cho lần sau: commit `7bd69564`.
> Đối chiếu: [PRD-07](#prd-07) 1.4 · [02-F01](https://git.portal.younetmedia.com/YNM/product-ai-docs/-/blob/feature/dynamic-field/EcomHeat/specs/02-lock-industry-sync/02-F01-exclude-locked-industries-sync.md) · prototype [`dynamic-field-product-management.html`](https://git.portal.younetmedia.com/YNM/product-ai-docs/-/blob/feature/dynamic-field/EcomHeat/prototype/07-dynamic-field/dynamic-field-product-management.html) · 13 ảnh `_assets/` · [`ux-standards.md`](https://git.portal.younetmedia.com/YNM/product-ai-docs/-/blob/feature/dynamic-field/_context/ux-standards.md) · [`eci-data-processing.md`](https://git.portal.younetmedia.com/YNM/product-ai-docs/-/blob/feature/dynamic-field/_context/products/ecomheat/eci-data-processing.md) · [`ecommerce.md`](https://git.portal.younetmedia.com/YNM/product-ai-docs/-/blob/feature/dynamic-field/_context/glossary/ecommerce.md) · [brainstorm](#brainstorm) · [cross-review](#cross-review)
> Mục đã đóng ở vòng 1 (`P-01` → `P-03`, `D-01` → `D-07`) và backlog `B-01` → `B-08` không nêu lại. ID vòng 2 đánh số tiếp.
> Vòng 3 (16/10/2026, incremental): kiểm phần sửa `P-04` → `P-06`, nay ở FRD 0.7.
> Vòng 4 (19/10/2026, incremental): mốc `0d857f6f` → `3780910a` — FRD 0.8, 0.9, PRD-07 1.5.
> Vòng 5 (21/10/2026, incremental): mốc `4444ecac` → `d07f8db8` — FRD 1.0 sửa theo QC review v3 lần #1, PRD-07 1.6. Bản sửa của vòng này commit ở FRD 1.1 (21/10/2026) — mốc so sánh cho lần sau là commit FRD 1.1.

Mức: 🔴 Blocker · 🟡 Warning · 🔵 Info. Tiêu chí chỉ CẦN SỬA khi có ≥ 1 finding 🔴 / 🟡.

---

## Vòng 6 — 01/12/2026 (incremental)

> Mốc so sánh: `97af40b7` (FRD 1.1) → `5a6e3cca` (FRD Draft 1.6). Phần đổi: 1.2 Number không giới hạn số lẻ · 1.3 tên hiển thị Segmentation · 1.4 trần sync 5.000 · 1.5 chỉnh UX · 1.6 sửa theo review MR (tooltip `ⓘ` từng Sync Mode, `sync.modeNoteTip`, nhãn `Set` / `Cleared` / `—`, bỏ chữ "field" khỏi chuỗi hiển thị, US-06-AC-11).
> Quét theo họ lỗi (tên cũ, trần 1.000, giới hạn số lẻ, key cũ, `set_field` hiện ra UI) trên FRD + prototype: không còn chỗ sót.

| # | Tiêu chí | Kết quả |
|---|---|---|
| 1–9 | | PASS |
| 10 | Consistency | CẦN SỬA → PASS sau FRD 1.7 |

- **F-01** 🟡 — Tooltip `ⓘ` của `Sync Only Segmentation` khi không nạp được danh sách field: luật chỉ ở cột ngữ cảnh S5.2 `sync.modeDynamicTip`, EC-08 không nêu, không AC kiểm. BA chọn giữ luật, ghi vào EC-08 + AC. **Đã sửa** FRD 1.7: EC-08, BR-04 (5 chỗ), US-01-AC-08 thêm dòng `Examples`, US-08-AC-03.
- **F-02** 🔵 — SPEC-INDEX dòng 07-F01 còn "Draft 1.3 · 66 message key · 76 AC". **Đã sửa**: 70 key · 77 AC.
- Ghi chú ngoài tiêu chí đã xử lý theo BA: S8 khai báo phần UI Report Synchronization và ô `Progress` đang chạy bị đổi; `eci-data-processing.md` mục 6 ghi `Sync Only Segmentation` áp lock. Backlog `B-06` (`job.empty` EN / VN khác nghĩa) đóng từ 1.6.

**Kết quả: 9/10 → 10/10** (incremental phần sửa FRD 1.7). BA confirm đổi Status `Ready for Review` sau cross-review lần 4.

## Vòng 5 — 21/10/2026 (incremental)

> Mốc so sánh: `4444ecac` (vòng 4) → `d07f8db8`. Giữa hai mốc có 4 commit: cross-review lần 2 (`c6c0f8ec`, chỉ đổi Status), đổi số 06 → 07 (`2ef66354`, chỉ đổi số), FRD 1.0 theo QC review v3 lần #1 (`45d6e0dd`), US-04-AC-10 chỉ áp cho phạm vi tick từng PI (`d07f8db8`).
> Phần đổi: bảng *Kiểu field & quy tắc nhận value* (trần 255 ký tự, thứ tự kiểm lỗi), BR-03, BR-06, BR-10, BR-16, BR-17, EC-01, EC-02, EC-05, EC-16, S4 trần treo, S5.1, S5.2 (3 key mới), US-01-AC-09, US-02-AC-01, US-03-AC-01 / -06 / -11, US-04-AC-10, US-05-AC-05, US-07-AC-07 / -14, S8 *Failure impact*.
> Phần xét thêm do bị ảnh hưởng theo: Field table nhóm 4 / 6, US-03-AC-04, US-07-AC-08 / -09 / -11, S5.3, mục *Loading / Empty / Error* của `ux-standards.md`, prototype, PRD-07 1.6, SPEC-INDEX.

### 1. Kết quả 10 điểm

| # | Điểm kiểm tra | Status | Ghi chú |
|---|---|---|---|
| 1 · 2 | S1 Problem · Solution | ✅ | Chỉ đổi số 06 → 07 |
| 3 | S2 Business Rules | ✅ | Trần 255 ký tự và thứ tự kiểm lỗi khớp prototype (`parseDynValue`); `Contains ...` trim chuỗi tìm, có phân biệt dấu — khớp prototype; BR-16 định nghĩa `[FAIL]` không gồm PI bị bỏ qua. 🔵 `B-18`, `B-19` |
| 4 | S3 Edge Cases | ✅ | EC-05 mở rộng sang lượt ghi ngay và ô bảng, không đụng EC-03; trần treo theo từng lần treo ở EC-01 khớp S4 |
| 5 | S4 NFR | ✅ | Ghi chú Dev / QC nói rõ trần treo tính lại mỗi lần treo, tổng thời gian ghi vẫn bị trần một lượt chặn |
| 6 | S5 UX Requirements | CẦN SỬA | 🟡 `P-07` — EC-16 chưa có chuỗi thông báo ở S5.2 |
| 7 | S6 US / AC | ✅ | 9 US · 75 AC; 4 AC mới đúng keyword, neo EC / BR. 🔵 `B-17`, `B-20` |
| 8 | S7 · S8 · S9 | ✅ | S8 *Failure impact* có hạn chế đã biết của BR-17. `B-08` đóng được bằng 1 dòng (mục 3) |
| 9 | Open Questions & Clarity | ✅ | Không còn TBD |
| 10 | Consistency | ✅ | 29 BR · 16 EC · 65 message key · 75 AC khớp SPEC-INDEX dòng 07-F01; PRD-07 1.6 khớp FRD 1.0 (trần 255 ký tự, ô `Progress`, cột `Sync Mode`, label lỗi dài quá 255 ký tự). 🔵 `B-21` |

**Kết quả: 9/10 PASS — 0 🔴 · 1 🟡 · 5 🔵.**

### 2. Sửa trình bày (nguồn đã có, BA xác nhận)

#### `P-07` 🟡 — EC-16: lỗi mở chi tiết PI chưa có chuỗi thông báo

**Vấn đề:**

- EC-16 cột *User message* ghi "→ pattern Error của `_context/ux-standards.md`", không trỏ key S5.2 nào. US-01-AC-09 cũng chỉ ghi "trạng thái Error theo pattern chung".
- `ux-standards.md` mục *Loading / Empty / Error*: pattern Error gồm icon lỗi + `error.title` + `error.description` + nút Retry, và ghi "S5.2 định nghĩa message string cho từng feature". Pattern chỉ quy định bố cục; chuỗi phải nằm ở S5.2 của FRD.
- S5.2 khối *Chi tiết dynamic field của một PI* chỉ có `detail.noHistory`.
- Prototype (Prototype Controls → `Server error` = `PI detail`) đã có chuỗi riêng: "Unable to load the dynamic field detail." / "Please try again." — VN "Không tải được chi tiết field động." / "Vui lòng thử lại."
- Các lỗi nạp cùng họ đều có key S5.2: EC-08 (`list.error`, `field.loadError`), EC-15 (`preview.countError`).

**Hậu quả:** Dev không có chuỗi để render, phải tự đặt hoặc dùng chuỗi chung. QC đối chiếu prototype sẽ báo lệch.

**Đề xuất sửa:**

- S5.2 khối *Chi tiết dynamic field của một PI*: thêm `detail.loadErrorTitle` và `detail.loadErrorDesc`, chuỗi EN / VN lấy từ prototype.
- EC-16 cột *User message*: "→ S5.2 `detail.loadErrorTitle` + `detail.loadErrorDesc` (pattern Error của `ux-standards.md`)".
- US-01-AC-09 `Then`: nêu 2 key.
- SPEC-INDEX dòng 07-F01: 65 → 67 message key. Status giữ `Ready for Review` (sửa theo feedback sau Ready for Review).

### 3. Backlog 🔵 (không chặn 10/10)

| ID | Vị trí | Nội dung |
|---|---|---|
| `B-17` | US-07-AC-08 (EC-02) | EC-02 giờ trỏ `job.failed` / `job.failedSkipped`. US-07-AC-07 (EC-01) đã thành Scenario Outline 2 dòng theo số PI bị bỏ qua; US-07-AC-08 vẫn chỉ có `job.failed`. Thêm `Examples` như AC-07 nếu muốn phủ nhánh quá trần một lượt có PI bị bỏ qua |
| `B-18` | BR-10 vế 1 · bảng *Kiểu field & quy tắc nhận value* (thứ tự kiểm) | BR-10 xóa lỗi ngay "khi sửa cho hết vi phạm". Theo thứ tự kiểm mới, một value có thể vi phạm nhiều luật: `-1,5` hiện `err.comma`, bỏ dấu phẩy thành `-15` vẫn vi phạm luật `err.negative`. FRD chưa nói lúc này ô hiện gì — giữ lỗi cũ hay đổi sang lỗi kế tiếp. Prototype xóa lỗi ngay khi gõ bất kỳ ký tự nào (`setErr(null)` trong `onChange` của ô bảng), trái BR-10. Câu hỏi cho BA: chốt 1 câu, vd "ô đang hiện lỗi thì kiểm lại sau mỗi lần sửa, hiện thông báo của luật đầu tiên còn vi phạm", rồi sửa prototype theo |
| `B-19` | BR-03 vế lưu danh sách cột · S8 | Vế mới "danh sách cột đã áp được lưu … theo đúng cách Column picker đang lưu cột hệ thống" chưa có AC; regression Column picker ở S8 chưa nêu việc lưu. Thêm 1 dòng `Examples` ở US-01-AC-02 (áp rồi nạp lại trang) và 1 vế regression ở S8 |
| `B-20` | US-04-AC-10 | Dòng `Examples` của popup `Clear Dynamic Field value` nằm trong US-04 (gắn value); US-05 không có AC cho EC-05 ở lượt gỡ ghi ngay. Ngược hướng V-01 của QC (US-05-AC-05 viết đủ thay vì trỏ US-04). Tách dòng đó sang US-05 nếu muốn mỗi US tự đủ |
| `B-21` | SPEC-INDEX bảng initiative, dòng 07 | Còn "Ready for Review 0.9"; đoạn mô tả initiative và dòng 07-F01 đã ghi 1.0 |
| `B-08` (cập nhật) | S8 *Không đổi* | BR-17 bản 1.0 đã có vế "phạm vi job trong ô `Progress` và nơi hiện toast kết quả giữ như ô `Progress` đang chạy". Change Log 1.0 mục (4) ghi "BR-17, S8", nhưng S8 *Không đổi* chưa có dòng này. Thêm 1 dòng thì đóng `B-08` |

### Ghi chú ngoài tiêu chí

- S4: trần treo tính lại mỗi lần treo; tổng thời gian ghi bị trần một lượt chặn, nhưng số lần treo không có trần — job gặp service chập chờn có thể tồn tại rất lâu. QC review v3 đã chốt (G-06), chỉ ghi lại.
- SPEC-INDEX đoạn mô tả initiative 07 trỏ `_review-log-07-F01.md` — file bị gitignore, không có trên repo; log dùng chung là file này.

### 4. Kiểm bản sửa (cùng ngày, FRD 1.1)

taivn chọn sửa luôn `P-07` và các 🔵 chỉ cần sửa câu chữ; `B-18` cần BA chốt luật nên chưa sửa.

| ID | Kết quả | Ghi chú |
|---|---|---|
| `P-07` | Đạt | S5.2 thêm `detail.loadErrorTitle`, `detail.loadErrorDesc` theo chuỗi prototype; EC-16 và US-01-AC-09 trỏ 2 key |
| `B-17` | Đạt | US-07-AC-08 thành Scenario Outline 2 dòng như US-07-AC-07 |
| `B-19` | Đạt | US-01-AC-02 thêm dòng áp cột rồi nạp lại trang; S8 regression Column picker gồm việc lưu danh sách cột |
| `B-20` | Đạt | US-04-AC-10 chỉ còn popup `Set Dynamic Field`; thêm US-05-AC-08 (số mới kế tiếp, không đổi ID cũ) |
| `B-21` | Đạt | SPEC-INDEX dòng initiative ghi `Ready for Review 1.1`; dòng 07-F01: 67 message key · 76 AC |
| `B-08` | Đạt | S8 *Không đổi* thêm phạm vi job trong ô `Progress` và nơi hiện toast (BR-17) |

Đếm lại: 29 BR · 16 EC · 67 message key · 9 US · 76 AC, khớp SPEC-INDEX. Phần sửa không đụng PRD-07 nên không cần cross-review lại.

**Kết quả sau sửa: 10/10 PASS — 0 🔴 · 0 🟡.** Còn `B-18` ở backlog chờ BA. Status giữ `Ready for Review`.

### 5. Đề xuất AI cho 2 điểm chờ BA

#### `P-07` — Giữ nguyên bản sửa, BA chỉ cần xác nhận

- 2 key `detail.loadErrorTitle` + `detail.loadErrorDesc` đúng khung pattern Error của `ux-standards.md` (`error.title` + `error.description` + nút Retry) và đúng màn prototype (tiêu đề, mô tả, nút `Retry`).
- Chuỗi lấy nguyên từ prototype, cùng giọng với `field.loadError` và `list.error` ("Unable to load …" / "Không tải được …").
- Không tách lỗi với timeout: EC-16 xử lý chung, user chỉ cần biết bấm `Retry`.
- Gộp thành 1 key như `list.error` thì lệch khung tiêu đề + mô tả của pattern và của prototype — không chọn.

#### `B-18` — Ô bảng đang hiện lỗi, user sửa mà value vẫn sai luật khác thì hiện gì?

| Hướng | Cách làm | Được | Mất |
|---|---|---|---|
| A | Lỗi đầu tiên vẫn báo **lúc lưu**. Ô đang hiện lỗi thì **kiểm lại sau mỗi lần sửa**: hết vi phạm thì xóa lỗi, còn vi phạm thì hiện thông báo của luật đầu tiên còn vi phạm | Khớp BR-10 vế 1. Cùng cách popup `Set Dynamic Field` đang kiểm (từng lần gõ, luật đầu tiên). Thông báo luôn đúng với value đang có trong ô | Sửa prototype 1 dòng, thêm 1 Scenario vào US-03-AC-04 |
| B | Xóa lỗi ngay khi gõ bất kỳ ký tự (như prototype hiện tại), lưu lại mới kiểm | Prototype không phải sửa | Trái BR-10: value còn sai mà ô hết báo lỗi. User tưởng đã sửa xong, nhấn `Enter` mới thấy lỗi thứ hai |
| C | Giữ thông báo cũ tới lần lưu kế tiếp | Không phải kiểm lại | Thông báo sai sự thật: `-15` không còn dấu phẩy vẫn báo `err.comma`. Muốn xóa lỗi "ngay khi hết vi phạm" (BR-10) thì vẫn phải kiểm lại mỗi lần sửa — C không rẻ hơn A |

**Đề xuất AI:** hướng **A**. Để giữ BR-10 thì đằng nào cũng phải kiểm lại sau mỗi lần sửa; A chỉ hiện đúng kết quả của lần kiểm đó. "Báo lúc gửi, sửa thì kiểm lại ngay" cũng là cách mặc định của các thư viện form phổ biến. Chọn A thì sửa:

- Bảng *Kiểu field & quy tắc nhận value*, dòng "báo **lúc lưu**, không chặn phím lúc gõ": tách ô bảng (báo lần đầu lúc lưu, đang lỗi thì kiểm lại mỗi lần sửa — BR-10) với popup `Set Dynamic Field` (báo ngay khi gõ). Đóng luôn `B-03`.
- BR-10 vế 1, S5.3 dòng `Ô value trong Edit Mode`, US-03-AC-04 thêm Scenario `-1,5` → `-15` (`err.comma` → `err.negative`) và `+5` → `+5 hộp` (`err.notText` → `err.invalidChars` nêu `+`).
- Prototype: `onChange` của ô bảng kiểm lại bằng `parseDynValue` khi ô đang có lỗi, thay cho `setErr(null)`.

**Đã chốt 21/10/2026:** taivn chọn hướng **A** và sửa luôn vào FRD 1.1 cùng prototype, đóng `B-18` và `B-03`. Kiểm lại: chạy `parseDynValue` của prototype với 6 value trong US-03-AC-04 (`-1,5` · `-15` · `1.5` · `+5` · `+5 hộp` · `Hộp Túi`), kết quả khớp `Examples`. Vẫn 76 AC. Review incremental phần sửa: 10/10, 0 🔴 · 0 🟡.

---

## Vòng 4 — 19/10/2026 (incremental)

> Mốc so sánh: `0d857f6f` → `3780910a` (FRD 0.8 + 0.9, PRD-07 1.5). Phần đổi: BR-25 (trần 1.000 Product ID), Nhóm 12 BR-27 → BR-29, EC-13, US-06-AC-07 / -10, US-09, BR-20 bỏ khối snapshot, BR-07 / BR-08 theo màn thật, S1, S4, S5, S7, S8. Phần xét thêm do bị ảnh hưởng theo: BR-23, BR-24, Field table `Sync Mode`, S5.2 `sync.*`, US-01-AC-05 / -06, US-02-AC-04 / -05, PRD-07 S6 / S9 / S10, prototype, SPEC-INDEX.

### 1. Kết quả 10 điểm

| # | Điểm kiểm tra | Status | Ghi chú |
|---|---|---|---|
| 1 · 2 | S1 Problem · Solution | ✅ | 🔵 `B-15` đã sửa ngay |
| 3 | S2 Business Rules | ✅ | BR-27 → BR-29 IF→THEN đủ vế trống / lock; BR-23 và tooltip `sync.modeAllTip` khớp BR-27; BR-20 còn 2 khối |
| 4 · 5 | S3 Edge Cases · S4 NFR | ✅ | EC-13 khớp BR-23 / BR-27; mốc mở chi tiết PI bỏ điều kiện snapshot |
| 6 | S5 UX Requirements | ✅ | Bỏ `detail.noSnapshot` và quy tắc cột `Week`; S5.3 chip / nút `Filter` theo màn thật |
| 7 | S6 US / AC | ✅ | 9 US · 71 AC; US-09 neo BR-27 → BR-29. 🔵 `B-16` đã sửa ngay |
| 8 | S7 · S8 · S9 | ✅ | S8 khai báo đổi hành vi `Sync All Fields`, job tính WS/MS và phần giữ như màn thật |
| 9 | Open Questions & Clarity | ✅ | Không còn TBD |
| 10 | Consistency | ✅ | 29 BR · 15 EC · 62 message key khớp SPEC-INDEX; PRD-07 1.5 khớp FRD 0.9 |

**Kết quả: 10/10 PASS — 0 🔴 · 0 🟡 · 2 🔵 (đã sửa câu chữ trong lượt).**

### 2. Finding 🔵

| ID | Vị trí | Nội dung | Trạng thái |
|---|---|---|---|
| `B-15` | S1 *Ngoài scope* | Còn ghi "snapshot theo tháng" — sau khi bỏ khối snapshot (`D-10`), câu này ngụ ý snapshot tuần vẫn hiện trên màn chi tiết; PRD-07 S6 đã ghi "snapshot tuần / tháng trên màn chi tiết PI" | Đã sửa — chép ý PRD-07 S6, neo BR-20 |
| `B-16` | US-09 bảng context, `Pre-condition` | "PI có record PIW / PIM ở period đang xét" không đúng với job tính WS/MS — job tạo record kỳ mới (US-09-AC-04) | Đã sửa — tách điều kiện cho sync và cho job tính WS/MS |

Bước kế: cross-review incremental PRD-07 ↔ 07-F01 (skill `yn-cross-review-specs`). Đạt done-bar thì đề xuất Status `Ready for Review`.

---

## Vòng 3 — 16/10/2026 (incremental)

> Mốc so sánh: commit `7bd69564` + thay đổi chưa commit. Từ mốc không có commit mới; phần đổi chỉ là bản sửa `P-04` → `P-06` và dòng Change Log `0.7-draft`. Phần xét thêm do bị ảnh hưởng theo: EC-15, S4 mốc xem trước số PI, US-04-AC-01 / -05 / -07 / -08 / -09, US-05-AC-01 / -04 / -06 / -07, BR-06 → BR-08, ảnh 03 và 13.

### 1. Kết quả 10 điểm

| # | Điểm kiểm tra | Status | Ghi chú |
|---|---|---|---|
| 1 · 2 | S1 Problem · Solution | ✅ | Không đổi |
| 3 | S2 Business Rules | CẦN SỬA | 🟡 `D-10` còn chờ BA. Vế "đang đếm" mới ở BR-14, BR-15 khớp EC-15 và S4 |
| 4 · 5 | S3 Edge Cases · S4 NFR | ✅ | Không đổi |
| 6 | S5 UX Requirements | ✅ | `P-04`, `P-05` đã sửa: ảnh 13 khớp S5.2; S5.3 có trạng thái đang đếm, dùng pattern Loading của `ux-standards.md` |
| 7 | S6 US / AC | ✅ | 2 `Scenario` mới đúng keyword, neo BR-14 / BR-15; vẫn 65 AC. Các AC bấm nút xác nhận sau khi chọn field không trái vế mới |
| 8 | S7 · S8 · S9 | CẦN SỬA | `P-06` đã sửa. 🟡 `D-09` còn chờ BA |
| 9 | Open Questions & Clarity | ✅ | |
| 10 | Consistency | CẦN SỬA | 🟡 `D-08` còn chờ BA. 🔵 `B-14` mới |

**Kết quả: 7/10 PASS — 0 🔴 · 3 🟡 còn mở (`D-08` → `D-10`, không có 🟡 mới) · 1 🔵 mới.**

### 2. Kiểm bản sửa

| ID | Kết quả | Ghi chú |
|---|---|---|
| `P-04` | Đạt | Ảnh 13 hiện "deleted or archived" như S5.2 `job.doneSkipped`; thứ tự toast khớp caption (treo · xong có bỏ qua · `Failed`) |
| `P-05` | Đạt | BR-14, BR-15, S5.3 và 2 `Scenario` mới nói cùng một luật; nút xác nhận khi chưa chọn field vẫn bật để hiện `set.fieldRequired` / `clear.fieldRequired` (US-04-AC-01, US-05-AC-01) — không trái vế mới |
| `P-06` | Đạt | S8 khai báo đủ 6 nhóm, ô tìm nhanh, 8 cờ gom 1 multi-select và regression; S5.3 khớp code prototype. Sinh `B-14` |

### 3. Backlog 🔵 mới

| ID | Vị trí | Nội dung |
|---|---|---|
| `B-14` | S5.3 dòng `Panel Filter By` · ảnh 03 | S5.3 giờ ghi nhóm `Classification` và `Dynamic field` mở sẵn lần đầu, cột Prototype ref trỏ ảnh 03. Ảnh 03 chụp 18/09/2026 — lúc prototype đã mở sẵn 2 nhóm — nhưng `Classification` trong ảnh đang đóng, tức ảnh chụp trạng thái đã lưu của trình duyệt, không phải lần mở đầu. Chụp lại ảnh 03 bằng profile trình duyệt mới nếu muốn ảnh minh họa đúng S5.3 |

---

## Vòng 2 — 16/10/2026 (full)

### 1. Kết quả 10 điểm

| # | Điểm kiểm tra | Status | Ghi chú |
|---|---|---|---|
| 1 | S1 Problem | ✅ | Số liệu khớp PRD-07 S2 |
| 2 | S1 Solution | ✅ | |
| 3 | S2 Business Rules | CẦN SỬA | 🟡 `D-10` — `Snapshot history (weekly)` chưa nói lấy những tuần nào. 🔵 `B-09` |
| 4 | S3 Edge Cases | ✅ | 🔵 `B-12` |
| 5 | S4 NFR | ✅ | 11 mốc, đủ số liệu và cách đo |
| 6 | S5 UX Requirements | CẦN SỬA | 🟡 `P-05` — chưa có trạng thái đang đếm số PI xem trước |
| 7 | S6 US / AC | ✅ | 8 US · 65 AC, mọi BR / EC đều có AC |
| 8 | S7 · S8 · S9 | CẦN SỬA | 🟡 `P-06` — S8 chưa khai báo việc chia lại panel `Filter By`. 🟡 `D-09` — luồng khác ghi PIW / PIM chưa khai báo |
| 9 | Open Questions & Clarity | ✅ | Không còn TBD, không có Open Question |
| 10 | Consistency | CẦN SỬA | 🟡 `P-04` — ảnh 13 còn chuỗi toast cũ. 🟡 `D-08` — `Sync All Fields` có ghi value dynamic field không. 🔵 `B-10`, `B-11`, `B-13` |

**Kết quả: 6/10 PASS — 0 🔴 · 6 🟡 · 5 🔵.**

- 3 mục `P` sửa theo nguồn đã có (prototype, chính FRD). BA chỉ cần xác nhận.
- 3 mục `D` cần BA chốt luật.
- Vòng 1 đạt 10/10 ngày 13/10/2026. Finding vòng 2 nằm ở phần vòng 1 chưa đối chiếu: ảnh nhúng, panel `Filter By` của prototype, các luồng ghi PIW / PIM ngoài mode mới, trạng thái đang đếm.

---

### 2. Sửa trình bày (nguồn đã có, BA xác nhận)

#### `P-04` 🟡 — Ảnh 13 còn chuỗi toast cũ của PI bị bỏ qua

**Vấn đề:** ảnh `13-toasts.png` (cuối S5.3) chụp toast xanh lá: "Pack Size assigned to 11,980 product items. 20 product items skipped — **no longer in the system**." FRD 0.6 đã đổi chuỗi này theo `D-04`:

- S5.2 `job.doneSkipped`: "… [SKIP] product items skipped — **deleted or archived**."
- Change Log 0.6 mục (6): toast `job.doneSkipped*` đổi thành "deleted or archived".

Prototype hiện tại đã dùng chuỗi mới. Vòng 1 chỉ chụp lại ảnh 01 và 02.

**Hậu quả:** Dev / QC đọc ảnh thấy chuỗi cũ, trái S5.2. QC đối chiếu ảnh sẽ báo lệch.

**Đề xuất sửa:** chụp lại ảnh 13 từ prototype hiện tại (Prototype Controls → Toast → `Job done (skipped)`), giữ nguyên caption.

#### `P-05` 🟡 — Lúc đang đếm số PI xem trước, nút xác nhận bật hay tắt?

**Vấn đề:**

- BR-14, BR-15: hệ thống đếm số PI bị ghi đè / mất value lúc user chọn field.
- S4: lần đếm này được phép tới **P95 ≤ 3 giây** trên phạm vi 50.000 PI.
- EC-15 chỉ quy định khi đếm **lỗi**: disable nút xác nhận "tới khi đếm được — không chạy lượt khi chưa biết số PI bị ghi đè / mất value".
- FRD chưa quy định lúc **đang đếm**: chỗ con số hiện gì, nút `Assign to all` / `Clear value` bật hay tắt. S5.2 không có chuỗi cho trạng thái này. Prototype đếm tức thì nên không có trạng thái này để đối chiếu.

**Hậu quả:** nếu nút vẫn bật lúc đang đếm, user bấm `Assign to all` trước khi `set.overwrite` hiện là ghi đè tới 50.000 PI mà không thấy cảnh báo. Đây đúng là rủi ro `D-03` / EC-15 đã chặn cho trường hợp đếm lỗi.

**Đề xuất sửa:** áp nguyên tắc của EC-15 cho lúc đang đếm.

- BR-14, BR-15 thêm vế: "Trong lúc đang đếm, nút xác nhận disable; đếm xong thì bật theo kết quả (BR-15 vẫn disable khi `clear.nothing`)".
- S5.3, dòng popup `Set Dynamic Field` và `Clear Dynamic Field value`: chỗ con số hiện trạng thái đang đếm.
- Thêm 1 dòng `Examples` ở US-04-AC-04 và US-05-AC-02 cho trạng thái đang đếm.

#### `P-06` 🟡 — S8 chưa khai báo việc chia lại panel `Filter By`

**Vấn đề:** prototype chia lại **toàn bộ** panel `Filter By`, không chỉ thêm nhóm `Dynamic field`. Ghi chú trong prototype: "Panel thật có ~28 control xếp dọc một cột … PO phản hồi 'quá rối mắt'. Chia theo ý định lọc thành 6 nhóm thu gọn được".

- 6 nhóm: `Classification` · `Dynamic field` · `Data quality & status` · `Sales metrics` · `Keywords` · `Dates & activity`, kèm ô `Search filters ...` (ảnh 03).
- 8 cờ sản phẩm đặc biệt (`Unknown Model`, `Combo Category`, `Undefined Category`, `Overseas Products`, `Exclude Gift Products`, `Special Gift`, `Unclassified Products`, `Selection Brand's different from official Brand`) gom thành 1 multi-select `Special product flags`, thay 8 checkbox rời. Mỗi cờ vẫn là 1 điều kiện, 1 chip.
- Nhóm mở sẵn lần đầu: prototype mở `Classification` và `Dynamic field`. S5.3 chỉ nêu `Dynamic field`.
- S5.3 dòng `Panel Filter By` đã mô tả hành vi chung của mọi nhóm: nhóm có điều kiện thì bung sẵn, badge đếm, dòng tóm tắt, ô tìm nhanh.

S8 chỉ ghi: "thêm nhóm `Dynamic field`, chip và badge đếm dùng chung". PRD-07 S6 cũng chưa có hạng mục này.

**Hậu quả:**

- Dev đọc S8 sẽ hiểu chỉ cần thêm 1 nhóm vào panel đang chạy. Prototype thì đổi bố cục của ~28 control.
- QC không khoanh được regression: control nào đổi chỗ, 8 cờ đổi từ checkbox sang multi-select.

**Đề xuất sửa:**

- S8 *Existing feature bị ảnh hưởng*, dòng panel `Filter By`: ghi rõ chia lại 6 nhóm theo prototype, thêm ô tìm nhanh, gom 8 cờ thành 1 multi-select. Regression: từng control hiện có lọc đúng như trước sau khi đổi chỗ.
- S5.3: chốt nhóm nào mở sẵn lần đầu cho khớp prototype.
- Dải chip và badge trên nút `Filter` chưa có ở màn thật thì ghi luôn là phần mới.
- Báo cross-review: PRD-07 S6 thiếu hạng mục này (chiều C1).

---

### 3. Quyết định nghiệp vụ chờ BA

#### `D-08` 🟡 — `Sync All Fields` có ghi value dynamic field xuống PIW / PIM không?

**Vấn đề:** FRD chưa nói thẳng. Các chỗ đang hiểu theo 2 hướng:

| Chỗ | Nội dung | Ngụ ý |
|---|---|---|
| S8 *Không đổi* | "Hành vi `Sync All Fields` / `Sync Only Labels` theo 02-F01" | Không ghi |
| Glossary `ecommerce.md` (Report Synchronization) · `eci-data-processing.md` mục 6 | `Sync All Fields` cập nhật Standard Category, Industry, Brand, Product Line, Model | Không ghi |
| S5.2 `sync.modeAllTip` (chuỗi mới của 07-F01) | "updates **every field** of the product item to PIW/PIM" | Có ghi — PI giờ có thêm dynamic field |
| US-06-AC-10 | "record mang value dynamic field của lượt hoàn tất sau cùng" | Có ghi — nếu `Sync All Fields` không ghi thì value dynamic field trên record luôn là của lượt `Sync Only Dynamic Fields`, bất kể lượt nào xong sau |

**Hậu quả:**

- QC không có kết quả đúng cho US-06-AC-10 khi lượt `Sync All Fields` xong sau.
- ECI đọc tooltip sẽ nghĩ `Sync All Fields` cũng đưa value dynamic field xuống record.

| Hướng | Cách làm | Được | Mất |
|---|---|---|---|
| A | `Sync All Fields` **không** ghi value dynamic field. Chỉ `Sync Only Dynamic Fields` ghi | Khớp S8 và glossary. Mode đang chạy không đổi hành vi | Sửa tooltip `sync.modeAllTip`, `Then` của US-06-AC-10 và câu EC-13 |
| B | `Sync All Fields` ghi **cả** value dynamic field | Khớp tên mode và tooltip | Mode đang chạy đổi hành vi: thêm BR, sửa S1, S8 (regression `Sync All Fields`) và EC-13 |

**Đề xuất AI:** hướng **A**.

- `sync.modeAllTip`: nêu đúng các field mode này cập nhật, ghi rõ không gồm value dynamic field. Có labels hay không: xem `B-13`.
- US-06-AC-10: value dynamic field trên record là của lượt `Sync Only Dynamic Fields`, bất kể lượt nào xong sau; mapping trên record là của lượt `Sync All Fields`.
- EC-13 và S8 *Không đổi*: thêm "`Sync All Fields` không chạm cột dynamic field".

#### `D-09` 🟡 — Ngoài `Sync Only Dynamic Fields`, luồng nào ghi value dynamic field xuống PIW / PIM?

**Vấn đề:** S8 *Data* ghi "Thêm: value dynamic field trên record PIW / PIM". FRD chỉ define một đường ghi là `Sync Only Dynamic Fields` (BR-23). Hai luồng đang chạy khác cũng ghi PIW / PIM, FRD chưa nhắc tới:

- **Job tính WS/MS** hằng tuần / tháng. `eci-data-processing.md` mục 6: "WS/MS đã tính xong mang thông tin PI tại lúc tính" (mapping, label). Chưa rõ record tuần mới có tự mang value dynamic field của PI lúc tính không.
- **Sync industry** (02-F01 luồng 2, Data Team chạy nền, 2 chiều PI ↔ PIW/PIM). Chưa rõ luồng này có ghi đè cột dynamic field của record cũ không.

Nguồn hiện có nghiêng về "chỉ qua sync":

- PRD-07 S9: "sync ghi snapshot xuống PIW / PIM". PRD-07 S10: PIW / PIM "nhận snapshot value dynamic field qua sync".
- Brainstorm: "thiếu sync thì value field không xuống record doanh số tuần / tháng".

Chưa câu nào nói job tính WS/MS và Sync industry **không** đụng cột này.

**Hậu quả:**

- Team tính WS/MS không biết có phải sửa job không. QC không khoanh được regression của 2 luồng này.
- Dữ liệu của `Snapshot history (weekly)` (BR-20) phụ thuộc câu trả lời — xem `D-10`.
- Nếu chỉ qua sync: tuần nào ECI chưa tạo request thì record trống value. Một sync request nhận tối đa **1.000 Product ID** (PO xác nhận 16/10/2026, đóng cross-review `E6-01`) — vd 12.000 PI có value cần ít nhất 12 request cho mỗi kỳ cần snapshot.

| Hướng | Cách làm | Được | Mất |
|---|---|---|---|
| A | Chỉ `Sync Only Dynamic Fields` ghi. Job tính WS/MS và Sync industry không đọc, không ghi cột dynamic field | Khớp PRD-07 S9 / S10. Không đổi luồng đang chạy | Record tuần mới trống value tới khi ECI sync. ECI phải sync mỗi kỳ cần snapshot |
| B | Job tính WS/MS chép value dynamic field của PI vào record lúc tính, như mapping và label | Snapshot tuần tự có, không phải sync mỗi kỳ | Đổi job tính WS/MS — ngoài team Product Management. Cần owner, thêm BR / S8 / AC, và chốt luôn Sync industry có chép không. PRD-07 S9 / S10 phải sửa |

**Đề xuất AI:** hướng **A** — khớp PRD và không mở rộng scope. Ghi vào S8 *Không đổi*: "Job tính WS/MS và Sync industry không ghi value dynamic field; record PIW / PIM chỉ nhận value qua `Sync Only Dynamic Fields`." Chọn B thì PM chốt lại PRD trước vì đổi phạm vi.

#### `D-10` 🟡 — `Snapshot history (weekly)` hiện những tuần nào?

**Vấn đề:** BR-20 định nghĩa khối này là "value đã chốt xuống PIW theo từng tuần, tuần mới nhất trên cùng". FRD chưa nói lấy **những tuần nào**:

- PI có record PIW ở mọi tuần có doanh số, kể cả các tuần trước khi có dynamic field. PRD-07 S6: "Record PIW / PIM các period cũ để trống value field".
- S5.1 quy định value trống trong snapshot hiện `—`. Như vậy một dòng snapshot có thể có ô trống.
- US-01-AC-06: "PI chưa có snapshot nào" thì hiện `detail.noSnapshot`. Chưa rõ "chưa có snapshot" là PI không có record PIW nào, hay có record nhưng chưa record nào mang value dynamic field.
- S4 đo popup với "≤ 52 snapshot tuần", nhưng FRD không giới hạn số tuần được hiện.

**Ví dụ:** PI có record PIW từ W01 · 2025, mới được sync value dynamic field ở W34 · 2026. Cách hiểu thứ nhất cho khoảng 85 dòng, gần hết là `—`. Cách hiểu thứ hai cho 1 dòng.

**Hậu quả:** Dev tự chọn một cách. QC không biết US-01-AC-06 pass hay fail với PI có record PIW nhưng chưa có value.

| Hướng | Tuần được hiện | Khi nào hiện `detail.noSnapshot` | Được | Mất |
|---|---|---|---|---|
| A | Chỉ tuần mà record PIW có ≥ 1 value dynamic field, mới nhất trên cùng | Không có tuần nào như vậy | Khớp định nghĩa Snapshot ở PRD-07 S10 ("bản chép value dynamic field"). Danh sách gọn | Tuần đã sync mà mọi field đều trống thì không hiện |
| B | Mọi tuần PI có record PIW, giới hạn N tuần gần nhất (vd 52, khớp mốc S4) | PI không có record PIW nào | Thấy cả tuần chưa có value | Nhiều dòng `—`. Phải chốt N |

**Đề xuất AI:** hướng **A**. Ghi vào BR-20, sửa `Given` của US-01-AC-06 cho khớp.

---

### 4. Backlog 🔵 (không chặn 10/10)

| ID | Vị trí | Nội dung |
|---|---|---|
| `B-09` | BR-11 | Ghi chú thay link chọn toàn bộ (> 50.000 PI) trỏ `bulk.limit`. S5.2 và US-04-AC-03 thì ghi chú là `bulk.limitShort`, còn `bulk.limit` là tooltip của nó. Sửa BR-11 thành "`bulk.limitShort` kèm tooltip `bulk.limit`" |
| `B-10` | Ảnh 01 · S5.3 dòng nút `Set Dynamic Field` / `Clear Dynamic Field` | S5.3 trỏ ảnh 01 cho trạng thái disable khi chưa chọn PI. Ảnh chụp lúc chưa tick PI nhưng 2 nút trông như đang bật: CSS prototype `.btn-dyn` / `.btn-danger-ghost` dùng `!important` đè style disable (nút vẫn disable thật). Sửa CSS prototype rồi chụp lại ảnh 01 |
| `B-11` | BR-16 · S5.2 `job.failed` · US-07-AC-07 | BR-16: `[OK]` + `[FAIL]` + `[SKIP]` = `[TOTAL]`. `job.failed` không có `[SKIP]`; US-07-AC-07 tính `[FAIL]` = `[TOTAL]` − `[OK]`. Job vừa có PI bị bỏ qua (EC-05) vừa `Failed` thì chưa rõ `[FAIL]` có gồm PI bị bỏ qua không — ghi rõ ở chú thích placeholder S5.2 |
| `B-12` | BR-20 · S3 | Mở chi tiết dynamic field của PI bị lỗi / timeout chưa có hành vi và message — cùng họ EC-08, EC-14, EC-15; S4 có mốc P95 ≤ 2 giây cho lần mở này. Không cần chuỗi riêng thì ghi "theo pattern Error chung của `ux-standards.md`" |
| `B-13` | S1 Problem · EC-13 · US-06-AC-10 | FRD ghi `Sync All Fields` ghi đè "cả mapping lẫn labels". Glossary và `eci-data-processing.md` mục 6 chỉ liệt kê Standard Category, Industry, Brand, Product Line, Model — không có labels. BA kiểm trên màn thật rồi sửa phía sai (FRD hoặc context / glossary) |

### Ghi chú ngoài tiêu chí

- Change Log chưa có dòng cho lần đổi số 05 → 06 (commit `7ab809eb`, 16/10/2026): Feature ID, PRD Ref và link đều đổi. Gộp vào record của lần commit tới — đã ghi bù ở record 0.7.
- Prototype chưa có trạng thái lỗi nạp danh sách field (EC-08, `field.loadError`) trong nhóm `Server error`, như đã làm cho EC-14 và EC-15.

---

## Vòng 1 — 12/10/2026 → 13/10/2026

> Đối tượng: bản 0.5, commit `3564db3a` · Đối chiếu: PRD-07 record 1.3 · 02-F01 · prototype · `ux-standards.md` · `eci-data-processing.md` · `ecommerce.md`.
> Loại review: **full** — chưa có review log của lần review trước. Toàn bộ 🟡 đã đóng ở FRD 0.6, xem *Open Actions*.

### 1. Kết quả 10 điểm (12/10/2026)

| # | Điểm kiểm tra | Status | Ghi chú |
|---|---|---|---|
| 1 | S1 Problem | ✅ | Góc user, có số liệu cụ thể |
| 2 | S1 Solution | ✅ | 🔵 `B-04` |
| 3 | S2 Business Rules | CẦN SỬA | 🟡 `P-01` — vị trí cột dynamic field chưa define |
| 4 | S3 Edge Cases | CẦN SỬA | 🟡 `D-02`, `D-03` — 2 lần gọi server chưa có hành vi khi lỗi. 🔵 `B-01` |
| 5 | S4 NFR | ✅ | Đủ số liệu và cách đo |
| 6 | S5 UX Requirements | CẦN SỬA | 🟡 `P-02`, `P-03` — placeholder S5.2 dùng sai nghĩa. 🟡 `D-07` — format cận Number lệch prototype. 🔵 `B-02`, `B-06` |
| 7 | S6 US / AC | ✅ | 8 US · 62 AC, mọi BR / EC đều có AC. 🔵 `B-05` |
| 8 | S7 · S8 · S9 | ✅ | 🔵 `B-08` |
| 9 | Open Questions & Clarity | CẦN SỬA | 🟡 `D-01`, `D-06` — 2 hành vi chưa rõ nghĩa |
| 10 | Consistency | CẦN SỬA | 🟡 `D-04` (EC-05 ↔ BR-12), `D-05` (BR-25 ↔ context) |

**Kết quả: 5/10 PASS — 0 🔴 · 10 🟡 · 8 🔵.**

- 3 mục `P` sửa câu chữ theo nguồn đã có (prototype, chính FRD). BA chỉ cần xác nhận.
- 7 mục `D` cần BA chốt luật hoặc chọn cách hiển thị.

### 2. Sửa trình bày (nguồn đã có, BA xác nhận)

#### `P-01` 🟡 — BR-03: cột dynamic field đứng ở đâu trên bảng?

**Vấn đề:** BR-03 ghi "thứ tự cột trên bảng cố định theo cấu hình cột của màn hình". FRD chưa nói:

- Cột dynamic field đứng ở đâu so với cột hệ thống.
- Giữa các dynamic field xếp theo thứ tự nào.
- Field mới mở (BR-04) chèn vào đâu.

US-01-AC-03 có `Then` "hai cột hiện theo thứ tự cấu hình cột của màn hình". QC không có giá trị đúng để so.

**Nguồn:** prototype đặt 4 cột dynamic field liền sau cột `Model`, trước cột `Brand`, theo thứ tự `Pack Size` → `Base Size` → `Bundle` → `Pack Type` (thứ tự tạo field, khớp BR-04).

**Đề xuất sửa:**

- BR-03 thêm: "Cột dynamic field đứng liền sau cột `Model`, trước cột `Brand`. Giữa các dynamic field xếp theo thứ tự tạo field (BR-04)."
- US-01-AC-03 `Then`: "cột Pack Size đứng trước cột Pack Type, cả hai nằm giữa cột `Model` và cột `Brand`".

#### `P-02` 🟡 — S5.2: placeholder `[MIN]` / `[MAX]` và `[N]` đang dùng cho 2 nghĩa

**Vấn đề:** chú thích placeholder đầu S5.2 ghi `[MIN]` / `[MAX]` = cận dưới / cận trên của Number (`0` / `1,000,000`), `[N]` = con số chính. Nhưng:

- `filter.chipRange`, `filter.chipMin`, `filter.chipMax` dùng `[MIN]` / `[MAX]` cho **số user nhập** ở bộ lọc. Đọc theo chú thích thì chip luôn hiện `0–1,000,000`.
- Chú thích ghi `1,000,000` có dấu phẩy. S5.1 dòng 1 lại nói value Number trên chip hiện đúng như lưu, không dấu phân cách hàng nghìn.
- `filter.chipContains` dùng `[N]` cho **chuỗi user nhập**.

**Nguồn:** prototype hiện chip bằng số user nhập ở dạng tối giản (`Pack Size: 10–20`, `Pack Size: ≥ 1500.5`). Chuỗi `Contains` đặt trong ngoặc kép. `value.hintNumber` và `err.range` hiện `0 – 1000000`, không có dấu phẩy.

**Đề xuất sửa:**

- Thêm placeholder riêng cho chip: `[FROM]` / `[TO]` = số user nhập ở bộ lọc, hiển thị theo S5.1 dòng 1. `[TEXT]` = chuỗi user nhập ở `Contains ...`.
- `[MIN]` / `[MAX]` chỉ còn dùng cho cận 0 – 1.000.000 ở `value.hintNumber` và `err.range`. Cách hiển thị cận này chờ BA chốt ở `D-07`.

#### `P-03` 🟡 — `[FIELD]` khi gỡ nhiều field một lượt

**Vấn đề:** popup `Clear Dynamic Field value` cho chọn ≥ 1 field (Field table nhóm 7, dòng 2). Chú thích `[FIELD]` = tên field, tức 1 field. Các chỗ dùng `[FIELD]` cho lượt gỡ: `job.startedClear` · `job.doneClear` · `job.doneSkippedClear` · `job.failed` · `job.paused`. BR-17 cũng ghi dòng job trong ô `Progress` hiện "tên field".

**Nguồn:** prototype nối tên các field đã chọn bằng `, ` (vd `Pack Size, Pack Type`).

**Đề xuất sửa:**

- Chú thích `[FIELD]`: "tên field; lượt gỡ nhiều field thì nối tên các field bằng `, `".
- BR-17: "tên field (lượt gỡ nhiều field thì nối bằng `, `)".
- Thêm 1 dòng `Examples` ở US-07-AC-02 và US-07-AC-03 cho lượt gỡ 2 field.

### 3. Quyết định nghiệp vụ chờ BA

#### `D-01` 🟡 — "Số PI đã cập nhật" trong toast đếm những PI nào?

**Vấn đề:** BR-16 và các message `bulk.updated`, `job.doneSet`, `job.doneClear` (`[N]`), `job.failed` (`[OK]`) nêu "số PI đã cập nhật". FRD chưa nói PI có value **không đổi** có được đếm không. Hai chỗ trong FRD đang hiểu khác nhau:

- US-07-AC-07: `[FAIL] = [TOTAL] − [OK]`. Theo đó `[OK]` đếm mọi PI đã xử lý, kể cả PI value không đổi.
- BR-10, BR-19, US-04-AC-06: PI đã có đúng value thì "không ghi gì". Theo đó PI này không phải "đã cập nhật".

Prototype đếm theo cách thứ nhất: toast luôn nêu số PI trong phạm vi.

**Ví dụ:** gỡ Pack Size trên phạm vi 5,000 PI. Popup báo `clear.impact` = 1,200 PI đang có value. Cách thứ nhất cho toast "Pack Size cleared on 5,000 product items". Cách thứ hai cho "… 1,200 …".

| Hướng | Cách đếm `[N]` / `[OK]` | Được | Mất |
|---|---|---|---|
| A | Mọi PI trong tập đã chốt mà lượt đã xử lý xong, kể cả PI value không đổi. Không gồm PI bị bỏ qua (EC-05) | `[OK]` + `[FAIL]` + `[SKIP]` = `[TOTAL]`. Khớp US-07-AC-07 và prototype | Toast của lượt gỡ có thể lớn hơn con số `clear.impact` đã xem trước |
| B | Chỉ PI có value thật sự đổi | Khớp số dòng lịch sử sinh ra (BR-19) | `[OK]` + `[FAIL]` ≠ `[TOTAL]`. Phải định nghĩa lại `[FAIL]` và sửa US-07-AC-07 |

**Đề xuất AI:** hướng **A**. Ghi định nghĩa vào chú thích placeholder S5.2: "`[N]` / `[OK]` = số PI trong tập đã chốt mà lượt đã xử lý xong, kể cả PI value không đổi (không sinh dòng lịch sử — BR-19); không gồm PI bị bỏ qua (EC-05)".

#### `D-02` 🟡 — Lưu value một PI trên bảng bị lỗi thì sao?

**Vấn đề:** EC-03 define lượt hàng loạt < 1.000 PI lỗi giữa đường. Lượt lưu **một PI** ngay trên ô bảng (BR-09) gặp lỗi hệ thống hoặc timeout thì chưa có hành vi:

- Ô giữ trạng thái sửa hay trả về value cũ.
- Báo gì cho user. S5.2 chưa có message. Prototype có sẵn chuỗi `Update product items failed.` nhưng chưa gắn vào luồng nào.

**Hậu quả:** Dev tự chọn cách xử lý, QC không có kết quả đúng để test.

| Hướng | Cách làm | Được | Mất |
|---|---|---|---|
| A | Giữ ô ở trạng thái sửa với value vừa gõ, toast đỏ nhạt `Update product items failed.` | User bấm lưu lại được, không phải gõ lại | Thêm 1 EC, 1 message key, 1 AC |
| B | Trả ô về value cũ, toast đỏ nhạt | Đơn giản | User mất value vừa gõ |

**Đề xuất AI:** hướng **A**. Thêm EC `[PM] System error` và key S5.2 tương ứng.

#### `D-03` 🟡 — Đếm số PI xem trước bị lỗi thì nút xác nhận bật hay tắt?

**Vấn đề:** BR-14 và BR-15 đếm số PI sẽ bị ghi đè / mất value lúc user chọn field. BR-15 disable nút `Clear value` theo con số này. S4 đặt mốc P95 ≤ 3 giây cho lần đếm trên phạm vi 50.000 PI. EC-08 có define lỗi nạp danh sách field, nhưng lần đếm này lỗi hoặc timeout thì chưa có hành vi.

**Hậu quả:** nếu nút xác nhận vẫn bật khi đếm lỗi, user có thể ghi đè value trên tới 50.000 PI mà không thấy cảnh báo `set.overwrite`.

| Hướng | Cách làm | Được | Mất |
|---|---|---|---|
| A | Hiện lỗi tại chỗ con số, disable nút xác nhận — cùng cách EC-08 xử lý danh sách field | Không chạy lượt khi chưa biết số PI bị ghi đè / mất value | User phải chọn lại field hoặc mở lại popup |
| B | Ẩn con số, vẫn cho xác nhận | Không chặn thao tác | Mất cảnh báo trước khi ghi đè hàng loạt |

**Đề xuất AI:** hướng **A**. Có thể gộp vào cùng EC với `D-02`, kèm message key và AC.

#### `D-04` 🟡 — EC-05: PI "ra khỏi phạm vi" là gì?

**Vấn đề:** EC-05 bỏ qua PI trong tập đã chốt bị "xóa / archive / ra khỏi phạm vi" trước khi job ghi tới. Nhưng:

- BR-12: tập PI chốt lúc bấm xác nhận; đổi bộ lọc sau đó không làm đổi lượt đang chạy.
- EC-06: PI bị người khác đổi industry vẫn chạy theo tập đã chốt.

FRD không nói "phạm vi" ở EC-05 là gì. US-07-AC-09 có dòng "gắn value · ra khỏi phạm vi" — QC không dựng được data cho dòng này.

Thêm: toast `job.doneSkipped` / `job.doneSkippedClear` nói PI bị bỏ qua là "no longer in the system". PI bị archive vẫn còn trong hệ thống.

| Hướng | Cách làm | Được | Mất |
|---|---|---|---|
| A | Bỏ "ra khỏi phạm vi" khỏi EC-05 và US-07-AC-09. Chỉ PI bị xóa hoặc archive mới bị bỏ qua | Khớp BR-12, EC-06 | — |
| B | Giữ, định nghĩa "phạm vi" (vd PI chuyển sang industry mà account không có quyền) | Phủ được case BA đang nghĩ tới | Cần thêm luật, viết lại EC-06 cho khớp |

**Đề xuất AI:** hướng **A**. Sửa thêm câu toast cho đúng cả case archive, vd "… skipped — deleted or archived".

#### `D-05` 🟡 — BR-25: màn Report Synchronization hiện có những cách chọn PI nào?

**Vấn đề:** BR-25 ghi `Select Data Set` "vẫn chỉ có `By Specific Product Id` … như 2 mode đang chạy". S8 ghi `Select Data Set` không đổi. Hai nguồn khác nói khác:

- [`eci-data-processing.md`](https://git.portal.younetmedia.com/YNM/product-ai-docs/-/blob/feature/dynamic-field/_context/products/ecomheat/eci-data-processing.md) mục 6: Sync PI chọn PI theo 2 cách — theo bộ lọc (bắt buộc 1 Industry; Brand, Product Line, Model) hoặc nhập danh sách PI (tối đa 1.000).
- PRD-07 S6 Out of Scope: "Data Set khác `By Specific Product Id` cho Sync Mode mới" — ngụ ý màn hiện tại có Data Set khác.

**Hậu quả:** nếu màn hiện tại có Data Set theo bộ lọc, FRD thiếu luật: chọn `Sync Only Dynamic Fields` thì Data Set theo bộ lọc ẩn hay disable; đang chọn Data Set theo bộ lọc rồi đổi sang mode mới thì sao. Dev và QC phải đoán.

| Hướng | Khi nào | Sửa gì |
|---|---|---|
| A | Màn hiện tại chỉ có `By Specific Product Id` | Giữ BR-25. Cập nhật `eci-data-processing.md` mục 6 và câu Out of Scope của PRD-07 |
| B | Màn hiện tại có Data Set theo bộ lọc | Thêm vế vào BR-25: chọn mode mới thì chỉ còn `By Specific Product Id`, kèm hành vi khi đổi mode. Sửa S8 và thêm 1 AC |

**Đề xuất AI:** BA kiểm màn thật rồi chọn hướng. Hướng nào cũng phải sửa một trong hai phía.

#### `D-06` 🟡 — Quyền sửa bị gỡ giữa phiên: màn hình biết lúc nào?

**Vấn đề:** BR-02, EC-07, US-03-AC-08, US-07-AC-12 nói quyền `Can edit product item` bị gỡ giữa phiên thì màn hình thoát Edit Mode, xóa lựa chọn PI và hiện `perm.viewOnly`. FRD chưa nói màn hình nhận biết **lúc nào**.

**Hậu quả:** hai cách làm có chi phí rất khác nhau. QC không biết chờ gì: gỡ quyền xong, màn hình chưa đổi cho tới khi user bấm gì đó thì pass hay fail.

| Hướng | Thời điểm | Được | Mất |
|---|---|---|---|
| A | Ngay lập tức, không cần user thao tác | Màn hình luôn đúng quyền | Dev cần cơ chế đẩy thay đổi quyền xuống trình duyệt |
| B | Ở lần ghi kế tiếp: server từ chối (BR-02 vế 3) thì màn hình thoát Edit Mode, hiện `perm.viewOnly`. Hoặc khi nạp lại trang | Dùng lại kiểm tra phía server đã có | User vẫn thấy Edit Mode tới thao tác kế tiếp |

**Đề xuất AI:** hướng **B**. Ghi thời điểm vào BR-02, sửa `When` / `Then` của US-03-AC-08 và US-07-AC-12.

#### `D-07` 🟡 — Cận trên của field Number hiện `1,000,000` hay `1000000` trong gợi ý và thông báo lỗi?

**Vấn đề:** hai message của field Number chèn cận dưới / cận trên qua placeholder `[MIN]` / `[MAX]`:

- `value.hintNumber` — dòng gợi ý dưới ô nhập: `Number · [MIN] – [MAX] · up to 2 decimals`.
- `err.range` — lỗi khi value ngoài khoảng: `Value must be between [MIN] and [MAX].`

FRD và prototype đang hiện cận trên khác nhau:

- FRD, chú thích placeholder đầu S5.2: `[MAX]` = `1,000,000` — có dấu phẩy phân cách hàng nghìn.
- Prototype: `Number · 0 – 1000000 · up to 2 decimals` và `Value must be between 0 and 1000000.` — không có dấu phẩy.

Trong khi đó field Number **không nhận dấu phẩy ở bất kỳ vị trí nào** (bảng *Kiểu field & quy tắc nhận value*). Value Number cũng hiện không có dấu phân cách hàng nghìn (S5.1 dòng 1).

**Hậu quả:**

- Dev làm theo FRD thì UI lệch prototype. QC đối chiếu prototype sẽ báo lỗi, hoặc ngược lại.
- Nếu hiện `1,000,000`, ECI thấy dấu phẩy ngay trong dòng gợi ý của một field không nhận dấu phẩy.

| Hướng | Hiện | Được | Mất |
|---|---|---|---|
| A | `1000000` — như prototype | Cùng cách viết với value ECI gõ vào ô. Không mâu thuẫn luật không nhận dấu phẩy | Số 7 chữ số khó đọc hơn |
| B | `1,000,000` — như FRD hiện tại | Dễ đọc | Gợi ý có dấu phẩy ngay cạnh luật không nhận dấu phẩy. Phải sửa prototype |

**Đề xuất AI:** hướng **A**. Sửa chú thích `[MIN]` / `[MAX]` đầu S5.2 thành `0` / `1000000`.

### 4. Backlog 🔵 (không chặn 10/10)

| ID | Vị trí | Nội dung |
|---|---|---|
| `B-01` | S3 EC-11 | Lặp đúng vế SKIP của BR-23. PI không có record ở period đã chọn là case hằng ngày. Có thể bỏ EC-11, đưa ý `Status` = `Synced` vào BR-23, US-06-AC-04 neo BR-23 |
| `B-02` | S5.1 dòng "Thời điểm ở `Action history`" | Định dạng `DD/MM/YYYY HH:mm` là chuẩn chung, không phải exception. Chỉ cần giữ ý GMT+7 |
| `B-03` | S2 mục *Kiểu field & quy tắc nhận value* | Câu "báo lúc lưu, không chặn phím lúc gõ" chỉ đúng với ô trên bảng. Popup `Set Dynamic Field` báo lỗi sai kiểu ngay khi gõ (ghi chú dưới Field table nhóm 6, US-04-AC-01). Sửa thành: "ô trên bảng báo lúc lưu, popup báo ngay khi gõ; không chặn phím" |
| `B-04` | S1 User journey bước 5 | Có màu toast và tên ô `Progress`. Journey nên giữ hành động, không chi tiết UI |
| `B-05` | US-07-AC-10 | Dùng `[N]` mà AC không khai báo. Các AC khác của US-07 dùng `[K]` cho số job |
| `B-06` | S5.2 `job.empty` | EN "Not found item!" và VN "Không có tiến trình nào đang chạy" khác nghĩa |
| `B-07` | BR-21, BR-20, US-08-AC-03 | Field đã xóa: chưa nói `Action history` của PI còn hiện dòng của field đó không (vế `Snapshot history (weekly)` hết hiệu lực từ 19/10/2026 — khối đã bỏ, xem `D-10`). Vế "vẫn giữ" của US-08-AC-03 chỉ kiểm được ở tầng dữ liệu |
| `B-08` | S8 | Chưa khai báo phần không đổi của ô `Progress` đang có: ô liệt kê job của ai, thứ tự job |

---

## Open Actions

| ID | Mức | Việc | Owner | Trạng thái |
|---|---|---|---|---|
| `P-07` | 🟡 | Thêm chuỗi thông báo S5.2 cho EC-16 theo prototype; sửa EC-16, US-01-AC-09, SPEC-INDEX | BA | Đã sửa (FRD 1.1, 21/10/2026) — chờ BA xác nhận |
| `B-18` | 🔵 | Ô bảng đang hiện lỗi mà value vẫn vi phạm luật khác thì hiện gì; sửa prototype theo | BA | Đã sửa (FRD 1.1 + prototype, 21/10/2026) — hướng A: đang lỗi thì kiểm lại sau mỗi lần sửa. Đóng luôn `B-03` |
| `B-17`, `B-19` → `B-21`, `B-08` | 🔵 | Vòng 5 mục 3 | BA | Đã sửa (FRD 1.1, 21/10/2026) |
| `P-04` | 🟡 | Chụp lại ảnh 13 cho khớp chuỗi `job.doneSkipped` mới | BA | Đã đóng 19/10/2026 — BA xác nhận ảnh 13 (sửa ở FRD 0.7). Ảnh chụp khổ 1800 × 860 như ảnh 01, 02 |
| `P-05` | 🟡 | Disable nút xác nhận trong lúc đếm số PI xem trước: BR-14, BR-15, S5.3, US-04-AC-04 và US-05-AC-02 | BA | Đã đóng 19/10/2026 — BA xác nhận luật disable nút lúc đang đếm (sửa ở FRD 0.7). Thêm 1 `Scenario` vào mỗi AC, không cấp AC mới; prototype chưa mô phỏng trạng thái đang đếm |
| `P-06` | 🟡 | Khai báo ở S8 việc chia lại panel `Filter By`; chốt nhóm mở sẵn ở S5.3; báo cross-review PRD-07 S6 | BA | Đã đóng 19/10/2026 — BA đối chiếu màn đang chạy: dải chip **đã có** (link `Remove All`), nút `Filter` chỉ có chấm cam, không có số. PO chọn theo màn thật: FRD 0.9 sửa BR-07, BR-08, S5.3, US-02-AC-04 / -05, S8; prototype đổi theo. PRD-07 1.5 S6 thêm hạng mục chia lại panel; đã ghi vào cross-review |
| `D-08` | 🟡 | `Sync All Fields` có ghi value dynamic field không | BA | Đã sửa (FRD 0.9, PRD-07 1.5) — BA chốt **hướng B** 19/10/2026: có ghi, vì `Sync All Fields` vốn cập nhật mọi field gồm cả labels. BR-27, EC-13, US-06-AC-10, US-09-AC-01 → AC-03; context và glossary sửa theo |
| `D-09` | 🟡 | Job tính WS/MS và Sync industry có ghi cột dynamic field không | BA | Đã sửa (FRD 0.9, PRD-07 1.5) — BA chốt **hướng B** 19/10/2026 cho job tính WS/MS: chụp value vào kỳ mới tính, tránh mỗi field một luồng. BR-28, US-09-AC-04 → AC-05. Cùng ngày BA chốt thêm: Sync industry chỉ định được value dynamic field, luồng không phải sửa (BR-29, US-09-AC-06, PRD-07 S11 #26); job do team Data Pipeline sở hữu, App chịu trách nhiệm (#27) |
| `D-10` | 🟡 | `Snapshot history (weekly)` hiện những tuần nào; khi nào hiện `detail.noSnapshot` | BA | Đã đóng 19/10/2026 — PO bỏ khối `Snapshot history (weekly)` khỏi popup chi tiết PI, không còn câu hỏi (FRD 0.9, PRD-07 1.5). BR-20 còn `Current values` · `Action history`; bỏ `detail.noSnapshot`; snapshot vẫn ghi xuống PIW / PIM |
| `B-09` → `B-12` | 🔵 | Vòng 2 mục 4 | BA | Backlog |
| `B-13` | 🔵 | `Sync All Fields` có ghi labels không | BA | Đã đóng 19/10/2026 — BA xác nhận có; FRD S1 đúng, sửa `eci-data-processing.md` mục 6 và glossary `ecommerce.md` |
| `B-14` | 🔵 | Vòng 3 mục 3 — ảnh 03 chưa phải trạng thái mở panel lần đầu | BA | Đã sửa (FRD 0.7) — chụp lại ảnh 03 bằng profile trình duyệt mới, khổ 1800 × 1520 để thấy trọn 2 nhóm mở sẵn; sửa caption |
| `P-01` | 🟡 | Ghi vị trí cột dynamic field vào BR-03, sửa US-01-AC-03 | BA | Đã sửa (FRD 0.6) — BA chốt vị trí sau `Label`, trước `AI Standard Category` (khác prototype cũ; prototype đã dời theo) |
| `P-02` | 🟡 | Tách placeholder chip khỏi `[MIN]` / `[MAX]` / `[N]` | BA | Đã sửa (FRD 0.6) |
| `P-03` | 🟡 | `[FIELD]` cho lượt gỡ nhiều field | BA | Đã sửa (FRD 0.6) |
| `D-01` | 🟡 | Định nghĩa "số PI đã cập nhật" | BA | Đã sửa (FRD 0.6) — hướng A |
| `D-02` | 🟡 | Lỗi khi lưu value một PI | BA | Đã sửa (FRD 0.6) — hướng A, EC-14 |
| `D-03` | 🟡 | Lỗi khi đếm số PI xem trước | BA | Đã sửa (FRD 0.6) — hướng A, EC-15 kèm `Retry` |
| `D-04` | 🟡 | "Ra khỏi phạm vi" ở EC-05 | BA | Đã sửa (FRD 0.6) — hướng A; ảnh 13 chưa chụp lại (`P-04`) |
| `D-05` | 🟡 | Data Set của Report Synchronization | BA | Đã chốt giữ nguyên BR-25 — hướng A; sửa `eci-data-processing.md` mục 6 và PRD-07 1.4 |
| `D-06` | 🟡 | Thời điểm màn hình nhận biết quyền bị gỡ | BA | Đã sửa (FRD 0.6) — hướng B |
| `D-07` | 🟡 | Format cận Number trong `value.hintNumber` / `err.range` | BA | Đã sửa (FRD 0.6) — hướng A |
| `B-01` → `B-08` | 🔵 | Vòng 1 mục 4 | BA | Backlog. `B-03` đã sửa cùng `B-18`, `B-08` đã sửa ở vòng 5 (FRD 1.1) |

Đóng hết 🟡 vòng 2 thì review incremental từ mốc `0d857f6f`. Cross-review `E6-01` đã đóng 16/10/2026 (tối đa 1.000 Product ID / sync request). Đạt 10/10 và cross-review incremental đạt done-bar thì mới đề xuất Status `Ready for Review`.

---

## Lịch sử review

| Ngày | Loại | 🔴 | 🟡 | 🔵 | Kết quả | Ghi chú |
|---|---|---|---|---|---|---|
| 12/10/2026 | full | 0 | 10 | 8 | 5/10 | FRD bản 0.5, commit `3564db3a` |
| 13/10/2026 | — | — | — | — | — | BA chốt P-01 → P-03, D-01 → D-07; sửa vào FRD 0.6. Chờ review incremental |
| 13/10/2026 | incremental | 0 | 1 | 2 | 9/10 → 10/10 | Mốc `3564db3a`. 1 🟡 (US-03-AC-08) + 2 🔵 (S1 Non-Goal, US-01-AC-03) sửa câu chữ ngay; prototype bổ sung EC-14, EC-15; chụp lại ảnh 01, 02 |
| 16/10/2026 | full | 0 | 6 | 5 | 6/10 | FRD 0.6, commit `7ab809eb` (so với `a351953e` chỉ đổi số 05 → 06). Không có review log trên máy review nên chạy full. Finding mới ở ảnh nhúng, panel `Filter By`, luồng ghi PIW / PIM, trạng thái đang đếm |
| 16/10/2026 | — | — | — | — | — | PO chọn sửa luôn P-04 → P-06 vào FRD 0.7-draft (chưa commit), chờ BA xác nhận. D-08 → D-10 chờ BA chốt |
| 16/10/2026 | incremental | 0 | 3 | 1 | 7/10 | Mốc `7bd69564` + thay đổi chưa commit. `P-04` → `P-06` đạt; 3 🟡 còn mở là `D-08` → `D-10` (không có 🟡 mới); 🔵 mới `B-14` |
| 16/10/2026 | — | — | — | — | — | PO chọn chụp lại ảnh 03 (`B-14`), gộp Change Log thành record 0.7, commit + push lên `feature/dynamic-field` để BA xác nhận `P-04` → `P-06` và chốt `D-08` → `D-10` |
| 19/10/2026 | — | — | — | — | — | BA chốt `D-08`, `D-09` hướng B (FRD 0.9). PO bỏ khối `Snapshot history (weekly)` khỏi popup chi tiết PI → đóng `D-10`. `D-08` → `D-10` đã đóng; `P-04` → `P-06` còn chờ BA xác nhận |
| 19/10/2026 | — | — | — | — | — | Đóng `P-06`: dải chip đã có trên màn thật, nút `Filter` dùng chấm cam thay badge số theo màn thật; PRD-07 S6 thêm hạng mục chia lại panel `Filter By`. Còn `P-04`, `P-05` chờ BA xác nhận |
| 19/10/2026 | — | — | — | — | — | BA xác nhận `P-04`, `P-05` → đóng. Hết mục 🟡 vòng 2–3 (`P-04` → `P-06`, `D-08` → `D-10`); còn backlog 🔵. Bước kế: review incremental từ mốc `0d857f6f` |
| 19/10/2026 | incremental | 0 | 0 | 2 | 10/10 | Mốc `0d857f6f` → `3780910a`. 2 🔵 (`B-15`, `B-16`) sửa câu chữ ngay. Bước kế: cross-review incremental |
| 21/10/2026 | incremental | 0 | 1 | 5 | 9/10 | Mốc `4444ecac` → `d07f8db8` — FRD 1.0 sửa theo QC review v3 lần #1, PRD-07 1.6. 🟡 `P-07`: EC-16 chưa có chuỗi S5.2. 🔵 `B-17` → `B-21`; `B-08` đóng được bằng 1 dòng S8 |
| 21/10/2026 | incremental | 0 | 0 | 0 | 10/10 | Kiểm bản sửa FRD 1.1 (chưa commit): `P-07`, `B-17`, `B-19` → `B-21`, `B-08` đạt. Còn `B-18` chờ BA |
| 21/10/2026 | incremental | 0 | 0 | 0 | 10/10 | Chốt `B-18` hướng A, sửa FRD 1.1 + prototype, đóng cả `B-03`. Kiểm `parseDynValue` khớp `Examples` US-03-AC-04. `P-07` còn chờ BA xác nhận |
| 01/12/2026 | incremental | 0 | 1 | 1 | 9/10 → 10/10 | Mốc `97af40b7` → `5a6e3cca` (FRD 1.2 → 1.6). F-01 (fallback tooltip Sync) sửa ở FRD 1.7: EC-08, BR-04, US-01-AC-08, US-08-AC-03; F-02 SPEC-INDEX. Cross-review lần 4 đạt; Status `Ready for Review` |

---

<a id="cross-review"></a>

# Phần 6 — Cross-review PRD-07

> Nguồn: [working-specs/_cross-review-PRD-07.md](https://git.portal.younetmedia.com/YNM/product-ai-docs/-/blob/feature/dynamic-field/EcomHeat/specs/07-dynamic-field/working-specs/_cross-review-PRD-07.md)

# Cross-Review Report — Initiative 07 Dynamic Field

> PRD: [`PRD-07-dynamic-field-product-management.md`](#prd-07) — 1.11 Ready for Review
> FRDs: [`07-F01-dynamic-field-product-management.md`](#frd-07-f01) — 1.7 Ready for Review (review vòng 6 đạt 10/10 ngày 01/12/2026) · 07-F02 Label Migration & Downstream — **chưa có file** (Phase 1)
> Ngoài initiative: [`02-F01 Exclude Locked Industries`](https://git.portal.younetmedia.com/YNM/product-ai-docs/-/blob/feature/dynamic-field/EcomHeat/specs/02-lock-industry-sync/02-F01-exclude-locked-industries-sync.md) — đối chiếu các ID 07-F01 trích dẫn
> Ngày review: 13/10/2026 (lần 1, đủ 23 chiều) · 19/10/2026 (lần 2, incremental — PRD 1.4 → 1.5, FRD 0.6 → 0.9: Filter By, luồng ghi PIW / PIM BR-27 → BR-29, bỏ khối snapshot BR-20, chip / nút `Filter` theo màn thật) · 21/10/2026 (lần 3, incremental — PRD 1.5 → 1.6, FRD 0.9 → 1.1: QC review v3 lần #1 và review vòng 5) · 01/12/2026 (lần 4, incremental — PRD 1.7 → 1.10, FRD 1.1 → 1.6: Number không giới hạn số lẻ, tên hiển thị Segmentation, trần sync 5.000, tooltip `ⓘ` từng Sync Mode, nhãn lịch sử)
> Reviewer: AI (yn-cross-review-specs)

---

## Tổng quan

| Hạng mục | 🔴 Blocker | 🟡 Warning | 🔵 Info | Tổng |
|---|---|---|---|---|
| Check 1 — Conflict | 0 | 0 | 4 | 4 |
| Check 2 — Clarity  | 0 | 0 | 2 | 2 |
| Check 3 — End-to-end flow | 0 | 1 | 1 | 2 |
| **Tổng**           | **0** | **1** | **7** | **8** |

Lần 2 (19/10/2026) thêm 2 🔵: `C1-02`, `L7-02`. `E6-01` (🟡) đã sửa 16/10/2026.

Lần 3 (21/10/2026) thêm 1 🔵: `C1-03`. Phạm vi incremental: phần đổi của PRD 1.6 (field Text tối đa 255 ký tự, ô Progress đếm số job chưa kết thúc, label Text dài quá 255 ký tự vào nhóm label lỗi) và FRD 1.0 → 1.1 (trần 255 ký tự, thứ tự thông báo lỗi, kiểm lại ô đang lỗi khi sửa, `Contains ...` có phân biệt dấu, so value Text phân biệt hoa / thường, lưu danh sách cột, `[FAIL]` không gồm PI bị bỏ qua, EC-05 mở rộng sang lượt ghi ngay và ô bảng, trần treo theo từng lần treo, EC-16, hạn chế đã biết của ô `Progress`). Trace lại FL-01 bước 3 → 6.

Ngoài 23 chiều: dọn SPEC-INDEX (`A-06`, đã xong) · header PRD-07 còn ghi FRD 07-F01 bản 1.0 (`A-10`, đã sửa ở PRD 1.7).

**Sẵn sàng handoff Dev:** ✅ Có — re-review incremental 21/10/2026 đạt done-bar: 0 🔴 · 0 🟡. Các 🔵 còn lại không ảnh hưởng hành vi runtime (mục *Open Actions*).

---

## Check 1 — Conflict & Consistency

### [C1] Feature scope drift

**[C1-01]** 🔵 Info
- **Location:** `PRD-07 S6 IN SCOPE — Report Synchronization` ↔ `07-F01 BR-26`
- **Conflict:** PRD chỉ ghi "Lọc được danh sách sync request theo Sync Mode này". FRD thêm **cột `Sync Mode`** trên danh sách (đứng sau `Title`, PM chốt 12/10/2026). Không trái PRD, nhưng PRD thiếu một hạng mục UI đã có trong FRD và prototype.
- **Đề xuất:** Thêm vào câu S6 của PRD: "Danh sách sync request có thêm cột `Sync Mode` và lọc được theo mode". Gộp vào record PRD 1.4 (chưa commit), không nâng bản.

**[C1-02]** 🔵 Info *(lần 2)*
- **Location:** `PRD-07 S7` cột *Mục tiêu tính năng* của 07-F01 ↔ `PRD-07 S6` (*Value dynamic field đi cùng luồng ghi PIW / PIM đang chạy*) · `07-F01 S1 Solution` · BR-27, BR-28
- **Conflict:** S7 vẫn ghi value xuống record doanh số "qua Sync Mode `Sync Only Dynamic Fields`" — đường duy nhất. Từ PRD 1.5, kỳ WS/MS mới tính tự mang value (BR-28) và `Sync All Fields` cũng ghi value (BR-27); S6, S8 bước 7 và FRD S1 đã theo.
- **Đề xuất:** Sửa S7: "…rồi đưa value xuống record doanh số tuần / tháng cùng các luồng đang chạy (job tính WS/MS, `Sync All Fields`), thêm Sync Mode `Sync Only Dynamic Fields` để cập nhật riêng value mà không đụng mapping và labels". Gộp vào record 1.5.

**[C1-03]** 🔵 Info *(lần 3)*
- **Location:** `PRD-07 S6` mục Number, câu "Áp cho mọi nơi: màn hình Product Management, export, PIW / PIM, extraction và Looker" ↔ `07-F01 S5.1` dòng 1 (bản 1.0 bỏ chữ "export" — QC G-07: 07-F01 không có chức năng export) ↔ `PRD-07 S9 Dependency`
- **Conflict:** PRD vẫn liệt kê "export" là nơi hiển thị value Number. Product Management không có chức năng export; export trong hệ thống là module Data Export (xuất WS/MS — `_context/products/ecomheat/overview.md`). PRD S9 *Dependency* và S6 Phase 1 chỉ nêu pipeline extraction Nestle, Danone và Looker Enfa đọc value field, không có Data Export. Dev / QC đọc PRD dễ hiểu là phải đưa value dynamic field vào Data Export, trong khi không FRD nào nhận việc này.
- **Đề xuất:** BA chọn một trong hai:
  - (a) Bỏ "export" khỏi câu PRD S6 — khớp S9 *Dependency*, không đổi scope. *(Đề xuất AI)*
  - (b) Data Export cũng phải xuất value dynamic field → thêm vào PRD S9 *Dependency* và scope 07-F02; ghi vào điểm bàn giao khi viết 07-F02 (`A-05`).
- **Trạng thái:** Đã sửa 21/10/2026 — taivn chọn hướng (a). PRD 1.7 bỏ "export" khỏi câu S6; PRD không còn chỗ nào khác nhắc export.

### [C2] Scope OUT violation
✅ Không phát hiện vấn đề — 7 mục OUT của PRD S6 (self-service, min–max riêng, > 50.000 PI, sort theo field, snapshot tuần / tháng trên màn chi tiết PI, cách chọn PI mới cho Sync Mode, khách hàng ngoài Nestle / Danone / Enfa) đều không có BR nào làm. Lần 2: BR-20 còn 2 khối, khớp mục OUT mới. Lần 3: phần đổi không thêm BR nào chạm mục OUT.

### [C3] Persona drift

**[C3-01]** 🔵 Info
- **Location:** `PRD-07 S3` ↔ `07-F01 US-08` (*As a Dev / Data mở hoặc xóa dynamic field ở database*)
- **Conflict:** PRD S3 chỉ có 2 persona (ECI Data member, PM / BA). Actor Dev / Data có trong PRD S6 (quy trình mở field) và S9 Dependency nhưng không phải persona.
- **Đề xuất:** Giữ nguyên. US-08 mô tả hệ quả hệ thống của thao tác Dev / Data, không phải người dùng màn hình; PRD S3 đã ghi rõ chỉ liệt kê persona dùng sản phẩm.

### [C4] Metrics gap
✅ Không phát hiện vấn đề — metric thuộc 07-F01 đều có AC: 0 PI > 1 value / field (BR-18 → US-03-AC-07, US-07-AC-13) · verify bằng lọc theo field (US-02) · field mở xong dùng được ngay (BR-04 → US-08-AC-01). Các metric còn lại (effort QC sau Phase 1, migration 100%, 0 PI lỗi convert, thời gian duyệt / mở field) thuộc 07-F02 hoặc quy trình ngoài hệ thống.

### [C5] Glossary drift
✅ Không phát hiện vấn đề — FRD dùng đúng term PRD S10 (dynamic field, field value, PIW / PIM, Restricted Industries, Sync Mode, snapshot; "job nền" = *Background job (chạy nền)*).

### [C6] Constraint violation
✅ Không phát hiện vấn đề — khớp PRD S9: 2 quyền có sẵn (BR-01, BR-02) · lịch sử chỉ khi value thực sự đổi (BR-19) · chốt tập PI lúc xác nhận (BR-12) · đếm số PI mất value lúc chọn field (BR-15) · trần 50.000 / ngưỡng 1.000 (BR-11, BR-16) · chỉ xóa field 0 value (BR-21) · mode mới không đổi mapping / labels và áp cổng lock (BR-23, BR-24). Lần 3: so value Text phân biệt hoa / thường (BR-10) vẫn đúng luật "lịch sử chỉ khi value thực sự đổi" — đổi hoa / thường là đổi value thật; lượt ghi ngay bỏ qua PI bị xóa / archive (EC-05) không trái "dưới 1.000 PI ghi ngay".

### [C7] Open Question assumption
✅ Không phát hiện vấn đề — PRD S11 #1 → #27 đều `Resolved` (lần 2: #24 → #27 chốt 19/10/2026, khớp BR-27 → BR-29 và S7 Dependency của 07-F01). Lần 3: PRD 1.6 không thêm câu hỏi mới.

### [C8] Cross-FRD conflict
✅ Không phát hiện vấn đề trong initiative (chỉ có 1 FRD). Đối chiếu 02-F01: các ID 07-F01 trích (BR-06, BR-08, BR-09, BR-18, EC-01, EC-06, EC-07, EC-13) đều tồn tại và đúng nghĩa. 02-F01 BR-08 ("cổng lock áp cho mọi thao tác sync, trừ `Sync Only Labels`") đã phủ mode mới. Tên message key: xem L7-01. Lần 2: `Sync All Fields` ghi thêm value dynamic field (BR-27) là delta của 07-F01, đã khai báo ở S8 *Existing feature bị ảnh hưởng*; cổng lock 02-F01 BR-17 giữ nguyên.

### [C9] LLM task_type consistency
✅ Không áp dụng — không FRD nào gọi LLM.

---

## Check 2 — Clarity

### [L1] Vague BR
✅ Không phát hiện vấn đề.

### [L2] Untestable AC
✅ Không phát hiện vấn đề.

### [L3] EC thiếu / EC sai loại
✅ Không phát hiện vấn đề — EC-14, EC-15 mới thêm đúng loại *System error*; validation nằm ở bảng *Kiểu field & quy tắc nhận value*. Lần 3: EC-16 đúng loại *System error*, có chuỗi S5.2; EC-05 mở rộng vẫn là *Concurrent*; trần 255 ký tự và thứ tự thông báo lỗi nằm ở bảng *Kiểu field*, không thành EC.

### [L4] TBD orphan
✅ Không phát hiện vấn đề — không còn TBD; việc chờ Dev (nghiệm thu mốc S4, trần job song song) đã chuyển sang technical spec.

### [L5] Metric không truy được
✅ Không phát hiện vấn đề — xem C4.

### [L6] Cross-feature handoff gap
✅ Không phát hiện vấn đề trong 07-F01. Điểm bàn giao 07-F01 → 07-F02 (bảng *Kiểu field & quy tắc nhận value* dùng chung cho migration; migration ghi bằng tài khoản hệ thống riêng — BR-19) đã ghi sẵn; kiểm lại khi có file 07-F02. Lần 3: trần 255 ký tự của field Text có ở cả bảng *Kiểu field* (07-F01) lẫn nhóm label lỗi của migration (PRD S6 Phase 1) — hai phía khớp.

### [L7] Thuật ngữ không nhất quán

**[L7-01]** 🔵 Info
- **Location:** `07-F01 S5.2 sync.modeNote` ↔ `02-F01 S5.2 ui.sync_mode.lock_note`
- **Mô tả:** Cùng một ghi chú `(Apply Restricted Industries)` nhưng 07-F01 đặt key mới `sync.modeNote`, còn 02-F01 (đang chạy) dùng `ui.sync_mode.lock_note`. Dev đọc song song dễ tạo thêm key trùng nghĩa.
- **Đề xuất:** Ở dòng `sync.modeNote` ghi thêm "dùng lại key `ui.sync_mode.lock_note` của 02-F01, chỉ thêm vị trí hiển thị dưới `Sync Only Dynamic Fields`".

**[L7-02]** 🔵 Info *(lần 2)*
- **Location:** `PRD-07 S9` dòng *Data* ↔ `PRD-07 S6`, `S10` (PIW / PIM) · `07-F01 BR-29`
- **Mô tả:** S9 *Data* liệt kê luồng ghi snapshot là job tính WS/MS, `Sync All Fields`, `Sync Only Dynamic Fields` — thiếu Sync industry. S6, S9 *Dependency*, S10 và BR-29 đều có Sync industry.
- **Đề xuất:** Thêm "; Sync industry của Data Team chép value khi được chỉ định" vào câu đó. Gộp vào record 1.5.

### [L8] LLM define gap
✅ Không áp dụng.

---

## Check 3 — End-to-end flow

### Danh sách luồng

| Luồng | Persona | Nguồn | Mục tiêu | FRD đi qua |
|---|---|---|---|---|
| FL-01 | ECI Data member | PRD S8 — gắn value & QC thuộc tính | Mỗi PI có đúng 1 value / field, value đã xuống PIW / PIM | 07-F01 (US-01 → US-07) → 07-F02 (bước 8) |
| FL-02 | PM / BA (Product — P&R) | PRD S8 — mở field & xuất report | Field mới dùng được ngay; report không convert label | Quy trình ngoài hệ thống → 07-F01 (US-08) → 07-F02 |
| FL-03 | Dev / Data · ECI | PRD S9 — vòng đời field | Xóa field không làm mất value ECI đã gắn | 07-F01 (US-05 → US-08) |

### FL-01 — ECI gắn value & QC thuộc tính

| Bước | Actor | Hành động | FRD · US/BR xử lý | Cần (data/state/quyền) | Tạo ra (state sau) | Gap |
|---|---|---|---|---|---|---|
| 1 | ECI | Mở Product Management, bật cột field | 07-F01 US-01 · BR-01, BR-03 | `Can view product item management`; field đã mở (BR-04) | Cột field hiện trên bảng | — |
| 2 | ECI | Lọc theo industry + điều kiện field | US-02 · BR-06 → BR-08 | Cột / panel `Filter By` | Danh sách PI cần xử lý | — |
| 3 | ECI | Gắn / sửa / gỡ từng PI | US-03 · BR-09, BR-10 | `Can edit product item`, Edit Mode | Value trên PI + dòng lịch sử | — |
| 4 | ECI | Gắn / gỡ hàng loạt ≤ 50.000 PI | US-04, US-05 · BR-11 → BR-15 | Phạm vi đã chọn | Lượt ghi ngay hoặc job nền | — |
| 5 | ECI | Theo dõi job nền | US-07 · BR-16, BR-17 | Lượt ≥ 1.000 PI | Toast kết quả, value trên PI | — |
| 6 | ECI | Kiểm lại bằng bộ lọc, xem chi tiết PI | US-02, US-01 · BR-20 | Value đã commit (S4 data freshness) | Xác nhận value đúng | — |
| 7a | Hệ thống | *(lần 2)* Job tính WS/MS ghi kỳ mới, chụp value dynamic field | US-09 · BR-28 | Value trên PI lúc tính | Value field trên record kỳ mới | — |
| 7b | ECI | Value đổi sau lúc tính → tạo sync request `Sync Only Segmentation` (hoặc `Sync All Fields`) cho các PI cần cập nhật | US-06, US-09 · BR-22 → BR-25, BR-27 | **Danh sách Product ID** nhập tay (`By Specific Product Id`, ≤ 5.000 / request — 07-F01 1.4); quyền tạo request | Value field trên PIW / PIM | E6-01 (đã sửa) |
| 8 | ECI | *(Phase 1)* Đối chiếu value field với label trong 1 tuần | ❌ 07-F02 chưa có file | Migration đã chạy | Label được xóa | E1-01 |

### FL-02 — Product mở field & xuất report

| Bước | Actor | Hành động | FRD · US/BR xử lý | Cần | Tạo ra | Gap |
|---|---|---|---|---|---|---|
| 1–3 | ECI → Product → Dev | Ticket → duyệt TC-1 / TC-2 → mở field ở database | Quy trình ngoài hệ thống (PRD S6); 07-F01 S1 *Ngoài scope* | Ticket service | Field mở ở database | — |
| 4 | Hệ thống | Field xuất hiện ở 4 chỗ trên màn hình | 07-F01 US-08-AC-01 · BR-04 | Lần nạp kế tiếp | Field dùng được | — |
| 5–6 | Team Data · ECI | Migrate label, đối chiếu, xóa label; extraction / Looker đọc value | ❌ 07-F02 chưa có file | — | Report không convert | E1-01 |

### FL-03 — Vòng đời field

| Bước | Actor | Hành động | FRD · US/BR xử lý | Cần | Tạo ra | Gap |
|---|---|---|---|---|---|---|
| 1 | ECI | Gỡ hết value của field | US-05 · BR-15 | Phạm vi chứa mọi PI có value | Field 0 value | — |
| 2 | Dev / Data | Xóa field | US-08-AC-02, AC-03 · BR-21 | Field 0 value | Field rời 4 chỗ; snapshot, lịch sử giữ nguyên | — |

*Lần 2:* Sync industry (Data Team, theo ticket) chép value dynamic field khi được chỉ định (US-09-AC-06 · BR-29) — đi cùng luồng có sẵn, không mở luồng mới.

*Lần 3 — trace lại FL-01 bước 3 → 6 qua phần đổi:*

| Bước | Phần đổi | FRD · US/BR xử lý | Gap |
|---|---|---|---|
| 3 | Ô đang lỗi được kiểm lại sau mỗi lần sửa; trần 255 ký tự; thứ tự thông báo lỗi | US-03-AC-01, AC-04 · BR-10, bảng *Kiểu field* | — |
| 3 | PI bị xóa / archive lúc đang sửa ô | US-03-AC-11 · EC-05 → xử lý như EC-14 | — |
| 4 | Lượt ghi ngay bỏ qua PI bị xóa / archive, ghi phần còn lại | US-04-AC-10, US-05-AC-08 · EC-05, BR-16 | — |
| 5 | Job `Failed` có PI bị bỏ qua; trần treo theo từng lần treo | US-07-AC-07, AC-08, AC-14 · BR-16, EC-01, EC-02 | — |
| 5 → 6 | User không mở màn hình lúc job kết thúc thì không nhận toast | BR-17 *Hạn chế đã biết* — ECI kiểm lại bằng bộ lọc field rồi chạy lượt bù (bước 2 → 4) | — |
| 6 | Mở chi tiết PI lỗi / timeout | US-01-AC-09 · EC-16 — `Retry` | — |

### [E1] Luồng bị đứt

**[E1-01]** 🔵 Info
- **Location:** FL-01 bước 8 · FL-02 bước 5–6
- **Mô tả:** Các bước Phase 1 chưa có FRD xử lý vì 07-F02 chưa viết. Đã biết, đúng Release Plan (PRD S12).
- **Đề xuất:** Backlog — cross-review incremental lại khi có 07-F02, kiểm điểm bàn giao ở L6.

### [E2] Thiếu đầu vào
✅ Không phát hiện vấn đề.

### [E3] Trạng thái kẹt / thiếu chuyển trạng thái
✅ Không phát hiện vấn đề — job nền: chờ → chạy → (treo → chạy tiếp | `Failed`) → kết thúc; mọi trạng thái đều có đường ra (trần treo, trần một lượt — S4). Lần 3: trần treo tính lại ở mỗi lần treo (EC-01, QC G-06) — mỗi lần treo vẫn kết thúc trong 60 phút, tổng thời gian ghi vẫn bị trần một lượt chặn, nên trạng thái treo vẫn có đường ra.

### [E4] Chồng chéo
✅ Không phát hiện vấn đề.

### [E5] Thiếu điểm vào/ra
✅ Không phát hiện vấn đề.

### [E6] Không đạt mục tiêu

**[E6-01]** 🟡 Warning
- **Location:** FL-01 bước 4 → bước 7 · `07-F01 BR-11` (trần 50.000 PI / lượt) ↔ `07-F01 BR-25` (sync chỉ nhận danh sách Product ID) ↔ `_context/products/ecomheat/eci-data-processing.md` mục 6
- **Mô tả:** Bản context ở commit `797cae13` ghi cách nhập danh sách PI của Report Synchronization **tối đa 1.000 PI**. Lần sửa ngày 13/10/2026 (D-05) thay cả ô bằng "Chỉ một cách: `By Specific Product Id`" và **bỏ mất con số này**, chưa rõ cố ý hay không. Nếu trần 1.000 vẫn đúng, một lượt hàng loạt 12.000 PI cần ít nhất 12 sync request mới đưa được value xuống PIW / PIM — PRD S8 bước 7 và 07-F01 S1 không nói gì về chuyện này.
- **Đề xuất:** BA kiểm trên màn thật số Product ID tối đa của một sync request.
  - (a) Có trần 1.000 → trả con số vào context; ghi vào BR-25: "một sync request nhận tối đa 1.000 Product ID như hiện tại — lượt hàng loạt lớn hơn thì ECI chia nhiều request". Đây là ràng buộc có sẵn, không đổi scope.
  - (b) Không có trần → ghi rõ "không giới hạn" vào context, đóng point.
- **Trạng thái:** Đã sửa 16/10/2026 — PO xác nhận một sync request nhận tối đa **1.000 Product ID**. Chọn hướng (a): ghi lại con số ở `eci-data-processing.md` mục 6; 07-F01 bản 0.8 thêm vào BR-25 (chia nhiều request khi phạm vi lớn hơn) và US-06-AC-07 (kiểm trần).

---

## Lần 4 — 01/12/2026 (incremental)

> Mốc: `97af40b7` (PRD 1.7, FRD 1.1) → `5a6e3cca` (PRD 1.10, FRD 1.6). Phạm vi: phần đổi + luồng FL-01, FL-03 đi qua phần đổi; `eci-data-processing.md`, `ws-ms-calculation.md`, `ecommerce.md`, SPEC-INDEX.

| Hạng mục | 🔴 | 🟡 | 🔵 |
|---|---|---|---|
| Check 1 — Conflict | 0 | 0 | 1 |
| Check 2 — Clarity | 0 | 1 | 0 |
| Check 3 — End-to-end flow | 0 | 0 | 0 |
| Check 4 — Vấn đề PRD | 0 | 0 | 0 |

**Sẵn sàng handoff Dev:** ✅ Có — 🟡 duy nhất là thiếu AC, không ảnh hưởng runtime; đã sửa cùng ngày.

**[C5-01]** 🔵 — `PRD-07 S6` mục *Product Management — xem & lọc* còn "nhóm `Dynamic field` mới", lệch PRD S10 1.10 và 07-F01 BR-04 / S8 (nhóm `Segmentation`). Sửa ở PRD 1.11.

**[L3-01]** 🟡 — 07-F01: tooltip `ⓘ` của `Sync Only Segmentation` hiện chữ `Segmentation` khi không nạp được danh sách field — luật chỉ nằm ở cột ngữ cảnh S5.2 `sync.modeDynamicTip`; EC-08 không nêu, không AC kiểm; BR-04 vẫn ghi "4 chỗ". Trùng finding F-01 của review FRD vòng 6. Sửa ở FRD 1.7: EC-08, BR-04 (5 chỗ), US-01-AC-08, US-08-AC-03.

Đã kiểm, không ra finding: quy tắc số lẻ PRD ↔ FRD; trần 5.000 ↔ `eci-data-processing.md`; nội dung tooltip Sync Mode ↔ context; nhãn lịch sử (hiển thị `Set` / `Cleared` / `—`, lưu `null`); Glossary PRD 1.10; `ws-ms-calculation.md` (kỳ ra sold / gmv = 0 không ghi Solr) ↔ US-09, EC-11; FL-01 bước 1 → 7b, FL-03.

## Open Actions

| ID | File | Hành động cần làm | Owner | Severity | Trạng thái |
|---|---|---|---|---|---|
| A-01 | `eci-data-processing.md` · `07-F01 BR-25` | Xác nhận trần Product ID / sync request; ghi vào context và BR-25 (E6-01) | BA | 🟡 | Đã sửa 16/10/2026 — PO xác nhận 1.000 Product ID / request; context mục 6, BR-25, US-06-AC-07 (07-F01 0.8) |
| A-02 | `PRD-07 S6` | Thêm cột `Sync Mode` vào câu Report Synchronization (C1-01) | BA | 🔵 | Đã sửa 19/10/2026 — PRD 1.5 ý (6) |
| A-03 | `07-F01 S5.2` | `sync.modeNote` ghi dùng lại key `ui.sync_mode.lock_note` của 02-F01 (L7-01) | BA | 🔵 | Backlog — PO chọn để Dev đối chiếu ở technical spec (19/10/2026) |
| A-04 | — | US-08 giữ actor Dev / Data (C3-01) | BA | 🔵 | Đề xuất giữ nguyên |
| A-05 | `07-F02` | Cross-review incremental khi có 07-F02 (E1-01) | BA | 🔵 | Backlog |
| A-06 | `EcomHeat/specs/SPEC-INDEX.md` | Cập nhật dòng initiative 07 và 07-F01: vẫn ghi PRD 1.3, FRD Draft 0.2, "S6–S8 chờ us-generate" và 3 việc treo đã đóng — ngoài 23 chiều | BA | 🔵 | Đã sửa 19/10/2026 — bảng feature và đoạn ghi chú initiative 07 theo FRD 0.9, review vòng 4, cross-review lần 2 |
| A-07 | `PRD-07 S7` | Mục tiêu 07-F01 thêm đường value xuống record qua job tính WS/MS và `Sync All Fields` (C1-02) | BA | 🔵 | Đã sửa 19/10/2026 — PRD 1.5 ý (6) |
| A-08 | `PRD-07 S9` | Dòng *Data* thêm Sync industry (L7-02) | BA | 🔵 | Đã sửa 19/10/2026 — PRD 1.5 ý (6) |
| A-09 | `PRD-07 S6` | Chữ "export" trong câu hiển thị value Number: bỏ đi (a) hoặc đưa Data Export vào scope 07-F02 (b) (C1-03) | BA | 🔵 | Đã sửa 21/10/2026 — hướng (a), PRD 1.7 ý (1) |
| A-10 | `PRD-07` header | Dòng *FRD / Feature Spec* đổi 07-F01 "Ready for Review 1.0 (19/10/2026)" → 1.1 (21/10/2026) — ngoài 23 chiều | BA | 🔵 | Đã sửa 21/10/2026 — PRD 1.7 ý (2); FRD 07-F01 header `PRD Ref` trỏ record 1.7, SPEC-INDEX ghi PRD 1.7 |
| A-11 | `PRD-07 S6` | Đổi nhóm `Dynamic field` mới → `Segmentation` (C5-01) | BA | 🔵 | Đã sửa 01/12/2026 — PRD 1.11 |
| A-12 | `07-F01` EC-08 · BR-04 · US-01-AC-08 · US-08-AC-03 | Ghi fallback tooltip `Sync Only Segmentation` vào EC-08, BR-04 tính 5 chỗ, thêm case kiểm (L3-01) | BA | 🟡 | Đã sửa 01/12/2026 — FRD 1.7 |
| A-13 | `PRD-07` header, S7 · `07-F01` header | Chuẩn hoá Status: PRD `Version 1.11` / `Ready for Review`, S7 07-F01 bỏ "— Phase 0", FRD `Ready for Review` — ngoài 23 chiều | BA | 🔵 | Đã sửa 01/12/2026 — BA confirm |
| A-14 | `SPEC-INDEX.md` | Dòng 07-F01 và ghi chú initiative 07 lên PRD 1.11 / FRD 1.7 Ready for Review, 70 message key, 77 AC — ngoài 23 chiều | BA | 🔵 | Đã sửa 01/12/2026 |
| A-15 | `07-F01` | Review FRD incremental bản 1.2 → 1.6 đạt 10/10 trước khi đổi Status | BA | — | Đã xong 01/12/2026 — vòng 6: 9/10 → 10/10 ở FRD 1.7 |
| A-16 | `_cross-review-PRD-07.md` · `eci-data-processing.md` | Header report lên PRD 1.11 / FRD 1.7; FL-01 bước 7b đổi tên mode và trần 5.000; context mục 6 ghi `Sync Only Segmentation` áp lock (BR-24). Khi viết 07-F02: giữ Number không giới hạn số lẻ tới BigQuery / Looker Enfa (PRD S6) | BA | 🔵 | Đã sửa 01/12/2026; phần 07-F02 nối vào A-05 |

---

## Lịch sử review

| Lần | Ngày | Blocker | Warning | Trạng thái |
|---|---|---|---|---|
| 1 | 13/10/2026 | 0 | 1 | Open — chờ BA xác nhận E6-01 |
| — | 16/10/2026 | 0 | 0 | Sửa E6-01 theo hướng (a). Chưa re-review incremental phần 07-F01 đổi ở bản 0.7 – 0.8 |
| 2 | 19/10/2026 | 0 | 0 | Incremental (PRD 1.5, FRD 0.9) — đạt done-bar; 2 🔵 mới (`C1-02`, `L7-02`) |
| — | 19/10/2026 | 0 | 0 | Walkthrough: sửa `C1-01`, `C1-02`, `L7-02` vào PRD 1.5 và SPEC-INDEX (`A-06`); `L7-01` để backlog. Còn backlog `A-03`, `A-04`, `A-05` |
| 3 | 21/10/2026 | 0 | 0 | Incremental (PRD 1.6, FRD 1.1) — đạt done-bar; 1 🔵 mới (`C1-03`) + 1 việc dọn header PRD (`A-10`) |
| — | 21/10/2026 | 0 | 0 | Walkthrough: sửa `C1-03` theo hướng (a) và `A-10` vào PRD 1.7; FRD 07-F01 `PRD Ref` → 1.7. Còn backlog `A-03`, `A-04`, `A-05` |
| 4 | 01/12/2026 | 0 | 1 | Incremental (PRD 1.7 → 1.10, FRD 1.1 → 1.6; mốc `97af40b7` → `5a6e3cca`) — đạt done-bar. Sửa `L3-01`, `C5-01`, `A-13` → `A-16` cùng ngày (PRD 1.11, FRD 1.7); PRD-07 và 07-F01 đổi `Ready for Review` (BA confirm) |

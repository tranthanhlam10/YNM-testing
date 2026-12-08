# Dynamic Field (EcomHeat) — Tổng hợp tài liệu Dev (technical specs)

> Bản gộp nguyên văn từ `product-ai-docs`, nhánh `feature/dynamic-field-dev` (commit `f8e94d9c`), thư mục `EcomHeat/specs/07-dynamic-field/technical-specs/`. Không chỉnh sửa nội dung, chỉ đổi đường dẫn link tương đối: link giữa các tài liệu dev → nhảy trong file; link tới PRD-07 / FRD 07-F01 → [dynamic-field-ba-docs.md](dynamic-field-ba-docs.md); còn lại → link GitLab.
> File đính kèm (copy nguyên bản): [_task-breakdown.xlsx](_attachments/_task-breakdown.xlsx) · [_tech-presentation.html](_attachments/_tech-presentation.html)
> Ngày tổng hợp: 07/12/2026

## Mục lục

- [Phần 1 — README — TDU plan & ma trận FRD ↔ TDU](#dev-readme)
- [Phần 2 — Architecture](#dev-architecture)
- [Phần 3 — TDU dynamic-field-foundation — overview](#dev-packages-dynamic-field-foundation-overview)
- [Phần 4 — TDU dynamic-field-foundation — sl-api-migrates](#dev-packages-dynamic-field-foundation-sl-api-migrates)
- [Phần 5 — TDU dynamic-field-foundation — solr-schemas](#dev-packages-dynamic-field-foundation-solr-schemas)
- [Phần 6 — TDU dynamic-field-product-management — overview](#dev-packages-dynamic-field-product-management-overview)
- [Phần 7 — TDU dynamic-field-product-management — social-listening-api](#dev-packages-dynamic-field-product-management-social-listening-api)
- [Phần 8 — TDU dynamic-field-product-management — eca-tool](#dev-packages-dynamic-field-product-management-eca-tool)
- [Phần 9 — TDU dynamic-field-product-management — ynm-ecomheat](#dev-packages-dynamic-field-product-management-ynm-ecomheat)
- [Phần 10 — TDU dynamic-field-report-sync — overview](#dev-packages-dynamic-field-report-sync-overview)
- [Phần 11 — TDU dynamic-field-report-sync — social-listening-api](#dev-packages-dynamic-field-report-sync-social-listening-api)
- [Phần 12 — TDU dynamic-field-report-sync — eca-tool](#dev-packages-dynamic-field-report-sync-eca-tool)
- [Phần 13 — TDU dynamic-field-report-sync — ynm-eca](#dev-packages-dynamic-field-report-sync-ynm-eca)
- [Phần 14 — TDU dynamic-field-report-sync — ynm-ecomheat](#dev-packages-dynamic-field-report-sync-ynm-ecomheat)
- [Phần 15 — TDU dynamic-field-wsms-snapshot — overview](#dev-packages-dynamic-field-wsms-snapshot-overview)
- [Phần 16 — TDU dynamic-field-wsms-snapshot — ynm-eca](#dev-packages-dynamic-field-wsms-snapshot-ynm-eca)
- [Phần 17 — Task breakdown](#dev-task-breakdown)
- [Phần 18 — Lệch code ↔ business specs](#dev-code-vs-business-gaps)
- [Phần 19 — Tech review](#dev-tech-review)

---

<a id="dev-readme"></a>

# Phần 1 — README — TDU plan & ma trận FRD ↔ TDU

> Nguồn: [README.md](https://git.portal.younetmedia.com/YNM/product-ai-docs/-/blob/feature/dynamic-field-dev/EcomHeat/specs/07-dynamic-field/technical-specs/README.md)

# Technical specs — 07-dynamic-field

| Thuộc tính | Giá trị |
| ---------- | ------- |
| Initiative | `07-dynamic-field` |
| Layout | TDU |
| Business specs | [../business-specs/](https://git.portal.younetmedia.com/YNM/product-ai-docs/-/blob/feature/dynamic-field-dev/EcomHeat/specs/07-dynamic-field/business-specs) |
| Lệch code ↔ business specs | [_code-vs-business-gaps.md](#dev-code-vs-business-gaps) — báo BA / PM |
| Status | Draft |

Layout: TDU

## TDU plan

Status: confirmed

| TDU slug | Owner team | Child kinds | FRD cover | Repo dự kiến | Phụ thuộc TDU | Ghi chú |
| -------- | ---------- | ----------- | --------- | ------------ | ------------- | ------- |
| `dynamic-field-foundation` | `application` | `general` | 07-F01: bảng *Kiểu field & quy tắc nhận value*, BR-04, BR-18, BR-21 · US-08 | `sl-api-migrates`, `solr-schemas` | — | Ship trước. MySQL: định nghĩa field, seed 4 field go-live (lịch sử thao tác ở audit log Mongo sẵn có — chốt BA 30/11/2026; trạng thái job dùng lại `trackers`). Solr: value dynamic field trên `product_items`, `product_item_weekly`, `product_item_monthly` (+ `th_`). Validator value: chỉ FE `eca-tool` + bộ test case dùng chung (chốt B5 — [_code-vs-business-gaps.md](#dev-code-vs-business-gaps)) — hiện trạng & hướng ở [overview §6](#dev-packages-dynamic-field-foundation-overview) |
| `dynamic-field-product-management` | `application` | `http_api`, `fe_ui`, `general` | 07-F01: BR-01 → BR-20 · US-01 → US-05, US-07 · BR-21 / US-08 (API nội bộ tạo / xóa field) | `social-listening-api`, `eca-tool`, `ynm-ecomheat` (worker job nền) | `dynamic-field-foundation` | Cột, bộ lọc, ghi từng PI, `Set` / `Clear` hàng loạt, job nền ≥ 1.000 PI, ô `Progress`, popup chi tiết PI, chia lại panel `Filter By` (FRD S8) |
| `dynamic-field-report-sync` | `application` | `http_api`, `fe_ui`, `general` | 07-F01: BR-22 → BR-27 · US-06, US-09 (phần BR-27) · BR-04 / EC-08 (tooltip `Sync Only Segmentation`) | `social-listening-api`, `eca-tool`, `ynm-eca` (consumer `app.eci.trigger.report_synchronization` — `services/k8s-job-trigger`), `ynm-ecomheat` (Analysis Report) | `dynamic-field-foundation` · `dynamic-field-product-management` (`GET eca/dynamic-fields` cho tooltip) | Sync Mode `Sync Only Segmentation`, cột + bộ lọc `Sync Mode`; `Sync All Fields` và Analysis Report approve ghi thêm value dynamic field; cổng lock 02-F01 |
| `dynamic-field-wsms-snapshot` | `application` | `data_pipeline` | 07-F01: BR-28, BR-29 · US-09 (phần BR-28, BR-29) | `ynm-eca` (job `ws-ms-calculate-pi-histories`, team Data Pipeline); Sync industry: `ynm-eca` `jobs/loader` → `services/load-data-by-message-queue` (Data Team, phụ thuộc ngoài) | `dynamic-field-foundation` | App làm trong repo của team Data Pipeline (PRD-07 S11 #27). BR-29 là **phụ thuộc ngoài** do Data Team sở hữu — chỉ verify, không code App; không tính vào Ready for Dev của TDU (chốt đề xuất 27/11/2026, [overview §6](#dev-packages-dynamic-field-wsms-snapshot-overview)) |

**Đợt 1 chỉ release VN** (chốt 07/12/2026). Danh sách dynamic field có thể khác nhau giữa các quốc gia — [architecture.md §2 *Quốc gia*](#dev-architecture).

07-F02 (Label Migration & Downstream, Phase 1) chưa có FRD — chưa đưa vào plan.

## Ma trận FRD ↔ TDU

| FRD | BR / US in-scope | TDU (`packages/…`) | File repo chính | Ready for Dev |
| --- | ---------------- | ------------------ | --------------- | ------------- |
| `07-F01` | bảng *Kiểu field & quy tắc nhận value*, BR-04, BR-18, BR-21 · US-08 | `dynamic-field-foundation` | `sl-api-migrates.md`, `solr-schemas.md` | No |
| `07-F01` | BR-01 → BR-20 · US-01 → US-05, US-07 · BR-21 / US-08 (API nội bộ tạo / xóa field) | `dynamic-field-product-management` | `social-listening-api.md`, `eca-tool.md`, `ynm-ecomheat.md` | No |
| `07-F01` | BR-22 → BR-27 · US-06, US-09 (phần BR-27) · BR-04 / EC-08 (tooltip `Sync Only Segmentation`) | `dynamic-field-report-sync` | `social-listening-api.md`, `eca-tool.md`, `ynm-eca.md`, `ynm-ecomheat.md` | No |
| `07-F01` | BR-28, BR-29 · US-09 (phần BR-28, BR-29) | `dynamic-field-wsms-snapshot` | `ynm-eca.md` · BR-29: phụ thuộc ngoài Data Team (verify) | No |

07-F02 (Phase 1) chưa có FRD — chưa vào ma trận. TDU orphan: không có.

---

<a id="dev-architecture"></a>

# Phần 2 — Architecture

> Nguồn: [architecture.md](https://git.portal.younetmedia.com/YNM/product-ai-docs/-/blob/feature/dynamic-field-dev/EcomHeat/specs/07-dynamic-field/technical-specs/architecture.md)

# Technical architecture — 07-dynamic-field (tổng quan initiative)

> File **root** `technical-specs/architecture.md` — SoT kiến trúc cho **toàn bộ**
> FRD / TDU của initiative. Không nhầm với `architecture.md` optional trong
> folder FRD, cũng không nhầm với `packages/<tdu>/overview.md`.

| Thuộc tính | Giá trị |
| ---------- | ------- |
| Product | EcomHeat |
| Initiative | `07-dynamic-field` |
| Layout | TDU |
| Phạm vi Feature ID | 07-F01 (Phase 0) · 07-F02 (Phase 1 — chưa có FRD) |
| Document version | 0.1 |
| Date | 26/11/2026 |
| Author | tanhtt + Claude (AI) |
| PRD | [PRD-07](dynamic-field-ba-docs.md#prd-07) |
| Status | Draft |

> Behaviour, BR / EC / AC nằm ở FRD [07-F01](dynamic-field-ba-docs.md#frd-07-f01). File này chỉ mô tả luồng tổng, ranh giới repo và contract dùng chung giữa các TDU. Chi tiết từng repo nằm ở child spec trong `packages/<tdu>/`.
>
> Mọi `[TBD - cần Dev xác nhận]` là quyết định **kỹ thuật** chưa chốt — không phải nghiệp vụ còn mở.
>
> **Tên gọi** (FRD 1.3 / PRD-07 1.9, 25/11/2026): trên **UI** gọi là **Segmentation** — nhóm cột / nhóm bộ lọc `Segmentation`, `Set Segmentation`, `Clear Segmentation value`, `View segmentation detail`, Sync Mode `Sync Only Segmentation`. Khái niệm nghiệp vụ và tên kỹ thuật vẫn là **dynamic field** (tên TDU, bảng định nghĩa field, Solr field `dynamic_field_*`, hằng số code như `ONLY_DYNAMIC_FIELDS`) — Dev đổi tên code hay không: [TBD - cần Dev xác nhận].

---

## 1. Mục tiêu

- **Problem to solve:**
  - ECI Data (~11 người) dùng **nhóm label** cho thuộc tính đơn trị của Product Item (Pack Size ~900 label). Hệ thống không chặn PI gắn > 1 label cùng nhóm; QC mất ~nửa ngày / nhóm.
  - Label không ép kiểu, nên không lọc theo khoảng được. Report phải convert label thành cột, ~200 PI lỗi / category / đợt.
  - 07-F01 thêm **dynamic field** có kiểu Number / Text. Mỗi PI giữ **tối đa 1 value / field**. Value ghi được từng PI hoặc hàng loạt ≤ 50.000 PI, rồi đi xuống PIW / PIM qua các luồng ghi đang chạy và Sync Mode mới `Sync Only Segmentation`.
- **NFR đã chốt** (FRD S4, PM chốt 12/10/2026 — Dev Lead nghiệm thu trên staging, không tự nới số): xem §6.
- **Technical scope IN (Phase 0 — 07-F01):**
  - Định nghĩa dynamic field (kiểu, thứ tự tạo) + 4 field go-live **của VN**: `Pack Size` · `Base Size` · `Bundle` (Number) · `Pack Type` (Text).
  - Lưu value trên PI; lọc theo khoảng số / chứa chuỗi / chưa gắn value.
  - Ghi value từng PI và hàng loạt (`Set` / `Clear`): < 1.000 PI ghi ngay, ≥ 1.000 PI chạy job nền.
  - Luật nhận value dùng chung cho FE và migration 07-F02. SL-API không kiểm value — chốt B5 ([`_code-vs-business-gaps.md`](#dev-code-vs-business-gaps)).
  - Lịch sử thao tác + popup chi tiết PI.
  - Report Synchronization: Sync Mode `Sync Only Segmentation`; `Sync All Fields` ghi thêm value dynamic field.
  - Job tính WS/MS chụp value vào kỳ mới tính; Sync industry (chiều 1) chép value khi được chỉ định — phụ thuộc ngoài do Data Team sở hữu, chỉ verify, ngoài Ready for Dev (chốt đề xuất 27/11/2026).
  - Chia lại panel `Filter By` của Product Management (FRD S8).
- **Technical scope OUT:**
  - **Thái Lan và các quốc gia khác** — đợt 1 chỉ release VN (chốt 07/12/2026). Điều kiện mở TH: §2 *Quốc gia*.
  - Màn hình tạo / sửa / xóa field. Đội vận hành mở và xóa field qua API nội bộ `eca/dynamic-field-definitions` (01/12/2026), không có UI — [social-listening-api.md §4.8](#dev-packages-dynamic-field-product-management-social-listening-api) (BR-04, BR-21).
  - Min–max riêng theo field; sort theo dynamic field; snapshot tuần / tháng trên popup chi tiết PI.
  - Hủy job nền (không có `Cancel`); push realtime xuống trình duyệt.
  - Label Migration, extraction Nestle / Danone, Looker Enfa — **07-F02 (Phase 1)**.

---

## 2. Context & constraints

- **Hệ sinh thái hiện có** (đã đối chiếu code 25/11/2026, nhánh `development`):
  - **PI master:** Solr `product_items` / `th_product_items` ([data model](https://git.portal.younetmedia.com/YNM/product-ai-docs/-/blob/feature/dynamic-field-dev/_context/data-models/solr/product-items.md)). Schema chưa có `<dynamicField>` nào.
  - **VN và TH là 2 deployment riêng, chung 1 Solr instance** (chốt 07/12/2026, đối chiếu branch `master_eca_thailand` của `social-listening-api` và `master_thailand` của `ynm-ecomheat`). Khác nhau bằng cấu hình, code không rẽ nhánh theo thị trường:

    | | VN | TH |
    |---|---|---|
    | Solr PI | `product_items` | `th_product_items` |
    | MySQL định nghĩa field | `eca_reports` | `th_eca_reports` |
    | MySQL `trackers`, `permissions` | `monitoring_app_new` | `th_monitoring_app_new` |
    | Mongo audit log (production) | `ecomheat_production` | `th_ecomheat_production` |
    | Queue job nền (đề xuất) | `ecomheat.dynamic_field_bulk` | `th.ecomheat.dynamic_field_bulk` |

    **Quốc gia (chốt 07/12/2026):**

    - **Đợt 1 chỉ release VN.** PRD-07 và FRD 07-F01 không nhắc tới quốc gia. 07-F01 có áp dụng cho TH không: [TBD - cần BA xác nhận].
    - **Danh sách dynamic field có thể khác nhau giữa các quốc gia.** VD: VN có 4 field go-live theo FRD; TH có thể không có 4 field này mà dùng các field khác. Vì vậy:
      - Code (API, FE, worker, sync, job WS/MS) **không** viết cứng tên hay số lượng field. Luôn đọc bảng định nghĩa field hoặc pattern Solr `dynamic_field_*`.
      - Seed 4 field go-live **chỉ chạy ở VN**, tách file migration riêng với DDL ([sl-api-migrates.md §5](#dev-packages-dynamic-field-foundation-sl-api-migrates)).
      - Field cùng tên ở 2 quốc gia là 2 field độc lập, có thể khác kiểu.
    - **Điều kiện mở TH:**
      1. BA xác nhận phạm vi và danh sách field của TH.
      2. Có cổng lock industry (02-F01) cho BR-24: branch SL-API của TH chưa có code này (kiểm 07/12/2026). Hoặc BA chấp nhận TH sync không qua lock.
      3. Kiểm DB đích của migration TH ([sl-api-migrates.md §7 #7](#dev-packages-dynamic-field-foundation-sl-api-migrates)).
      4. Queue job nền riêng cho TH (bảng trên).

    Hệ quả: danh sách field, job nền, lịch sử và thao tác tạo / xóa field của VN và TH **độc lập**. Tên DB / collection trong các tech spec ghi theo VN; TH dùng tên tương ứng ở bảng này.
  - **PIW / PIM:** Solr `product_item_weekly` / `product_item_monthly` (schema `product_item_time_range` / `th_product_item_time_range`). Record chụp thông tin PI lúc tính.
  - **Job tính WS/MS:** `ynm-eca` `jobs/ws-ms-calculate-pi-histories` — tính trên ClickHouse, ghi Solr PIW / PIM ([`ws-ms-calculation.md` §7](https://git.portal.younetmedia.com/YNM/product-ai-docs/-/blob/feature/dynamic-field-dev/_context/products/ecomheat/ws-ms-calculation.md)). Team Data Pipeline sở hữu; phần chụp dynamic field do App làm (PRD-07 S11 #27).
  - **Report Synchronization:** request lưu Mongo `report_synchronizations` (`social-listening-api`); SL-API gửi message vào queue `app.eci.trigger.report_synchronization`; consumer `ynm-eca` `services/k8s-job-trigger` ghi PIW / PIM; callback `synced` về `ynm-ecomheat` `services/api`. Chi tiết: [`packages/dynamic-field-report-sync/overview.md`](#dev-packages-dynamic-field-report-sync-overview) §6.
  - **Cổng lock Restricted Industries** ([02-F01](https://git.portal.younetmedia.com/YNM/product-ai-docs/-/blob/feature/dynamic-field-dev/EcomHeat/specs/02-lock-industry-sync/02-F01-exclude-locked-industries-sync.md)): `buildIndustryLockPlan` trong SL-API, lọc theo `industry_id` của record PIW / PIM.
  - **Product Management** (`eca-tool`): Column picker, panel `Filter By`, Edit Mode, chọn PI hàng loạt (trần 50.000), ô `Progress`.
  - **Tiền lệ job nền** (03-F01): worker NestJS trong `ynm-ecomheat` `workers/`, RabbitMQ, bảng MySQL `trackers`.
  - **Quyền:** `Can view product item management` · `Can edit product item` — không thêm quyền nghiệp vụ mới (BR-01). Riêng API nội bộ `eca/dynamic-field-definitions` có 2 quyền vận hành `create` / `delete-any` do migration tạo, gán role sau (chốt 07/12/2026).
- **Ràng buộc** (từ FRD):
  - **1 PI = tối đa 1 value / field** ở tầng cấu trúc dữ liệu (BR-18).
  - **Last-write-wins**, không cảnh báo (BR-18, EC-04). Mỗi lần đổi value → 1 dòng lịch sử (BR-19); ghi giống value cũ → không ghi (BR-10).
  - Lượt < 1.000 PI ghi **một** update request Solr, không ghi bù — lệch EC-03, chốt BA giữ hành vi cũ (mục B1, [`_code-vs-business-gaps.md`](#dev-code-vs-business-gaps)). Lượt ≥ 1.000 PI ghi theo chunk, giữ phần đã ghi khi `Failed`.
  - Job nền thử lại như consumer Report Sync: không treo, không trần thời gian — lệch EC-01, EC-02 (mục B2, B3).
  - Phạm vi PI **chốt lúc bấm xác nhận** (BR-12). PI bị xóa / archive → bỏ qua, không `Failed` (EC-05). Ghi PI kèm `_version_: 1` → PI bị xóa giữa lúc đọc và lúc ghi không sinh doc rác.
  - Server **luôn** kiểm quyền trên mọi request ghi (BR-02). Value chỉ kiểm ở FE như các field đang có — chốt BA giữ hành vi cũ (mục B5, [`_code-vs-business-gaps.md`](#dev-code-vs-business-gaps)).
  - Danh sách field **một nguồn**, sort theo thứ tự tạo; field mới mở ở DB hiện từ lần nạp kế tiếp, **không cần release** (BR-04) → không hardcode field trong code / schema.
  - Xóa field chỉ khi 0 PI giữ value (BR-21); snapshot PIW / PIM và lịch sử cũ giữ nguyên.

---

## 3. System context (luồng tổng quan)

```mermaid
flowchart LR
  ECI([ECI Data member]) --> UI[eca-tool<br/>Product Management<br/>Report Synchronization]
  UI --> API[social-listening-api]
  API --> MY[(MySQL<br/>định nghĩa field<br/>· trạng thái job)]
  API -- event audit log --> MQA[[RabbitMQ<br/>ecomheat.audit_log_event]]
  MQA --> AUD[ynm-ecomheat<br/>AuditLogEventWorker]
  AUD --> MG[(Mongo<br/>audit_log_headers · values)]
  API -- đọc lịch sử --> MG
  API --> PI[(Solr product_items)]
  API -- job nền ≥ 1.000 PI --> MQ1[[RabbitMQ]]
  MQ1 --> WK[ynm-ecomheat worker]
  WK --> PI
  WK --> MY
  WK -- audit log ghi thẳng --> MG
  API -- sync request --> MQ2[[queue app.eci.trigger.<br/>report_synchronization]]
  MQ2 --> CS[ynm-eca<br/>k8s-job-trigger consumer]
  CS --> PIWM[(Solr PIW / PIM)]
  CS -- synced --> EH[ynm-ecomheat API]
  WS[ynm-eca job<br/>ws-ms-calculate-pi-histories] --> PIWM
  WS -. đọc value PI .-> PI
  DT([Data Team<br/>Sync industry chiều 1]) -.-> CS
```

| Luồng | TDU |
|---|---|
| Xem, lọc, ghi value từng PI / hàng loạt, job nền, chi tiết PI | [`dynamic-field-product-management`](#dev-packages-dynamic-field-product-management-overview) |
| `Sync Only Segmentation`, `Sync All Fields` ghi thêm value | [`dynamic-field-report-sync`](#dev-packages-dynamic-field-report-sync-overview) |
| Job tính WS/MS chụp value; Sync industry chiều 1 | [`dynamic-field-wsms-snapshot`](#dev-packages-dynamic-field-wsms-snapshot-overview) |
| Schema MySQL, Solr, luật nhận value | [`dynamic-field-foundation`](#dev-packages-dynamic-field-foundation-overview) — ship trước |

---

## 4. Ranh giới service / repo

| Repo / service | Vai trò trong initiative | TDU |
| -------------- | ------------------------ | --- |
| `sl-api-migrates` | DDL / seed MySQL: định nghĩa field, seed 4 field go-live (lịch sử ở audit log Mongo, trạng thái job dùng lại `trackers` — không DDL) (permission: 5 path màn hình không seed — hook kiểm quyền `eca/product-item` sẵn có, chốt đề xuất 27/11/2026; API nội bộ `eca/dynamic-field-definitions` — migration tạo 2 quyền `create` / `delete-any`, gán role sau, chốt 07/12/2026) | foundation |
| `solr-schemas` | Khai báo field lưu value dynamic field trên `product_items`, `th_product_items`, `product_item_time_range`, `th_product_item_time_range` | foundation |
| `social-listening-api` | API danh sách field, ghi value, xem trước số PI, hàng loạt, chi tiết + lịch sử, bộ lọc; Sync Mode mới + danh sách field theo mode | product-management, report-sync |
| `eca-tool` | UI Product Management (cột, bộ lọc, ô nhập, popup, ô `Progress`) và Report Synchronization (Sync Mode, cột + bộ lọc `Sync Mode`) | product-management, report-sync |
| `ynm-ecomheat` | Worker job nền ≥ 1.000 PI; Analysis Report approve gửi thêm dynamic field khi sync (chốt BA 30/11/2026); API nhận callback `synced` (không đổi) | product-management, report-sync |
| `ynm-eca` | Consumer report sync (dự kiến chỉ verify); job tính WS/MS chụp value | report-sync, wsms-snapshot |
| `ynm-eca` `jobs/loader` → `services/load-data-by-message-queue` (Sync industry, Data Team) | Phụ thuộc ngoài: Data Team thêm tên dynamic field vào mapper file của lần chạy và verify US-09-AC-06 — không code App | wsms-snapshot §4 *Phụ thuộc ngoài* (E1, E1b, E2), §6. Service ghi Solr từ queue đầu ra [TBD - cần Dev xác nhận] |

---

## 5. Data & contract cross-cutting

| Contract | Dùng bởi | Nguồn chi tiết |
|---|---|---|
| **Nguồn định nghĩa dynamic field** (tên, kiểu, thứ tự tạo, tên Solr field) — một nguồn duy nhất (BR-04) | API, worker, sync (dựng `fields`), job WS/MS, Sync industry | foundation `sl-api-migrates.md`; tên service / bảng [TBD - cần Dev xác nhận] |
| **Tên Solr field của dynamic field**: dạng `dynamic_field_<kiểu>_<code>` (vd `dynamic_field_number_pack_size`), dựng từ kiểu + cột `code` (mã từ tên field) lúc tạo, không đổi sau đó; không chứa `-`; trùng `code` với field đã có (kể cả đã xóa) thì chặn tạo; cùng tên trên PI và PIW / PIM; luôn liệt kê tên cụ thể, không wildcard | sync consumer, job WS/MS, bộ lọc | foundation overview §7 · solr-schemas §4.1 · report-sync overview §6.2a |
| **Cách khai báo trên Solr** (**chốt 26/11/2026**, định nghĩa field ở MySQL): `<dynamicField>` (`dynamic_field_number_*` → `double`, `dynamic_field_text_*` → field type mới không phân biệt hoa / thường — `string` sẽ làm lọc "chứa chuỗi" phân biệt hoa / thường, sai BR-06) trên 4 schema | mọi đường đọc / ghi Solr | foundation overview §7 — field type Text: [TBD - cần Dev xác nhận] |
| **Luật nhận value** (FRD bảng *Kiểu field & quy tắc nhận value*) + bộ test case dùng chung input → nhận / mã lỗi | `eca-tool`, migration 07-F02 (SL-API không kiểm — chốt B5) | foundation overview §6 |
| **Message report sync** (`filters`, `fields`, `lookupFilters`, kỳ tuần / tháng, `processId`, `hash`) — không đổi cấu trúc | SL-API → `ynm-eca` consumer | report-sync overview §6.1 |
| **Job nền ≥ 1.000 PI** (chốt 26/11/2026, theo mẫu Sync Request): API chốt tập ID, tạo `trackers` (đếm + trạng thái), chia chunk 200 ID → mỗi chunk một message; worker xử lý từng chunk | `social-listening-api` → `ynm-ecomheat` worker | product-management `social-listening-api.md` §4.5 · `ynm-ecomheat.md` §4 |
| **Lịch sử thao tác** — **Chốt BA 30/11/2026:** audit log Mongo sẵn có của PI (`audit_log_headers` + `audit_log_values`). Ghi sau khi ghi Solr thành công: API (ghi ngay) và migration 07-F02 publish `ecomheat.audit_log_event`; worker job nền ghi thẳng. Không chống trùng (giữ hành vi audit log hiện có); chấp nhận thiếu dòng khi lỗi giữa bước ghi Solr và ghi lịch sử, trùng dòng khi event giao lại; API chi tiết đọc Mongo | 3 đường ghi | product-management `social-listening-api.md` §3.6 · `ynm-ecomheat.md` §4.4 |

Mapping business field → tên cột / field Solr thật ghi vào FRD S9 và `_context/data-models/` (skill `yn-dev-data-models`) sau khi chốt — không lặp ở đây.

---

## 6. NFR & rủi ro kỹ thuật

| Hạng mục | Mục tiêu | Ghi chú |
| -------- | -------- | ------- |
| Lượt ghi ngay < 1.000 PI | Xác nhận → toast: P95 ≤ 5s ở 999 PI | FRD S4.1 |
| Job nền 50.000 PI | P50 ≤ 5 phút · P95 ≤ 15 phút (không tính thời gian chờ hàng đợi) | FRD S4.1 |
| Trần một lượt job nền | Không có — chốt BA giữ hành vi cũ (mục B3) | EC-02 — lệch FRD |
| Lỗi hạ tầng trong job nền | Chờ `failedIdleTimeout` rồi thử lại từ con trỏ, không giới hạn; không trạng thái treo (mục B2) | EC-01 — lệch FRD |
| Job song song | Trần = số chunk xử lý song song (`prefetchCount` × số pod worker), khởi điểm 11; job mới nằm chờ sau chunk của job trước (FIFO), tracker `PROCESSING` 0 % như mapping field — chốt đề xuất 27/11/2026; benchmark 11 job là mục test | EC-09 |
| Xem trước số PI (50.000 PI) | P95 ≤ 3s | BR-14, BR-15 |
| Lưu value 1 PI | P95 ≤ 2s | FRD S4.2 |
| Danh sách 100 dòng + lọc 4 field go-live, kho ≥ 1 triệu PI | P95 ≤ 3s | FRD S4.2 — phụ thuộc cách lưu Text trên Solr |
| Chi tiết PI (≤ 200 dòng lịch sử) | P95 ≤ 2s | BR-20 |
| Đồng thời | 11 ECI member không làm vượt các mốc trên | FRD S4.2 |
| Xóa field (API nội bộ) | Không re-index Solr: không đổi schema (pattern `<dynamicField>`), không ghi document PI vì chỉ xóa khi 0 PI còn value. Mỗi lượt: 2 lượt đếm + 1 soft commit + chờ 5 giây; mốc thời gian [TBD - cần Dev xác nhận]. Chi phí ghi Solr nằm ở bước gỡ value trước đó (job nền, cùng NFR) | BR-21 — `pm/api` §4.8 |
| Data freshness | Value thấy ở lần nạp lại kế tiếp — mọi lượt ghi dynamic field gửi `commitWithin=1000` (chốt đề xuất 27/11/2026); PIW / PIM chỉ đổi qua job WS/MS kỳ mới hoặc sync | FRD S4.1 |

**Rủi ro kỹ thuật:**

| Rủi ro | Ảnh hưởng | Hướng xử lý |
|---|---|---|
| Lọc "chứa chuỗi" trên field Text với kho ≥ 1 triệu PI | Có thể vượt P95 ≤ 3s | Field type mới + wildcard; benchmark trên staging, không đạt thì chuyển n-gram (foundation `solr-schemas.md`) |
| Job tính WS/MS ghi **nguyên doc** PIW / PIM | Tuần tính lại **có** chụp lại mapping, label và dynamic field (đã xác minh code 27/11/2026) — trái câu chữ BR-28 dòng 332, US-09-AC-05 | Theo luật cũ (A2), không xử lý riêng. BA sửa câu chữ BR-28 — wsms `ynm-eca.md` C7 #1 |
| `rangeNumber` dùng chung bị sửa (thêm `allowDecimal`) | Sửa sai làm đổi hành vi bộ lọc `Sell Price` / `Total Sold` | Tùy chọn mặc định tắt; test hồi quy 2 bộ lọc cũ (chốt BA 30/11/2026, mục A3 + B4) |
| Job nền thử lại không giới hạn, không trần thời gian | Job có thể kẹt không giới hạn thời gian, ô `Progress` không báo | Chốt BA giữ hành vi cũ (mục B2, B3) — theo dõi qua log |
| Không kiểm value ở server | Gọi API trực tiếp / migration 07-F02 có thể ghi value sai luật | Chốt BA giữ hành vi cũ (mục B5); migration 07-F02 tự chạy bộ test case FE |
| Không có Redis tracking thì `synced` dựa vào message cuối chạy sau cùng | Request có thể hiện `Synced` trước khi xong hết | Rủi ro sẵn có, mode mới thừa hưởng — không xử lý trong 07-F01 |
| `filter-parser.js` coi mọi mode khác `only_labels` là `all_fields` | Lọc `Sync All Fields` trả cả mode mới — lệch BR-26 | Chốt BA giữ hành vi cũ (mục B6) — không sửa |
| Job WS/MS do team Data Pipeline sở hữu, App làm phần chụp value | Lệch lịch release giữa 2 team | Chốt thứ tự ship trong wsms-snapshot |

---

## 7. Điểm vào theo layout

- **TDU (chuẩn chính):** `packages/<tdu>/` + ma trận FRD↔TDU trong [`README.md`](#dev-readme).
- Thứ tự ship đề xuất: `dynamic-field-foundation` → (`dynamic-field-product-management` ∥ `dynamic-field-report-sync` ∥ `dynamic-field-wsms-snapshot`).

---

<a id="dev-packages-dynamic-field-foundation-overview"></a>

# Phần 3 — TDU dynamic-field-foundation — overview

> Nguồn: [packages/dynamic-field-foundation/overview.md](https://git.portal.younetmedia.com/YNM/product-ai-docs/-/blob/feature/dynamic-field-dev/EcomHeat/specs/07-dynamic-field/technical-specs/packages/dynamic-field-foundation/overview.md)

# TDU overview — dynamic-field-foundation

| Thuộc tính | Giá trị |
| ---------- | ------- |
| Product | EcomHeat |
| Initiative | `07-dynamic-field` |
| TDU | `dynamic-field-foundation` |
| Layout | TDU |
| Owner team | `application` |
| Child kinds | `general` |
| FRD cover | 07-F01: bảng *Kiểu field & quy tắc nhận value*, BR-04, BR-18, BR-21 · US-08 (+ phần lưu trữ BR-19) |
| Phụ thuộc TDU | — (ship trước; TDU khác phụ thuộc gói này) |
| Root architecture | [architecture.md](#dev-architecture) |
| Document version | 0.1 |
| Date | 25/11/2026 |
| Status | Draft |

**Owner team** (một trong): `application` · `data_processing` · `data_crawler` · `rnd`  
**Child kinds** (checklist, có thể nhiều): `http_api` · `fe_ui` · `data_pipeline` · `crawler` · `ai_solution` · `general`

---

## 1. Phạm vi TDU

Gói nền: dựng **chỗ lưu** cho dynamic field để 3 TDU còn lại đọc / ghi. Không có màn hình, không có API nghiệp vụ.

- **IN:**
  - MySQL (`sl-api-migrates`):
    - Bảng **Dynamic Field Definition** (định nghĩa field): tên, kiểu Number / Text, thứ tự tạo, tên Solr field.
    - Seed 4 field go-live (chỉ VN — quốc gia khác có thể có danh sách field khác, [architecture.md §2](#dev-architecture)): `Pack Size` · `Base Size` · `Bundle` (Number) · `Pack Type` (Text).
    - Lịch sử thao tác (BR-19): **không** dựng bảng — Chốt BA 30/11/2026 dùng audit log Mongo sẵn có của PI (`audit_log_headers` + `audit_log_values`). Hợp đồng ở [social-listening-api.md §3.6](#dev-packages-dynamic-field-product-management-social-listening-api); ghi chú ở `sl-api-migrates.md` §4.2.
    - Trạng thái job nền: dùng lại `trackers` (đếm + trạng thái), không DDL; tập PI nằm trong message queue theo mẫu Sync Request (chốt 26/11/2026).
    - Permission (`sl-api-migrates.md` §4.4): 5 path màn hình **không** seed — kiểm quyền `eca/product-item` `read-any` / `update-any` sẵn có bằng hook ở `social-listening-api` (Chốt đề xuất 27/11/2026, Dev review). API nội bộ `eca/dynamic-field-definitions`: migration tạo 2 quyền `create` / `delete-any`, chưa gán role (chốt 07/12/2026).
  - Solr (`solr-schemas`): pattern `<dynamicField>` cho value Number / Text trên 4 configset PI và PIW / PIM (§7).
  - Hợp đồng validation value (§6) — tài liệu + bộ test case cho FE và migration 07-F02, code thuộc TDU khác. SL-API không kiểm value (Chốt BA 30/11/2026: giữ hành vi cũ — xem [_code-vs-business-gaps.md](#dev-code-vs-business-gaps) mục B5).
- **OUT:**
  - API đọc / ghi value, bộ lọc, job nền — `dynamic-field-product-management`.
  - Sync Mode mới — `dynamic-field-report-sync` (lưu trên Mongo `report_synchronizations`, không cần migration).
  - Job tính WS/MS — `dynamic-field-wsms-snapshot`.
  - Màn hình tạo / sửa / xóa field — FRD không có. Đội vận hành mở / xóa field qua API nội bộ `eca/dynamic-field-definitions` (01/12/2026) — [social-listening-api.md §4.8](#dev-packages-dynamic-field-product-management-social-listening-api) (BR-04, BR-21).
  - Label Migration — 07-F02.
- **Ship:** `sl-api-migrates` và `solr-schemas` deploy **trước** mọi TDU khác (thứ tự ở §4).

---

## 2. FRD / BR / US cover

| FRD | BR / US in-scope | Ghi chú |
| --- | ---------------- | ------- |
| [07-F01](dynamic-field-ba-docs.md#frd-07-f01) | bảng *Kiểu field & quy tắc nhận value*, BR-04, BR-18, BR-21 · US-08 | Theo TDU plan |
| 07-F01 | BR-19 (phần lưu trữ) | Lưu ở audit log Mongo sẵn có (Chốt BA 30/11/2026) — gói này không dựng gì; sửa entity / index Mongo ở `dynamic-field-product-management` (`ynm-ecomheat.md` §4.4). BR-01, BR-02 không cần gì ở gói này — kiểm quyền bằng hook ở API |

| BR / US | Gói này cung cấp |
|---|---|
| Bảng *Kiểu field & quy tắc nhận value* | Kiểu lưu: Number = `double` (15 chữ số có nghĩa), Text = chuỗi ≤ 255 ký tự; hợp đồng validation §6 |
| BR-04 — một nguồn danh sách field, sort theo thứ tự tạo, không cần release | Bảng Dynamic Field Definition + `<dynamicField>` Solr — mở field = thêm 1 dòng MySQL |
| BR-18 — 1 PI tối đa 1 value / field | Solr field `multiValued="false"` |
| BR-19 — lịch sử thao tác (gồm tài khoản hệ thống 07-F02) | Audit log Mongo sẵn có — không DDL. Migration 07-F02 gửi event `ecomheat.audit_log_event` theo cùng hợp đồng ([social-listening-api.md §3.6](#dev-packages-dynamic-field-product-management-social-listening-api)) |
| BR-21 — chỉ xóa field khi 0 PI giữ value | Quy trình xóa (kiểm Solr trước, rồi soft delete) — không làm bằng migration thuần |
| US-08 | Seed + quy trình mở / xóa field |

Nghiệm thu nghiệp vụ vẫn theo FRD. Tech coverage qua ma trận trong
[`../../README.md`](#dev-readme).

---

## 3. Repo & child specs

| Repo | Child kind | File child | Vai trò |
| ---- | ---------- | ---------- | ------- |
| `sl-api-migrates` | `general` | [sl-api-migrates.md](#dev-packages-dynamic-field-foundation-sl-api-migrates) | MySQL DDL / seed |
| `solr-schemas` | `general` | [solr-schemas.md](#dev-packages-dynamic-field-foundation-solr-schemas) | Solr schema `product_items`, PIW / PIM (+ `th_`) |

Mọi child phải đủ **Core sections** (C1–C7). Extension theo kind — xem
`ai-workflow/02-tech/02-write-tech-spec.md`.

---

## 4. Phụ thuộc & thứ tự

- Phụ thuộc TDU khác: — (ship trước; TDU khác phụ thuộc gói này)
- Quyết định chặn TDU khác: cách lưu value dynamic field trên Solr (mỗi field một Solr field riêng hay gom nested / JSON) quyết định consumer report sync `ynm-eca` có phải sửa không — xem [`../dynamic-field-report-sync/overview.md`](#dev-packages-dynamic-field-report-sync-overview) §6.3. Đề xuất: mỗi field một Solr field riêng, khai báo bằng `<dynamicField>` — xem §7.
- Contract shared: bảng MySQL mới → `_context/data-models/mysql/eca-reports/` (skill `yn-dev-data-models`) sau khi chốt tên; bộ test case validation → `../../shared-dynamic-field-validation.md` (đề xuất, §6.4).
- Thứ tự deploy:
  1. `solr-schemas`: thêm `<dynamicField>` vào 4 configset, reload collection. Thay đổi cộng thêm, không re-index.
  2. `sl-api-migrates` env `ynm_eca_reports`: tạo bảng định nghĩa field, rồi seed 4 field.
  3. `sl-api-migrates` env `monitoring_app_new`: migration tạo 2 quyền `eca/dynamic-field-definitions` · `create` / `delete-any` (không gán role). Phải chạy trước khi deploy API nội bộ.
  4. Deploy API / worker / FE của các TDU khác. 5 path màn hình không cần seed permission.
- Đợt 1 chỉ deploy VN (chốt 07/12/2026). Riêng bước 1 áp luôn schema TH. Mở TH sau: [sl-api-migrates.md §5](#dev-packages-dynamic-field-foundation-sl-api-migrates).
- Lý do thứ tự: API ghi Solr field chưa khớp pattern sẽ lỗi; seed field trỏ tới tên Solr field phải tồn tại.

---

## 5. NFR gói

| Hạng mục | Mục tiêu | Gói này đóng góp |
| -------- | -------- | ---------------- |
| Lọc danh sách PI 100 dòng, đủ 4 field go-live, kho ≥ 1 triệu PI | P95 ≤ 3s (FRD S4.2) | Solr field `indexed` + `docValues`; field type Text cho "chứa chuỗi" (`solr-schemas.md` §4.2) |
| Mở chi tiết PI ≤ 200 dòng lịch sử | P95 ≤ 2s (S4.2) | Index Mongo `audit_log_headers` `{ record_pk, table, created_at }` — `dynamic-field-product-management` `ynm-ecomheat.md` §4.4 |
| Job nền 50.000 PI | P50 ≤ 5 phút · P95 ≤ 15 phút (S4.1) | Không phụ thuộc gói này (lịch sử ghi Mongo ở worker) |
| Data freshness — thấy ở lần nạp lại kế tiếp | S4.1 | Soft commit Solr hiện 15s → mọi lượt ghi value dynamic field gửi `commitWithin=1000` (Chốt đề xuất 27/11/2026 (Dev review) — `solr-schemas.md` §3.4) |
| Mở field mới | Không cần release (BR-04) | `<dynamicField>` + 1 dòng MySQL |

Nghiệm thu số liệu: Dev Lead đo trên staging cùng TDU dùng gói này; không đạt thì quay lại PM, không tự nới số.

### 5.1 Khả năng mở rộng theo số field

PM hỏi 01/12/2026: số dynamic field tăng nhiều thì query có chậm không. Phân tích dưới đây dựa trên thiết kế, **chưa benchmark** — số đo ở mục *Đo kiểm*.

**Kết luận:** thời gian query phụ thuộc **số field trong một lượt lọc**, không phụ thuộc **tổng số field đang mở**. Rủi ro chính là bộ lọc Text "chứa chuỗi" — rủi ro này có sẵn từ 4 field go-live, không do số field tăng.

**Vì sao tổng số field không làm chậm query:**

- Mỗi dynamic field là một Solr field riêng, index riêng (§7). Query chỉ đọc index của field có trong điều kiện lọc. Mở 100 field mà lọc 2 field thì chi phí ≈ lọc 2 field khi chỉ có 4 field.
- Value thưa: PI chỉ có field khi đã gắn value. Chi phí index của một field tỉ lệ với số PI giữ value ở field đó.
- Lọc Number là range query trên `double` + `docValues` — cùng loại với bộ lọc giá, doanh số đang chạy.

**Thứ tăng theo số field:**

| Hạng mục | Tăng theo | Mức rủi ro | Hướng xử lý |
|---|---|---|---|
| Lọc Text "chứa chuỗi" (`*<chuỗi>*`) | Số value **khác nhau** của field đang lọc — không theo số field. `filterCache` đang tắt ([solr-schemas.md §3.4](#dev-packages-dynamic-field-foundation-solr-schemas)) → mỗi lượt tính lại | **Cao** | Đo NFR; không đạt thì đổi field type Text sang n-gram (index tăng) — [solr-schemas.md §3.3](#dev-packages-dynamic-field-foundation-solr-schemas) |
| Nhiều điều kiện dynamic field trong một lượt lọc | Mỗi điều kiện thêm 1 `fq` | Thấp với Number · trung bình khi nhiều điều kiện Text | Đo kịch bản 3 – 4 điều kiện cùng lúc |
| Response danh sách PI | Mỗi PI trả mọi field đang có value | Thấp — 100 dòng / trang | API chỉ trả cột user đang bật (`fl`) — [TBD - cần Dev xác nhận] |
| Sync PI → PIW / PIM, job WS / MS | Danh sách `fields` và doc ghi xuống dài thêm, tuyến tính | Thấp | Đo thời gian sync ở mốc ~50 field |
| Chi phí mỗi field trên Solr | Lucene giữ metadata từng field ở từng segment | Thấp ở quy mô dự kiến (≤ 64 field sau 5 năm); chỉ thành rủi ro khi lên hàng nghìn field | Trần số field (dưới) |
| UI (Column picker, panel `Filter By`, dropdown 2 popup) | Preload toàn bộ field (BR-04) | Thấp tới ~100 field | Không cần xử lý ở quy mô dự kiến |

**Quy mô dự kiến:** ước tính tăng 2 – 3 field / quý (PRD-07 S4 · FRD BR-04). Từ 4 field go-live → 12 – 16 field sau 1 năm, 44 – 64 field sau 5 năm.

**Biện pháp đề xuất:**

1. **Trần số field:** API nội bộ tạo field ([social-listening-api.md §4.8](#dev-packages-dynamic-field-product-management-social-listening-api)) chặn khi số field đang mở đạt trần, vd 100. Con số: [TBD - cần PO xác nhận]. Chưa đưa vào luồng tạo field cho tới khi PO chốt.
2. **Đo ở quy mô tương lai:** chạy NFR lọc (P95 ≤ 3s, kho ≥ 1 triệu PI) với ~50 field có value thực tế. Gồm 1 bộ lọc Text "chứa chuỗi" trên field có nhiều value khác nhau nhất, và kịch bản 3 – 4 điều kiện dynamic field cùng lúc.
3. **Chỉ trả cột đang bật:** API danh sách PI giới hạn `fl` theo cột user bật.
4. **`omitNorms="true"` cho field Text:** dynamic field không dùng để xếp hạng liên quan → bỏ norms, giảm bộ nhớ. Áp khi chốt field type ở [solr-schemas.md §4.2](#dev-packages-dynamic-field-foundation-solr-schemas) — [TBD - cần Dev xác nhận].
5. **Phương án dự phòng cho Text:** không đạt NFR thì đổi field type Text sang n-gram. Field Number không cần đổi.

**Đo kiểm:**

| Kịch bản | Mục tiêu | Trạng thái |
|---|---|---|
| Lọc 100 dòng, 4 field go-live, kho ≥ 1 triệu PI | P95 ≤ 3s | Đã có trong NFR gói (bảng trên) |
| Lọc 100 dòng, ~50 field có value, 1 bộ lọc Text "chứa chuỗi" + 3 điều kiện khác | P95 ≤ 3s | Mới — [TBD - cần Dev xác nhận] lịch đo |
| Sync PI → PIW / PIM với ~50 field | Thời gian sync tăng không quá ngưỡng [TBD - cần PM xác nhận] so với 4 field | Mới |

---

## 6. Validation value dynamic field — hiện trạng & hướng

Nguồn luật: FRD 07-F01, bảng *Kiểu field & quy tắc nhận value* (nguồn duy nhất cho ô bảng, popup `Set Segmentation`, migration 07-F02). Section này ghi hiện trạng code để Dev chọn cách triển khai — **không** thay luật FRD.

Khảo sát 25/11/2026 trên nhánh `development`: `eca-tool` (commit `8411b1a6c`) · `social-listening-api` (commit `302f4593d`).

### 6.1 Field Number đang có

| Field | Vị trí code | Hành vi hiện tại | Kiểm server |
|---|---|---|---|
| Price alert min / max (Price Monitoring) | `eca-tool` `modules/price-monitoring/components/PriceAlertForm/index.js` · `parseValidNumber` trong `modules/price-monitoring/functions.js` | Chỉ số nguyên, 1 – 1.000.000.000. Chặn phím không phải chữ số; xóa ký tự không phải chữ số; format lại có dấu phẩy ngăn hàng nghìn. `parseValidNumber` bỏ dấu phẩy rồi `parseInt` → `1.5` thành `1` | **Không.** SL-API lưu `alert_price_range` dạng `min\|\|\|max`, chỉ split khi đọc |
| Filter `Sell Price (lasted)` / `Total Sold (lasted)` (Product Management `Filter By`) | `eca-tool` `components/core/YnmCrud/YnmCrudSearch/index.js` (`rangeNumber`) · cấu hình ở `modules/product/containers/ListPage/index.js` | Bỏ ký tự ngoài chữ số và dấu chấm, **rồi bỏ luôn mọi dấu chấm** → chỉ số nguyên. Vượt trần thì kẹp về trần (922337203685477 / 2147483647), không báo lỗi. Chỉ kiểm min ≤ max. Hiển thị có dấu phẩy | Không |
| Filter `Number of Brand Suggested` | cùng trang, type `numberRange` | 0 – 1000; ngoài khoảng **báo lỗi** (`Min = 0 and Max value = 1000`), không kẹp | Không |
| Filter % abnormal disparity | `modules/board/components/FilterDropdown` | antd `InputNumber`, `min=1`, `handleAllowedKeys` chặn mọi phím trừ chữ số | — |

### 6.2 Field Text đang có

| Field | FE | API |
|---|---|---|
| Brand name | Yup `trim()` · `max(255)` · required | Ajv schema model: `name: string, minLength 1` — không trần độ dài, không danh sách ký tự |
| Label name | `maxLength: 255` | Chỉ `unique('name')` — không luật độ dài / ký tự |

Endpoint ghi PI (`eca/product-item` update · `many-update` · `mass-update`) không validate value — chỉ nhận ID tham chiếu (model, brand, category). SL-API có 2 cơ chế validate: Ajv qua `validateSchema(Model)` (`hooks/commons/validate-schema.js`) và Joi (chỉ `shop-sales-lookup` dùng trong ECA). `eca-tool/app/validators/` chỉ có validator mật khẩu.

### 6.3 Đối chiếu với luật dynamic field

| Luật 07-F01 | Hiện trạng | Hệ quả |
|---|---|---|
| Nhận số thập phân; dấu chấm là dấu thập phân | Mọi input số đều chỉ nhận số nguyên; `rangeNumber` xóa dấu chấm | **Ô nhập value** (ô bảng, popup): nhận số thập phân theo FRD — validator FE mới.<br>**Bộ lọc min / max: `rangeNumber` + tùy chọn mới `allowDecimal`** — Chốt BA 30/11/2026 ([_code-vs-business-gaps.md](#dev-code-vs-business-gaps) mục A3 + B4): nhận số thập phân, `1.5` giữ `1.5`, không làm tròn. Field khác (`Sell Price`, …) không bật → hành vi cũ. Chi tiết: product-management `eca-tool.md` §E2 |
| Không nhận dấu phẩy (`err.comma`) | Dấu phẩy là dấu ngăn hàng nghìn khi nhập và hiển thị | Ô nhập value: không nhận dấu phẩy theo FRD (`err.comma`).<br>Bộ lọc: dùng `rangeNumber` nên hiển thị dấu phẩy ngăn hàng nghìn như `Sell Price` — khớp màn hình, lệch FRD (mục A3) |
| Không chặn phím khi gõ; báo lỗi | Price alert và filter chặn phím (`handleAllowedKeys`, `onKeyDown`) | Khác có chủ ý — không dùng lại `handleAllowedKeys` |
| Bộ lọc min / max ngoài 0 – 1.000.000 → kẹp về biên, không báo lỗi | `Sell Price` / `Total Sold` cũng kẹp không báo lỗi | Khớp hành vi đang có — cấu hình trần `rangeNumber` = 1.000.000 cho field dynamic. Nhận số thập phân (mục B4, chốt BA 30/11/2026) |
| Value gõ ngoài khoảng → `err.range` | Price alert báo lỗi (`Maximum valid price is 1,000,000,000`) | Cùng pattern |
| Text: trim, tối đa 255 ký tự | Brand / label name: trim + 255 ở FE | Cùng quy ước, cùng trần |
| Text: danh sách ký tự cho phép, chặn value dạng số, thứ tự lỗi cố định | Chưa có field nào | Mới hoàn toàn |
| Server kiểm value | Chưa có field value nào được kiểm ở server | **Giữ nguyên — SL-API không kiểm** (Chốt BA 30/11/2026: giữ hành vi cũ — xem [_code-vs-business-gaps.md](#dev-code-vs-business-gaps) mục B5). Gọi API trực tiếp hoặc migration 07-F02 có thể ghi value sai luật |

**Lỗi sẵn có trong code** (không do 07-F01; lưu ý nếu Dev sao chép):

- `formatterNumber` (`ListPage/functions.js`) và nhánh đầu của `onRangeNumberChangeValue` dùng `.replace(',', '')` — chỉ xóa dấu phẩy đầu tiên.
- `defaultFormatterNumber` trong `YnmCrudSearch` gán đè `result` mỗi dòng — chỉ `formatNumber(numStr)` cuối có tác dụng.

### 6.4 Hướng triển khai — kiểm ở FE

Chốt BA 30/11/2026: giữ hành vi cũ — xem [_code-vs-business-gaps.md](#dev-code-vs-business-gaps) mục B5: kiểm value **chỉ ở FE**, như các field đang có.

1. **FE (`eca-tool`):** module validator mới cho Number / Text (gợi ý đặt trong `app/validators/`) — dùng cho ô bảng và popup `Set Segmentation`. Bộ lọc Number dùng `rangeNumber` + `allowDecimal` (§6.3).
2. **API (`social-listening-api`):** **không** kiểm value — như endpoint ghi PI hiện tại. Không chọn Ajv / Joi.
3. **Bộ test case dùng chung:** bảng input → nhận / mã lỗi (`err.comma`, `err.negative`, `err.notNumber`, `err.range`, `err.tooLong`, `err.notText`, `err.invalidChars`), gồm ví dụ trong FRD (`-1,5` · `-5g` · `2000000.555` · `+5` · `1.500`) và ví dụ của tech spec (`0.1234567890123456789` — §6.5 · `20.000`). Validator FE và migration 07-F02 phải pass.

Worker job nền (`ynm-ecomheat`) không kiểm lại: value của lượt hàng loạt đã qua validator FE (BR-13).

Rủi ro đã chấp nhận: value sai luật vẫn ghi được nếu gọi API trực tiếp, hoặc migration 07-F02 không dùng bộ test case.

Quyết định mở: vị trí file bộ test case dùng chung (đề xuất `../../shared-dynamic-field-validation.md` nếu ≥ 2 TDU cùng dùng) — [TBD - cần Dev xác nhận].

### 6.5 Chuẩn hóa value Number khi xuất — Chốt đề xuất 27/11/2026 (Dev review)

Value Number lưu Solr kiểu `double`. JS `toString()` cho số rất nhỏ / rất lớn ra dạng mũ (`1e-7`), trái "dạng số tối giản" (bảng *Kiểu field & quy tắc nhận value*).

- **Độ chính xác lưu** — chốt 07/12/2026, giữ ở tech spec (FRD không ghi): `double` giữ **15 chữ số có nghĩa**, tính cả phần nguyên. Value dài hơn vẫn nhận; chữ số vượt bị làm tròn khi lưu, **không** báo lỗi (`0.1234567890123456789` → `0.123456789012346`). Xem [_code-vs-business-gaps.md](#dev-code-vs-business-gaps) *Đã chốt*.
- **Một quy tắc chung:** xuất dạng thập phân thường, **không bao giờ** dạng mũ; bỏ số 0 thừa cuối phần thập phân và dấu chấm thừa (`1500.50` → `1500.5`, `20.0` → `20`).
- Áp cho: hiển thị trên ô bảng, popup chi tiết PI (gồm value trong lịch sử BR-19 — audit log lưu số thô, chuẩn hóa lúc hiển thị), toast — cùng một dạng.
- FE (`eca-tool`), API (`social-listening-api`) và worker (`ynm-ecomheat`) dùng **cùng một helper** (cùng thuật toán + cùng bộ test case §6.4). Nơi đặt helper dùng chung — [TBD - cần Dev xác nhận].
- Test case bắt buộc: `0.0000001` → `0.0000001` · `1000000` → `1000000` · `1500.50` → `1500.5` · `0.1234567890123456789` → `0.123456789012346` (15 chữ số có nghĩa, không dạng mũ).

---

## 7. Lưu value dynamic field trên Solr — đề xuất

Khảo sát 25/11/2026 trên `solr-schemas` (commit `c630819`): schema `product_items` và `product_item_time_range` (schema của PIW / PIM) **chưa có** `<dynamicField>` nào — chỉ khai báo `<field>` cụ thể. Field type sẵn có ở cả 2 schema gồm `double`, `string`, `text_vi`.

| Phương án | Cách làm | Đánh giá |
|---|---|---|
| **A — khuyến nghị** | Thêm **một lần** 2 pattern `<dynamicField>`, vd `dynamic_field_number_*` → `double` (Number) và `dynamic_field_text_*` → field type mới lowercase, không bỏ dấu (Text — [solr-schemas.md §4.2](#dev-packages-dynamic-field-foundation-solr-schemas)), vào 4 schema: `product_items`, `th_product_items`, `product_item_time_range`, `th_product_item_time_range` | Mở field mới không phải sửa Solr — khớp BR-04 (field mới hiện từ lần nạp kế tiếp, không cần release) |
| B | Thêm một `<field>` cụ thể cho từng dynamic field ở 4 schema mỗi lần mở field | Mỗi field mới phải sửa schema — lệch BR-04 |

Quy tắc tên Solr field (dùng chung cho sync, xem [`../dynamic-field-report-sync/overview.md`](#dev-packages-dynamic-field-report-sync-overview) §6.2a): `dynamic_field_<kiểu>_<code>` — `<kiểu>` = `number` / `text`, `<code>` = cột `code` ở MySQL, dựng từ tên field (tiếng Anh) lúc tạo (vd `Pack Size` → `pack_size` → `dynamic_field_number_pack_size`); không chứa `-`; chốt lúc tạo, không đổi; trùng `code` với field đã có (kể cả đã xóa) thì chặn tạo; cùng tên trên PI và PIW / PIM. Chi tiết: [solr-schemas.md §4.1](#dev-packages-dynamic-field-foundation-solr-schemas).

**Đã chốt (26/11/2026):** phương án **A** — value lưu trên Solr theo pattern `dynamic_field_number_*` (Number) và `dynamic_field_text_*` (Text); **định nghĩa field lưu ở MySQL** (`sl-api-migrates`). Tên pattern đổi từ `df_n_*` / `df_t_*` ngày 01/12/2026 theo feedback PM: tên Solr field tường minh theo tên field, không theo `id`.

Quyết định mở — [TBD - cần Dev xác nhận]:

- Field Text phục vụ bộ lọc "chứa chuỗi" (BR-06): `string` phân biệt hoa thường, `text_vi` bỏ dấu — cả hai trái BR-06. Khuyến nghị field type mới (`KeywordTokenizer` + `LowerCase`) + wildcard; đo NFR trên kho ≥ 1 triệu PI, không đạt thì xét n-gram — [solr-schemas.md §3.3](#dev-packages-dynamic-field-foundation-solr-schemas). Không ảnh hưởng sync.

---

<a id="dev-packages-dynamic-field-foundation-sl-api-migrates"></a>

# Phần 4 — TDU dynamic-field-foundation — sl-api-migrates

> Nguồn: [packages/dynamic-field-foundation/sl-api-migrates.md](https://git.portal.younetmedia.com/YNM/product-ai-docs/-/blob/feature/dynamic-field-dev/EcomHeat/specs/07-dynamic-field/technical-specs/packages/dynamic-field-foundation/sl-api-migrates.md)

# Technical Spec — sl-api-migrates · 07-F01 Dynamic Field on Product Management & Sync

| Thuộc tính | Giá trị |
|-----------|--------|
| Repo | `sl-api-migrates` |
| Initiative | `07-dynamic-field` |
| Feature ID | 07-F01 |
| FRD | Dynamic Field on Product Management & Sync |
| Technical spec folder | `packages/dynamic-field-foundation` |
| Primary FRD / parent PRD | [07-F01](dynamic-field-ba-docs.md#frd-07-f01) · [PRD-07](dynamic-field-ba-docs.md#prd-07) |
| TDU | `dynamic-field-foundation` · [overview.md](#dev-packages-dynamic-field-foundation-overview) |
| Owner team | `application` |
| Child kind | `general` |
| Parent | [architecture.md](#dev-architecture) |
| Status | Draft |
| Date | 26/11/2026 |

> Stack: Knex.js · MySQL2 — 5 env trong `knexfile.js`: `ynm_eca_reports` · `monitoring_app_new` · `monitoring_app` · `monitoring_prompt` · `monitoring_keyword`.
>
> Conventions: `.specify/memory/constitution.md` · `.cursor/rules/knex-column-definitions.mdc` · tiền lệ SpecKit `specs/012-F01-label-validation-schema/` (03-F01).
>
> Khảo sát 26/11/2026: `sl-api-migrates` commit `cce5676` (branch đang checkout là feature branch khác; `origin/development` = `a963cab`). Dev đối chiếu lại trên `development` trước khi viết migration.

**Phân ranh giới:**

| Own trong repo này | Nằm repo khác |
|---------------------------|----------------------|
| DDL bảng Dynamic Field Definition<br>DML seed 4 field go-live<br>Permission: path màn hình dùng quyền `eca/product-item` sẵn có (không seed); API nội bộ `eca/dynamic-field-definitions` — migration tạo 2 quyền `create` / `delete-any`, chưa gán role (§4.4) | Schema Solr — [solr-schemas.md](#dev-packages-dynamic-field-foundation-solr-schemas)<br>Lịch sử thao tác — audit log Mongo sẵn có, không DDL MySQL (§4.2)<br>Code đọc / ghi value, job nền — TDU `dynamic-field-product-management`<br>Sync Mode — Mongo `report_synchronizations`, không cần migration |

---

## Table of contents

- [1. Scope](#1-scope)
- [2. Component map](#2-component-map)
- [3. Cross-cutting concerns](#3-cross-cutting-concerns)
- [4. Work items](#4-work-items)
- [5. Deployment & config](#5-deployment--config)
- [6. Verification & ops](#6-verification--ops)
- [7. Open questions](#7-open-questions)

---

## 1. Scope

### 1.1 IN

- **Dynamic Field Definition** (định nghĩa field) — nguồn duy nhất của danh sách field (BR-04): tên, kiểu Number / Text, thứ tự tạo, tên Solr field.
- **Seed 4 field go-live** (PRD-07 S11 #3): `Pack Size` · `Base Size` · `Bundle` — Number; `Pack Type` — Text.
- **Lịch sử thao tác** (BR-19): **không** DDL ở repo này — Chốt BA 30/11/2026 dùng audit log Mongo sẵn có của PI (§4.2).
- **Trạng thái job nền** (EC-05, EC-09): dùng lại `trackers`, không DDL — §4.3. EC-01, EC-02 không làm (Chốt BA 30/11/2026: giữ hành vi cũ — xem [_code-vs-business-gaps.md](#dev-code-vs-business-gaps) mục B2, B3).
- **Quyền** (BR-01, BR-02): **không** seed permission cho path màn hình — kiểm quyền `eca/product-item` `read-any` / `update-any` sẵn có bằng hook ở `social-listening-api` (Chốt đề xuất 27/11/2026, Dev review). Riêng API nội bộ `eca/dynamic-field-definitions`: migration tạo 2 quyền `create` / `delete-any` (§4.4).

### 1.2 OUT

- Schema Solr — [solr-schemas.md](#dev-packages-dynamic-field-foundation-solr-schemas).
- Logic validation value (Number / Text) — chỉ chạy ở FE `eca-tool`, SL-API không kiểm ([overview.md §6.4](#dev-packages-dynamic-field-foundation-overview) · [_code-vs-business-gaps.md](#dev-code-vs-business-gaps) mục B5); MySQL chỉ lưu.
- Xóa field (BR-21) bằng migration thuần — xóa phải kiểm Solr trước, xem §4.1 *Xóa field*.
- Bảng `eca_report_synchronizations` (`monitoring_app_new`) — tồn tại nhưng code API dùng Mongo; không đụng.

---

## 2. Component map

| Component | Path | Vai trò trong FRD | Runtime |
|-----------|------|---------------------------|---------|
| Migration ECA | `migrations/ynm_eca_reports/` (DB `eca_reports`) | Tạo bảng định nghĩa field + seed field (đề xuất — §4.1) | Knex CLI |
| Migration app | `migrations/monitoring_app_new/` | 1 migration tạo 2 quyền `eca/dynamic-field-definitions` · `create` / `delete-any` (§4.4) | Knex |
| SpecKit | `specs/NNN-<slug>/` (mẫu `specs/012-F01-label-validation-schema/`) | spec / plan / data-model / research | docs |

### 2.1 Cấu trúc thư mục (phần chạm FRD)

```text
sl-api-migrates/
├── knexfile.js
├── migrations/
│   ├── ynm_eca_reports/        # YYYYMMDDHHMMSS_<snake_name>.js — Knex sinh
└── specs/NNN-07-F01-dynamic-field-schema/   # mới (đề xuất)
```

### 2.2 Entry & chạy local

| Component | Lệnh dev | Entry / env |
|-----------|----------|-------------|
| `ynm_eca_reports` | `npm run migrate:make:eca_reports -- <name>` · `npm run migrate:up:eca_reports` | `config.mysql.ynm_eca_reports` |
| Rollback | `npx knex migrate:rollback --env <env>` | — |

---

## 3. Cross-cutting concerns

### 3.1 Quy ước bắt buộc của repo

- Constitution: forward-only; tên file theo timestamp Knex sinh; **một thay đổi logic / file**; docs ↔ spec ↔ migration khớp; config giống nhau giữa các env; mỗi đề xuất nêu DB bị ảnh hưởng, thứ tự chạy, lock, rollback.
- `knex-column-definitions.mdc`: mỗi chain cột trên **một dòng**, chỉ xuống dòng khi > 120 ký tự; không chạy `prettier --write` trên `migrations/`.
- Tiền lệ 03-F01 (`20260826015938_create_table_label_validations.js`): **không FK** sang DB khác (`users`, `trackers` ở `monitoring_app_new`); không khai `CHARSET` / `COLLATE` (theo default DB); comment đầu file nêu lý do các lựa chọn.

### 3.2 Data access

| Bảng | DB | Đọc / ghi bởi | Mục đích |
|---|---|---|---|
| Dynamic Field Definition (mới) | `eca_reports` | `social-listening-api` đọc (BR-04, sync `fields`) và ghi qua API nội bộ tạo / xóa field ([social-listening-api.md §4.8](#dev-packages-dynamic-field-product-management-social-listening-api)) | Danh sách field |
| `trackers` | `monitoring_app_new` | API tạo job, worker cập nhật | Trạng thái job nền |
| `permissions`, `role_permissions`, `roles` | `monitoring_app_new` | Đọc quyền `eca/product-item` sẵn có (BR-01, BR-02). Thêm quyền cho path API nội bộ `eca/dynamic-field-definitions` (§4.4) | Quyền |

Hiện trạng `trackers` (theo migration): `tracker_type` string tự do; `status` enum `INITIALIZING`, `PROCESSING`, `QUEUED`, `DONE`, `FAILED` (`QUEUED` thêm ở `20260501040000_add_queued_status_to_trackers.js`); có `loaded_count`, `processed_count`, `failed_count`, `impacted_count`, `remaining_count`, `processed_impacted_count`, `filters` JSON, `metadata` JSON, `current`. `_context/data-models/mysql/monitoring-app-new/trackers.md` còn ghi enum cũ (thiếu `QUEUED`) — cập nhật khi chạy `yn-dev-data-models`. Dynamic field **không** dùng `QUEUED` (theo mẫu mapping field — [social-listening-api.md §4.7](#dev-packages-dynamic-field-product-management-social-listening-api)): model SL-API, worker, FE chưa dùng; comment `LABEL_VALIDATION.js` ghi DB thật chưa có giá trị này.

---

## 4. Work items

> Tên bảng / cột dưới đây là **đề xuất**. Tên vật lý chốt trong SpecKit `data-model.md`, rồi đồng bộ FRD S9 + `_context/data-models/mysql/eca-reports/`.

### 4.1 Dynamic Field Definition — BR-04, BR-21, US-08

| Thuộc tính | Giá trị |
|------------|---------|
| Component | `migrations/ynm_eca_reports/` — 1 file DDL + 1 file DML seed |
| Runtime | Knex CLI |
| Trigger | Deploy |

#### Mục tiêu

Một bảng duy nhất cho danh sách field ở 5 chỗ của BR-04 và cho danh sách `fields` của sync. Mở field mới = thêm 1 dòng, không release.

#### Cột (đề xuất)

| Cột | Kiểu | Mục đích |
|---|---|---|
| `id` | INT UNSIGNED, increments | Khóa; **thứ tự tạo field** (BR-03, BR-04 sort theo đây) |
| `name` | VARCHAR(100), NOT NULL | Tên hiển thị (`Pack Size`). Chỉ tiếng Anh — ký tự ASCII |
| `code` | VARCHAR(100), NOT NULL, UNIQUE | **Cột mới.** Mã field dựng từ `name` lúc tạo: chữ thường, mỗi chuỗi ký tự ngoài `a-z0-9` → `_`, bỏ `_` đầu / cuối (`Pack Size` → `pack_size`). Dùng để kiểm field đã tồn tại — tra theo unique index, không phải chuẩn hóa `name` từng dòng. Unique tính cả dòng đã xóa mềm. **Không đổi** sau khi tạo |
| `data_type` | ENUM(`NUMBER`, `TEXT`) | Kiểu field — quyết định luật nhận value |
| `solr_field` | VARCHAR(150), NOT NULL, UNIQUE | Tên Solr field = `dynamic_field_<kiểu>_<code>`, vd `dynamic_field_number_pack_size` — dựng từ `data_type` + `code`, **không đổi** sau khi tạo. Quy tắc: [solr-schemas.md §4.1](#dev-packages-dynamic-field-foundation-solr-schemas). Độ dài: tiền tố tối đa 21 ký tự + `code` tối đa 100 ký tự |
| `created_by`, `created_at`, `updated_at` | | Audit |
| `deleted_at`, `deleted_by` | nullable | Xóa mềm (BR-21) |

- Trùng tên do unique trên `code` chặn (tính cả field đã xóa) — §7 #2 chốt theo hướng này.
- Không lưu min / max riêng từng field: khoảng 0 – 1.000.000 và trần 255 ký tự dùng chung mọi field cùng kiểu (bảng *Kiểu field & quy tắc nhận value*).

#### Seed 4 field go-live — chỉ VN

| `name` | `data_type` | `code` | `solr_field` |
|---|---|---|---|
| Pack Size | NUMBER | `pack_size` | `dynamic_field_number_pack_size` |
| Base Size | NUMBER | `base_size` | `dynamic_field_number_base_size` |
| Bundle | NUMBER | `bundle` | `dynamic_field_number_bundle` |
| Pack Type | TEXT | `pack_type` | `dynamic_field_text_pack_type` |

- Thứ tự insert = thứ tự trên (cột hiện theo thứ tự tạo — BR-03).
- `code` và `solr_field` ghi cùng lượt insert theo [solr-schemas.md §4.1](#dev-packages-dynamic-field-foundation-solr-schemas): `dynamic_field_number_<code>` cho Number, `dynamic_field_text_<code>` cho Text — khớp pattern Solr. Không phụ thuộc `id` → seed giống nhau ở mọi env của VN.
- Migration mở field mới ghi `code` và `solr_field` tường minh trong file, theo cùng quy tắc, để reviewer thấy đúng tên trước khi chạy.
- Migration DML riêng (một thay đổi logic / file), tách khỏi DDL tạo bảng: quốc gia khác dùng chung DDL nhưng có thể có danh sách field khác (§5).

#### Mở field mới — API nội bộ

**Chốt 01/12/2026:** team khác tạo field (tài khoản có quyền `eca/dynamic-field-definitions` · `create` — §4.4) qua API nội bộ `POST eca/dynamic-field-definitions`, không viết migration cho mỗi field. Chi tiết request, kiểm tra, lỗi: [social-listening-api.md §4.8](#dev-packages-dynamic-field-product-management-social-listening-api).

Migration chỉ dùng cho seed 4 field go-live. Seed (repo này) và API (`social-listening-api`) ở 2 repo khác nhau, nên dùng **cùng thuật toán + cùng bộ test case** dựng `code` / `solr_field` (§4.1 *Quy tắc*, [solr-schemas.md §4.1](#dev-packages-dynamic-field-foundation-solr-schemas)) — không dùng chung code. Seed ghi `code` / `solr_field` tường minh nên reviewer đối chiếu được với bộ test case.

Kiểm trước khi tạo (API và seed đều phải qua):

1. `name` có ký tự ngoài ASCII → chặn.
2. Dựng `code` từ `name`. `code` rỗng (vd `name` chỉ gồm ký tự đặc biệt) → chặn.
3. Tra `code` trong bảng, **tính cả dòng đã xóa mềm**. Đã có → chặn, báo field đang dùng mã đó. Vd đã có `pack_size` (`dynamic_field_number_pack_size`) thì tạo `Pack Size`, `pack size` hay `Pack-Size` đều bị chặn, dù kiểu Number hay Text.
4. Qua 3 bước → insert `name`, `code`, `data_type`, `solr_field`.

Unique index trên `code` là chốt chặn cuối: 2 lượt tạo chạy song song cùng `code` thì lượt sau lỗi insert.

#### Xóa field — API nội bộ (BR-21, US-08-AC-02/03)

**Chốt 01/12/2026:** team khác xóa field (tài khoản có quyền `eca/dynamic-field-definitions` · `delete-any` — §4.4) qua API nội bộ `DELETE eca/dynamic-field-definitions/:id`. API gọi được Solr nên làm luôn bước đếm PI — không cần script riêng.

1. Còn job nền gắn / gỡ chưa kết thúc trên field (`trackers`) → từ chối.
2. Đếm PI có value ở `solr_field` (`<solr_field>:[* TO *]`) trên collection PI của deployment. VN và TH có bảng định nghĩa field riêng, mỗi bên tự kiểm ([architecture.md §2](#dev-architecture)).
3. Còn ≥ 1 PI → từ chối, trả số PI còn value.
4. 0 PI → set `deleted_at`, `deleted_by`, rồi soft commit + đếm lại để bắt lượt ghi chen giữa. Không xóa dòng: lịch sử và snapshot PIW / PIM cũ vẫn tham chiếu field.

Chi tiết (đếm lại chống ghi chen giữa, lỗi): [social-listening-api.md §4.8](#dev-packages-dynamic-field-product-management-social-listening-api).

#### Failure handling

| Lỗi | Hành vi |
|-----|---------|
| Migration DDL lỗi giữa chừng | Knex rollback file đó; chạy lại sau khi sửa |
| Seed chạy lại | Seed idempotent: kiểm `code` tồn tại trước insert, có rồi thì bỏ qua |
| Tạo field trùng `code` (vd `Pack Size` / `pack size` / `Pack-Size`; hoặc tên của field đã xóa) | Chặn tạo — không insert. Người yêu cầu đặt tên khác |
| `name` có ký tự ngoài ASCII, hoặc `code` rỗng | Chặn tạo — không insert |

### 4.2 Lịch sử thao tác — BR-19, BR-20 (không DDL)

**Chốt BA 30/11/2026:** lịch sử dynamic field lưu ở **audit log Mongo hiện có của PI** — `audit_log_headers` + `audit_log_values` (DB Mongo `ecomheat_*`). Repo này **không** tạo bảng lịch sử.

- Thay thiết kế cũ: bảng MySQL `eca_reports` ghi 2 pha `pending` → `committed` + sweeper + cột `prev_value` (Chốt đề xuất 27/11/2026 — bỏ).
- Hợp đồng dữ liệu (map BR-19, message, thứ tự ghi, so value, rủi ro): [social-listening-api.md §3.6](#dev-packages-dynamic-field-product-management-social-listening-api).
- Sửa entity, worker, index Mongo: [ynm-ecomheat.md §4.4](#dev-packages-dynamic-field-product-management-ynm-ecomheat).
- Migration 07-F02 (tài khoản hệ thống) ghi lịch sử theo cùng hợp đồng: gửi event `ecomheat.audit_log_event`.
- **Mọi atomic update value dynamic field trên PI** (API, worker, migration 07-F02) **phải kèm `_version_: 1`**. Không áp cho luồng tạo PI (crawler / ingest — tạo doc mới sẽ bị `409`) hay luồng ghi PI sẵn có như `Set Label`. Lý do: `product_items` có `skipUpdateIfMissing=false` → atomic update lên id không tồn tại sẽ tạo doc rác ([solr-schemas.md §3.2](#dev-packages-dynamic-field-foundation-solr-schemas)).
- Chính sách giữ dữ liệu: theo audit log hiện tại — FRD không đặt hạn xóa.

### 4.3 Trạng thái job nền — EC-05, EC-09

**Chốt 26/11/2026:** theo mẫu **Sync Request** đang chạy. **Không** tạo bảng mới, **không** ALTER `trackers`.

- **Tập PI đã chốt (BR-12) nằm trong message queue**, không lưu ở MySQL: API chia tập ID thành chunk, mỗi message mang một chunk — như `send-synchronization.js` của Report Synchronization (chunk 200 ID, filter `id:(…)`). Chi tiết: `dynamic-field-product-management/social-listening-api.md` §4.5.
- **`trackers` chỉ giữ đếm và trạng thái job:**

| Dữ liệu | Cột `trackers` | Ghi chú |
|---|---|---|
| Loại job | `tracker_type` (giá trị mới, string tự do — không cần DDL) | Tên giá trị: [TBD - cần Dev xác nhận] |
| Tổng PI của lượt | `loaded_count` | Ghi lúc API tạo job |
| Số PI đã xử lý | `processed_count` | Worker cộng dồn sau mỗi chunk. Chunk bị giao lại thì cộng lại — có thể đếm 2 lần (mục B2) |
| Số PI lỗi | `failed_count` | Worker cộng dồn |
| Trạng thái chạy / xong / lỗi | `status` (`PROCESSING` · `DONE` · `FAILED` — đã có; job chờ cũng là `PROCESSING`, như mapping field) | Không thêm giá trị enum, không dùng `QUEUED` |
| Đếm SKIP, field + value của lượt, `chunk_total` | `metadata` (JSON) | Kích thước không tăng theo số PI của lượt — không chứa danh sách ID |

So sánh các phương án đã cân nhắc:

| Phương án | Nơi lưu tập PI | Kết luận |
|---|---|---|
| **Theo Sync Request (chốt)** | Message queue, mỗi message một chunk ID | Không thêm bảng, không có dòng JSON lớn; crash giữa chừng thì message chưa ack được giao lại |
| `trackers.metadata` | JSON ~0,5–1,3 MB / dòng | Bỏ — dòng lớn trên bảng dùng chung |
| Bảng riêng `(tracker_id, product_item_id)` | MySQL | Bỏ — thêm DDL, không cần khi queue đã giữ tập ID |
| Lưu câu query (mẫu `Set Label` theo bộ lọc, `trackers.filters`) | Không lưu ID | Bỏ — không chốt được tập PI, trái BR-12 |

Không lưu trạng thái treo, số chunk đã xong, mốc đồng hồ trần một lượt / trần treo — Chốt BA 30/11/2026: giữ hành vi cũ — xem [_code-vs-business-gaps.md](#dev-code-vs-business-gaps) mục B2, B3: job thử lại như consumer Report Sync, không treo, không trần thời gian.

### 4.4 Permission — BR-01, BR-02

**Chốt đề xuất 27/11/2026 (Dev review):** **không** seed permission cho path màn hình. Các path này kiểm quyền bằng hook ở `social-listening-api`, dựa trên quyền sẵn có:

- Đọc (danh sách field, lọc, chi tiết PI): `eca/product-item` `read-any` — role đang giữ `Can view product item management`.
- Ghi (từng PI, hàng loạt, xem trước số PI): `eca/product-item` `update-any` — role đang giữ `Can edit product item`.

Lý do: BR-01, BR-02 không thêm quyền nghiệp vụ. Kiểm trực tiếp 2 quyền này tránh lệch role khi thêm path.

**Ngoại lệ — API nội bộ tạo / xóa field (01/12/2026):** path `eca/dynamic-field-definitions` dùng CASL chuẩn theo path, **không** dùng hook trên. Đây là quyền vận hành, không phải quyền nghiệp vụ trên màn hình (BR-01 không áp).

**Chốt 07/12/2026 — theo mẫu API nội bộ đang có** (ToD pipeline cấp cho RnD: `migrations/monitoring_app_new/20261113074842_add_permissions_tod_rnd_api_for_rnd_dev_support.js`):

- **Migration DML** mới ở `migrations/monitoring_app_new/` (vd `<timestamp>_add_permissions_dynamic_field_definitions.js`) tạo 2 dòng `permissions` bằng `upsertPermissions` (`src/utils/migrate_role_permissions.utils.js`):

  ```js
  const DYNAMIC_FIELD_DEFINITION_PERMISSIONS = [
    { resource_code: 'eca/dynamic-field-definitions', permission_type: 'create' },     // POST
    { resource_code: 'eca/dynamic-field-definitions', permission_type: 'delete-any' }  // DELETE /:id
  ];
  ```

  - `up`: `upsertPermissions` — chạy lại không sinh dòng trùng. **Không** gán role, không gán user (giống nhóm `SCHEDULE_PERMISSIONS` của migration mẫu: chỉ catalog).
  - `down`: xóa 2 dòng chỉ khi không còn `role_permissions` / `user_permissions` tham chiếu (như `down` của migration mẫu).
- Service `eca/dynamic-field-definitions` đặt `isAutoPermission: false` (như service ToD) — quyền chỉ đến từ migration, không sinh lúc app start.
- **Gán 2 quyền vào role có sẵn** của team gọi API: **việc sau**, migration riêng khi chốt role — ngoài đợt này. Tới lúc đó chỉ system admin (`all` · `manage`) gọi được.
- **Không** thêm vào catalog quyền trên FE (`sh-diy/app/constants/rolesPermissions/`) → không hiện trên form role, user thường không tự cấp được.

---

## 5. Deployment & config

| Work item | Component | Manifest | Config |
|-----------|-----------|----------|--------|
| 4.1 | `migrations/ynm_eca_reports/` | `Dockerfile` | `config.mysql.ynm_eca_reports` — không đổi |
| 4.4 | `monitoring_app_new` | DML | `<timestamp>_add_permissions_dynamic_field_definitions.js` — tạo 2 quyền `eca/dynamic-field-definitions` · `create` / `delete-any`, không gán role |
| 4.2, 4.3 | — | — | Không migration (4.2 dùng audit log Mongo; 4.3 dùng lại `trackers`) |

**Đợt 1 chỉ chạy ở VN (chốt 07/12/2026).** Khi mở TH ([architecture.md §2 *Quốc gia*](#dev-architecture)):

| Migration | VN | TH |
|---|---|---|
| DDL bảng Dynamic Field Definition | Chạy | Chạy lại nguyên file |
| Seed 4 field go-live | Chạy | **Không chạy.** Tạo field theo danh sách của TH qua API nội bộ |
| 2 quyền API nội bộ | Chạy | Chạy lại nguyên file |

- **Không đưa file seed VN vào branch `master_thailand`.** Service tự chạy mọi migration chưa chạy lúc start (`start:production` → `npm run migrate`), nên merge nhầm là TH có 4 field của VN.

DB đích khi mở TH:

| Env Knex | DB VN | DB TH | Config branch TH hiện có |
|---|---|---|---|
| `ynm_eca_reports` | `eca_reports` | `th_eca_reports` | `default.json` đã trỏ `th_eca_reports` |
| `monitoring_app_new` | `monitoring_app_new` | `th_monitoring_app_new` | **Cần kiểm:** file config ghi `monitoring_app_new` (tên DB VN). Phải có env `MYSQL_MONITORING_APP_DATABASE_NEW = th_monitoring_app_new` trước khi chạy, nếu không migration TH chạy vào DB VN [TBD - cần Dev xác nhận] |

Thứ tự: sau `solr-schemas`, trước API — chi tiết [overview.md §4](#dev-packages-dynamic-field-foundation-overview). Ghi DB, thứ tự, lock, rollback trong `specs/NNN-…/plan.md` theo constitution.

---

## 6. Verification & ops

| Việc | Component | Cách |
|------|-----------|------|
| Chạy local | `eca_reports` | `npm run migrate:up:eca_reports` trên DB local |
| Kiểm schema | `eca_reports` | `SHOW CREATE TABLE` bảng mới; seed đủ 4 field (VN), đúng kiểu, `code` và `solr_field` đúng bảng seed; unique index trên `code` và `solr_field` |
| Kiểm thứ tự field | `eca_reports` | `ORDER BY id` ra `Pack Size`, `Base Size`, `Bundle`, `Pack Type` |
| TH — khi mở | `th_eca_reports`, `th_monitoring_app_new` | In tên DB đích trước khi chạy. Sau khi chạy: có bảng, **không** có 4 field của VN, đủ 2 quyền; DB VN không đổi |
| Rollback thử | `eca_reports` | `npx knex migrate:rollback --env <env>` trên staging trước production |

---

## 7. Open questions

| # | Câu hỏi | Owner | Status |
|---|---------|-------|--------|
| 1 | Lịch sử: bảng MySQL mới (A) hay audit log hiện có (B) — §4.2 | BA + Dev | **Chốt BA 30/11/2026:** B — audit log Mongo `audit_log_headers` + `audit_log_values`. Thay chốt đề xuất A ngày 27/11/2026 |
| 2 | `name` unique khi có xóa mềm: (a) unique trên `name` và không cho tạo lại tên đã xóa · (b) cột phụ `name_active` = `name` khi chưa xóa, `NULL` khi đã xóa, unique trên cột phụ | Dev + PO | **Chốt 01/12/2026 (feedback PM):** theo (a), làm qua cột mới `code` — unique tính cả dòng đã xóa; trùng `code` thì chặn tạo (§4.1) |
| 3 | Mở field mới: migration DML mỗi field (khuyến nghị) hay script vận hành / insert tay | Dev / Data | **Chốt 01/12/2026:** API nội bộ `POST eca/dynamic-field-definitions` cho đội vận hành (§4.1) |
| 4 | Trạng thái job nền — §4.3 | Dev | **Chốt 26/11/2026:** theo mẫu Sync Request — tập PI nằm trong message queue; `trackers` chỉ giữ đếm + trạng thái, không DDL |
| 5 | Chỗ đặt script xóa field (kiểm Solr trước) | Dev / Data | **Chốt 01/12/2026:** API nội bộ `DELETE eca/dynamic-field-definitions/:id` — đếm Solr trong API (§4.1) |
| 6 | Danh sách path API mới cần seed permission | Dev | **Chốt đề xuất 27/11/2026 (Dev review):** path màn hình không seed — hook kiểm `eca/product-item` `read-any` / `update-any`. **Chốt 07/12/2026:** API nội bộ `eca/dynamic-field-definitions` có migration tạo 2 quyền, gán role sau (§4.4) |
| 7 | Env `MYSQL_MONITORING_APP_DATABASE_NEW` của deployment `sl-api-migrates` TH có trỏ `th_monitoring_app_new` không (§5) | Dev / Infra | Open — không chặn đợt 1 (chỉ VN); kiểm trước khi mở TH |

---

<a id="dev-packages-dynamic-field-foundation-solr-schemas"></a>

# Phần 5 — TDU dynamic-field-foundation — solr-schemas

> Nguồn: [packages/dynamic-field-foundation/solr-schemas.md](https://git.portal.younetmedia.com/YNM/product-ai-docs/-/blob/feature/dynamic-field-dev/EcomHeat/specs/07-dynamic-field/technical-specs/packages/dynamic-field-foundation/solr-schemas.md)

# Technical Spec — solr-schemas · 07-F01 Dynamic Field on Product Management & Sync

| Thuộc tính | Giá trị |
|-----------|--------|
| Repo | `solr-schemas` |
| Initiative | `07-dynamic-field` |
| Feature ID | 07-F01 |
| FRD | Dynamic Field on Product Management & Sync |
| Technical spec folder | `packages/dynamic-field-foundation` |
| Primary FRD / parent PRD | [07-F01](dynamic-field-ba-docs.md#frd-07-f01) · [PRD-07](dynamic-field-ba-docs.md#prd-07) |
| TDU | `dynamic-field-foundation` · [overview.md](#dev-packages-dynamic-field-foundation-overview) |
| Owner team | `application` |
| Child kind | `general` |
| Parent | [architecture.md](#dev-architecture) |
| Status | Draft |
| Date | 26/11/2026 |

> Stack: Solr 9 configset (`luceneMatchVersion` 9.0) — `managed-schema.xml` (`ManagedIndexSchemaFactory`, `mutable=true`) + `solrconfig.xml`.
>
> Conventions: mỗi thư mục gốc = 1 configset; sửa tay `managed-schema.xml` theo git history. Repo không có README, CI hay script deploy.
>
> Khảo sát 26/11/2026: branch `development` commit `c630819`.

**Phân ranh giới:**

| Own trong repo này | Nằm repo khác |
|---------------------------|----------------------|
| `<dynamicField>` + field type cho value dynamic field trên 4 configset PI và PIW / PIM | Định nghĩa field (tên, kiểu, thứ tự, tên Solr field) — [sl-api-migrates.md](#dev-packages-dynamic-field-foundation-sl-api-migrates)<br>Query / ghi value — TDU `dynamic-field-product-management`<br>Copy value xuống PIW / PIM — TDU `dynamic-field-report-sync`, `dynamic-field-wsms-snapshot` |

---

## Table of contents

- [1. Scope](#1-scope)
- [2. Component map](#2-component-map)
- [3. Cross-cutting concerns](#3-cross-cutting-concerns)
- [4. Work items](#4-work-items)
- [5. Deployment & config](#5-deployment--config)
- [6. Verification & ops](#6-verification--ops)
- [7. Open questions](#7-open-questions)

---

## 1. Scope

### 1.1 IN

- Value dynamic field trên 6 collection: `product_items` · `th_product_items` · `product_item_weekly` · `product_item_monthly` · `th_product_item_weekly` · `th_product_item_monthly` (4 configset — §2).
- Ràng buộc từ FRD:
  - Mở field mới **không cần release** (BR-04) → `<dynamicField>` (phương án A, [overview.md §7](#dev-packages-dynamic-field-foundation-overview)).
  - 1 PI tối đa **1 value / field** (BR-18) → `multiValued="false"`.
  - **Number:** lọc khoảng theo giá trị số, 0 – 1.000.000, không giới hạn chữ số thập phân → `double`. Độ chính xác lưu 15 chữ số có nghĩa là ràng buộc kỹ thuật, chốt ở tech spec (07/12/2026), FRD không ghi — [overview.md §6.5](#dev-packages-dynamic-field-foundation-overview).
  - **Text:** ≤ 255 ký tự; `Contains ...` **không** phân biệt hoa thường, **có** phân biệt dấu (BR-06); so value phân biệt hoa thường (BR-10).
  - Lọc "chưa gắn value" (BR-06): field vắng = trống; value `0` ≠ trống.
  - NFR: trang 100 PI có lọc đủ 4 field go-live P95 ≤ 3s trên ≥ 1 triệu PI (FRD S4.2).

### 1.2 OUT

- Định nghĩa field + seed — [sl-api-migrates.md](#dev-packages-dynamic-field-foundation-sl-api-migrates).
- Chuẩn hóa value (dạng số tối giản, trim) — FE / API ([overview.md §6](#dev-packages-dynamic-field-foundation-overview)).
- Configset `*_global` — chờ §7 #3.

---

## 2. Component map

| Component | Path | Vai trò trong FRD | Runtime |
|-----------|------|---------------------------|---------|
| PI — VN | `product_items/` | Thêm `<dynamicField>` + field type Text | Solr 9 configset |
| PI — TH | `th_product_items/` | Như VN | Solr 9 configset |
| PIW + PIM — VN | `product_item_time_range/` | Như PI — configset của `product_item_weekly` / `_monthly` (chưa xác nhận, §7 #2) | Solr 9 configset |
| PIW + PIM — TH | `th_product_item_time_range/` | Như VN | Solr 9 configset |
| Global | `product_items_global/` · `product_item_time_range_global/` | Chưa rõ có trong scope | Solr 9 configset |

### 2.1 Cấu trúc thư mục (phần chạm FRD)

```text
solr-schemas/
├── product_items/{managed-schema.xml, solrconfig.xml}
├── th_product_items/
├── product_item_time_range/
└── th_product_item_time_range/
```

### 2.2 Entry & chạy local

| Component | Lệnh dev | Entry / env |
|-----------|----------|-------------|
| 4 configset | Repo không có script upload / reload — [TBD - cần Dev xác nhận] | Branch `features/*` → `development` / `staging` / `testing` / `master` |

---

## 3. Cross-cutting concerns

### 3.1 Hiện trạng schema

- **Không** configset họ PI nào có `<dynamicField>` — chỉ `<field>` cụ thể.
- Field type sẵn có: `boolean`, `date`, `double`, `float`, `int`, `long`, `string`, `text_vi`, `text_vi_exactly`, `uuid` (`product_items` có thêm `rich_text_vi*`).
- `id` là `string` (uniqueKey) ở cả PI và PIW / PIM.

### 3.2 Atomic update

| Điểm | PI | PIW / PIM |
|---|---|---|
| Update chain | `updateconfig` có `SkipExistingDocumentsProcessorFactory` (`skipInsertIfExists=true`, `skipUpdateIfMissing=false`) → atomic update lên **id chưa tồn tại** sẽ tạo doc mới | Block `updateconfig` bị comment — dùng chain mặc định |
| Copy field đích | `stored=false` → dựng lại khi atomic update | `title_exactly`, `normalized_title_exactly` **`stored=true`** (copy từ `title`, `normalized_title`) |

- PI: API / worker kiểm PI tồn tại trước khi ghi (EC-05 — PI bị xóa / archive thì bỏ qua). Còn khe hở PI bị xóa giữa bước đọc và bước ghi → chặn bằng optimistic concurrency:
  - Mỗi doc atomic update kèm `_version_: 1` → Solr chỉ cập nhật doc **đang tồn tại**; id đã bị xóa → `409 Conflict`, không tạo doc rác.
  - `_version_ = 1` không so phiên bản cụ thể → không chặn ghi đè đồng thời, giữ last-write-wins (BR-18, EC-04).
  - `product_items`, `th_product_items` đã có field `_version_` (`managed-schema.xml`) — không đổi schema.
  - Xử lý `409` (đọc lại bằng realtime get `/get?ids=…`, SKIP, gửi lại): [social-listening-api.md §3.6](#dev-packages-dynamic-field-product-management-social-listening-api). Không đọc lại bằng `/select`: `product_items` `autoSoftCommit` 15 s → search có thể vẫn thấy doc vừa xóa, cả 3 vòng đều `409`.
- PIW / PIM: atomic update với copy field đích `stored=true` có rủi ro nhân đôi value của `title_exactly` / `normalized_title_exactly`. Consumer report sync (`ynm-eca`) hiện đã ghi PIW / PIM bằng `service.update` cho mapping + `labels` — Dev xác nhận luồng này trên production không nhân đôi value `title_exactly` / `normalized_title_exactly` thì value dynamic field đi cùng cách không thêm rủi ro mới (§7 #4).

### 3.3 Field type cho Text "chứa chuỗi"

| Lựa chọn | Hành vi | Đánh giá |
|---|---|---|
| `text_vi` | Có ASCIIFolding → `hop` khớp `hộp` | **Không dùng** — trái BR-06 (phân biệt dấu) |
| `text_vi_exactly` | Whitespace → Stop → WordDelimiterGraph → LowerCase, không ASCIIFolding | Khớp theo **từ**, không khớp chuỗi con (`ộp` không khớp `Hộp`); stopword làm rơi từ |
| `string` + wildcard `*x*` | Khớp chuỗi con | **Phân biệt** hoa thường → trái BR-06 |
| **Field type mới (khuyến nghị):** `KeywordTokenizer` + `LowerCaseFilter`, không ASCIIFolding | Khớp chuỗi con bằng wildcard; không phân biệt hoa thường; có phân biệt dấu | Đúng BR-06. Wildcard đầu chuỗi tốn chi phí → đo NFR trên ≥ 1 triệu PI; không đạt thì xét n-gram (index tăng) |

- Field type mới lưu bản lowercase để tìm; hiển thị và so sánh BR-10 (phân biệt hoa thường) cần **bản gốc** → đọc `stored` của chính field đó (stored giữ nguyên bản gốc, chỉ index bị lowercase).

### 3.4 Commit & cache

| Configset | autoCommit | autoSoftCommit |
|---|---|---|
| `product_items` | 15s / 10.000 doc | 15s |
| `product_item_time_range` | 15s / 1.000 doc | 15s |

- Soft commit 15s → value vừa ghi có thể chưa hiện ở lần nạp lại ngay sau. FRD S4.1 yêu cầu thấy ở **lần nạp lại kế tiếp**.
- **Chốt đề xuất 27/11/2026 (Dev review):** mọi lượt ghi value dynamic field lên `product_items` / `th_product_items` gửi `commitWithin=1000` (ms) — áp cho API (1 PI, < 1.000 PI) và worker job nền.
  - Không đổi `autoSoftCommit` của configset — chỉ lượt ghi dynamic field bị ảnh hưởng.
  - Benchmark trên staging: job 50.000 PI (250 chunk) với `commitWithin=1000` mỗi chunk, đo thời gian job và độ trễ query của luồng khác.
  - Không đạt thì fallback: chỉ chunk cuối của job gửi `commitWithin` — [TBD - cần Dev xác nhận].
- `filterCache`, `queryResultCache`, `documentCache` đang tắt ở PI và PIW / PIM (commit `ed3228f`) → đo NFR lọc trên đúng cấu hình này.

---

## 4. Work items

### 4.1 `<dynamicField>` cho value — BR-04, BR-18

| Thuộc tính | Giá trị |
|------------|---------|
| Component | `managed-schema.xml` của 4 configset |
| Runtime | Solr 9 |
| Trigger | Deploy configset + reload collection |

#### Mục tiêu

Mở field mới không phải sửa Solr: tên Solr field khớp pattern thì Solr tự nhận.

#### Khai báo (đề xuất)

```xml
<!-- 07-F01 dynamic field: Number -->
<dynamicField name="dynamic_field_number_*" type="double"        indexed="true" stored="true" docValues="true" multiValued="false"/>
<!-- 07-F01 dynamic field: Text — field type ở §4.2 -->
<dynamicField name="dynamic_field_text_*" type="string_lc_exact" indexed="true" stored="true" multiValued="false"/>
```

- Tên Solr field lấy từ cột `solr_field` ([sl-api-migrates.md §4.1](#dev-packages-dynamic-field-foundation-sl-api-migrates)). Dev dùng tên tường minh theo tên field, không dùng số thứ tự (feedback PM review tech spec, 01/12/2026).

#### Quy tắc đặt tên Solr field — nguồn duy nhất

Dạng: `dynamic_field_<kiểu>_<code>`

| Phần | Giá trị | Ví dụ |
|---|---|---|
| `dynamic_field_` | Tiền tố cố định | — |
| `<kiểu>` | `number` (Number) · `text` (Text), theo `data_type` — Solr dựa vào đây để chọn field type ở pattern `<dynamicField>` | `number` |
| `<code>` | Cột `code` ở MySQL ([sl-api-migrates.md §4.1](#dev-packages-dynamic-field-foundation-sl-api-migrates)), dựng từ `name` lúc tạo field:<br>(1) chuyển chữ thường<br>(2) mỗi chuỗi ký tự ngoài `a-z0-9` → một dấu `_`<br>(3) bỏ `_` ở đầu / cuối | `Pack Size` → `pack_size` |

- `name` chỉ dùng tiếng Anh — không đặt tên tiếng Việt, nên không có bước bỏ dấu. `name` có ký tự ngoài ASCII → chặn tạo.
- `code` không phụ thuộc kiểu: `Pack Size`, `pack size`, `Pack-Size` đều ra `pack_size`.

4 field go-live:

| `name` | `data_type` | `code` | `solr_field` |
|---|---|---|---|
| Pack Size | NUMBER | `pack_size` | `dynamic_field_number_pack_size` |
| Base Size | NUMBER | `base_size` | `dynamic_field_number_base_size` |
| Bundle | NUMBER | `bundle` | `dynamic_field_number_bundle` |
| Pack Type | TEXT | `pack_type` | `dynamic_field_text_pack_type` |

Ràng buộc (dùng chung với sync — [`../dynamic-field-report-sync/overview.md`](#dev-packages-dynamic-field-report-sync-overview) §6.2a):

- Không chứa `-` — `code` chỉ gồm `a-z0-9_`.
- **Chốt lúc tạo, không đổi sau đó.** Nếu sau này đổi tên hiển thị thì `code` và `solr_field` giữ nguyên. Đổi `solr_field` = value trên PI và snapshot PIW / PIM cũ nằm ở tên cũ, coi như mất.
- **Chặn tạo field trùng `code`.** Database đã có dòng cùng `code` → không tạo field mới, bất kể kiểu. Vd đã có `dynamic_field_number_pack_size` thì tạo `Pack Size` hoặc `pack size` (Number hay Text) đều bị chặn. Kiểm tra tính cả field đã xóa mềm, vì snapshot PIW / PIM cũ vẫn giữ value dưới tên đó (BR-21). Chi tiết: [sl-api-migrates.md §4.1](#dev-packages-dynamic-field-foundation-sl-api-migrates).
- **Cùng tên** trên PI và PIW / PIM.
- Field có sẵn trên 4 schema không được bắt đầu bằng `dynamic_field_` để tránh đụng pattern — kiểm lúc deploy (§6).
- Text không bật `docValues` vì `TextField` không hỗ trợ; hiển thị đọc `stored`.
- Thay đổi **cộng thêm**: không re-index; doc cũ không có field = trống (đúng BR-21 — field mới trống trên mọi PI).

### 4.2 Field type Text — BR-06, BR-10

```xml
<fieldType name="string_lc_exact" class="solr.TextField" sortMissingLast="true">
  <analyzer>
    <tokenizer class="solr.KeywordTokenizerFactory"/>
    <filter class="solr.LowerCaseFilterFactory"/>
  </analyzer>
</fieldType>
```

- Tên field type là đề xuất — [TBD - cần Dev xác nhận].
- Query "chứa chuỗi": API trim + lowercase chuỗi tìm, escape ký tự đặc biệt, gửi `dynamic_field_text_<code>:*<chuỗi>*`.
- Không thêm `ASCIIFoldingFilter` — giữ phân biệt dấu.

### 4.3 Áp lên configset

| Configset | Thay đổi |
|---|---|
| `product_items`, `th_product_items` | §4.1 + §4.2 |
| `product_item_time_range`, `th_product_item_time_range` | §4.1 + §4.2 — PIW / PIM chỉ cần lưu và trả value; giữ cùng kiểu để consumer copy nguyên giá trị |
| `*_global` | Chờ §7 #3 |

#### Failure handling

| Lỗi | Hành vi |
|-----|---------|
| Reload collection lỗi | Configset cũ vẫn chạy; sửa rồi upload lại. API chưa deploy nên chưa ghi field mới |
| Ghi field không khớp pattern | Solr trả lỗi `unknown field` → API báo lỗi lượt ghi; kiểm `solr_field` trong MySQL |

---

## 5. Deployment & config

| Work item | Component | Manifest | Config |
|-----------|-----------|----------|--------|
| 4.1 – 4.3 | 4 configset | Upload ZooKeeper + reload collection — [TBD - cần Dev xác nhận] | `managed-schema.xml` |

- Deploy **trước** `sl-api-migrates` seed và mọi API / worker ([overview.md §4](#dev-packages-dynamic-field-foundation-overview)).
- Áp schema cho cả VN và TH cùng đợt, dù đợt 1 chỉ release VN (chốt 07/12/2026): chỉ thêm pattern, không đổi dữ liệu. Pattern không chứa tên field cụ thể nên vẫn dùng được khi TH có danh sách field khác VN.

---

## 6. Verification & ops

| Việc | Component | Cách |
|------|-----------|------|
| Schema đã nhận | 4 collection | Schema API `GET /schema/dynamicfields`, `GET /schema/fieldtypes/string_lc_exact` |
| Không đụng pattern | 4 collection | `GET /schema/fields` → không field có sẵn nào bắt đầu bằng `dynamic_field_` |
| Ghi / xóa value PI | `product_items` (staging) | Atomic `set` value rồi `set` null cho 1 PI → field khác giữ nguyên |
| Ghi value PIW / PIM | `product_item_weekly` (staging) | Ghi value qua consumer sync → `title_exactly`, `normalized_title_exactly` không bị nhân đôi |
| Query Number | `product_items` | Khoảng gồm 2 đầu mút; `1.5` khớp lọc `1.50`; value `0` không khớp "chưa gắn value" |
| Query Text | `product_items` | `hộp` khớp `Hộp giấy`; `hop` không khớp `Hộp giấy` |
| NFR | `product_items` | k6: trang 100 dòng, đủ 4 field go-live + filter khác, kho ≥ 1 triệu PI, P95 ≤ 3s |
| Data freshness | `product_items` (staging) | Ghi 1 PI với `commitWithin=1000` → sau 1s query thấy value và lọc ra PI. Job 50.000 PI: so thời gian job có / không `commitWithin` |

---

## 7. Open questions

| # | Câu hỏi | Owner | Status |
|---|---------|-------|--------|
| 1 | Chốt phương án A (`<dynamicField>`) / B (field cụ thể mỗi lần mở) và tên pattern | Dev | **Chốt 26/11/2026:** A; định nghĩa field ở MySQL. **Đổi tên pattern 01/12/2026** (feedback PM): `df_n_*` · `df_t_*` → `dynamic_field_number_*` · `dynamic_field_text_*`, tên field theo tên hiển thị thay vì `id` (§4.1) |
| 2 | Xác nhận `product_item_weekly` / `_monthly` (+ TH) dùng configset `product_item_time_range` | Dev / Infra | Open |
| 3 | `product_items_global` / `product_item_time_range_global` có cần field dynamic không | Dev + PO | Open |
| 4 | Ghi PIW / PIM bằng atomic update có ảnh hưởng `title_exactly` (stored copy field) không — luồng sync hiện tại có nhân đôi value không | Dev | Open |
| 5 | Độ trễ soft commit 15s so với "thấy ở lần nạp lại kế tiếp": `commitWithin` ngắn (khuyến nghị) hay chấp nhận trễ | Dev + PM | **Chốt đề xuất 27/11/2026 (Dev review):** `commitWithin=1000` cho mọi lượt ghi dynamic field (§3.4). Còn mở: fallback cho job nền nếu benchmark không đạt |
| 6 | "Chứa chuỗi" Text: wildcard trên field type mới (khuyến nghị) hay n-gram — chốt sau khi đo NFR | Dev | Open |
| 7 | Quy trình deploy configset (upload ZooKeeper, reload) | Dev / Infra | Open |

---

<a id="dev-packages-dynamic-field-product-management-overview"></a>

# Phần 6 — TDU dynamic-field-product-management — overview

> Nguồn: [packages/dynamic-field-product-management/overview.md](https://git.portal.younetmedia.com/YNM/product-ai-docs/-/blob/feature/dynamic-field-dev/EcomHeat/specs/07-dynamic-field/technical-specs/packages/dynamic-field-product-management/overview.md)

# TDU overview — dynamic-field-product-management

| Thuộc tính | Giá trị |
| ---------- | ------- |
| Product | EcomHeat |
| Initiative | `07-dynamic-field` |
| TDU | `dynamic-field-product-management` |
| Layout | TDU |
| Owner team | `application` |
| Child kinds | `http_api`, `fe_ui`, `general` |
| FRD cover | 07-F01: BR-01 → BR-20 · US-01 → US-05, US-07 |
| Phụ thuộc TDU | `dynamic-field-foundation` |
| Root architecture | [architecture.md](#dev-architecture) |
| Document version | 0.1 |
| Date | 27/11/2026 |
| Status | Draft |

**Owner team** (một trong): `application` · `data_processing` · `data_crawler` · `rnd`  
**Child kinds** (checklist, có thể nhiều): `http_api` · `fe_ui` · `data_pipeline` · `crawler` · `ai_solution` · `general`

---

## 1. Phạm vi TDU

- **IN:**
  - Màn Product Management: cột dynamic field + Column picker 2 nhóm (BR-03 → BR-05).
  - Panel `Filter By`: nhóm `Segmentation` (khoảng số, chứa chuỗi, chưa có value) và chia lại panel 6 nhóm theo FRD S8 (BR-06 → BR-08).
  - Ghi value từng PI trên ô bảng ở Edit Mode (BR-09, BR-10).
  - Gắn / gỡ value hàng loạt ≤ 50.000 PI: < 1.000 PI ghi ngay, ≥ 1.000 PI chạy job nền (BR-11 → BR-17).
  - Lưu value 1 PI tối đa 1 value / field, last-write-wins, 1 dòng lịch sử mỗi lần đổi value (BR-18, BR-19). Lịch sử lưu ở audit log Mongo sẵn có của PI (Chốt BA 30/11/2026): API publish `ecomheat.audit_log_event`, job nền ghi thẳng; không chống trùng (giữ hành vi audit log hiện có) — có thể thiếu dòng khi chết giữa bước ghi Solr và ghi lịch sử, có thể trùng dòng khi event giao lại ([social-listening-api.md §3.6](#dev-packages-dynamic-field-product-management-social-listening-api), [ynm-ecomheat.md §4.4](#dev-packages-dynamic-field-product-management-ynm-ecomheat)).
  - Popup `View segmentation detail` (BR-20).
  - Kiểm quyền FE + server với 2 quyền đang có (BR-01, BR-02). Server: hook kiểm `eca/product-item` `read-any` / `update-any` cho 5 path mới, không seed resource code mới — Chốt đề xuất 27/11/2026 (Dev review) ([social-listening-api.md §3.1](#dev-packages-dynamic-field-product-management-social-listening-api)). `GET eca/dynamic-fields` nhận thêm `eca/report-synchronization` · `create` để tooltip `Sync Only Segmentation` của TDU `dynamic-field-report-sync` đọc được danh sách field (BR-22, FRD 1.6).
  - Validator value: **chỉ FE** (`eca-tool`), như các field đang có; SL-API không kiểm value. Chốt BA 30/11/2026: giữ hành vi cũ — xem [_code-vs-business-gaps.md](#dev-code-vs-business-gaps) mục B5.
  - Job nền ở `ynm-ecomheat`: xử lý từng chunk 200 PI do API publish sẵn (mẫu Sync Request), thử lại như consumer Report Sync (không treo, không trần thời gian), hàng đợi. Chốt BA 30/11/2026: giữ hành vi cũ — xem [_code-vs-business-gaps.md](#dev-code-vs-business-gaps) mục B2, B3.
- **OUT:**
  - DDL MySQL, schema Solr, seed 4 field, bộ luật nhận value, xóa field (BR-21) — TDU `dynamic-field-foundation`.
  - Report Synchronization (BR-22 → BR-27) — TDU `dynamic-field-report-sync`.
  - Job tính WS/MS, Sync industry (BR-28, BR-29) — TDU `dynamic-field-wsms-snapshot`.
  - Label Migration, downstream (07-F02).
- **Ship:** 3 repo, thứ tự ở §4.

---

## 2. FRD / BR / US cover

| FRD | BR / US in-scope | Ghi chú |
| --- | ---------------- | ------- |
| [07-F01](dynamic-field-ba-docs.md#frd-07-f01) | BR-01 → BR-20 · US-01 → US-05, US-07 · EC-01 → EC-10, EC-14 → EC-16 · S4.1, S4.2 · S5 (message key) | BR-04, BR-18 dùng chung với foundation (nguồn field, single-valued).<br>**Lệch FRD — BA đã chấp nhận** ([_code-vs-business-gaps.md](#dev-code-vs-business-gaps)): EC-01 (không treo / giãn cách / trần treo), EC-02 (không trần một lượt), EC-03 (không all-or-nothing), BR-16 (số OK / FAIL có thể đếm 2 lần khi chunk giao lại), US-07-AC-03 (job có thể `DONE` sớm → toast kết quả hiện trước khi các chunk còn lại ghi xong; value và lịch sử vẫn đúng khi chunk cuối chạy xong) |

| US | Nội dung | Child chính |
| --- | --- | --- |
| US-01 | Xem cột + chi tiết PI | `eca-tool` §E1 · `social-listening-api` §4.1, §4.6 |
| US-02 | Lọc PI theo dynamic field | `eca-tool` · `social-listening-api` §4.2 |
| US-03 | Gắn / sửa / gỡ value từng PI | `eca-tool` · `social-listening-api` §4.3 |
| US-04 | Gắn value hàng loạt | `eca-tool` · `social-listening-api` §4.4, §4.5 · `ynm-ecomheat` |
| US-05 | Gỡ value hàng loạt | như US-04 |
| US-07 | Job nền từ 1.000 PI | `ynm-ecomheat` · `eca-tool` (ô `Progress`) · `social-listening-api` §4.5 |

Nghiệm thu nghiệp vụ vẫn theo FRD. Tech coverage qua ma trận trong
[`../../README.md`](#dev-readme).

---

## 3. Repo & child specs

| Repo | Child kind | File child | Vai trò |
| ---- | ---------- | ---------- | ------- |
| `social-listening-api` | `http_api` | [social-listening-api.md](#dev-packages-dynamic-field-product-management-social-listening-api) | API: danh sách field, ghi 1 PI, preview count, bulk set / clear, chi tiết + lịch sử, filter |
| `eca-tool` | `fe_ui` | [eca-tool.md](#dev-packages-dynamic-field-product-management-eca-tool) | UI Product Management: cột, panel `Filter By`, Edit Mode, popup, ô `Progress` |
| `ynm-ecomheat` | `general` | [ynm-ecomheat.md](#dev-packages-dynamic-field-product-management-ynm-ecomheat) | Worker job nền ≥ 1.000 PI (package `workers/`): xử lý chunk, retry như consumer Report Sync, hàng đợi. Tiền lệ: worker 03-F01, entity MySQL `trackers` |

Mọi child phải đủ **Core sections** (C1–C7). Extension theo kind — xem
`ai-workflow/tech/write-tech-spec.md`.

---

## 4. Phụ thuộc & thứ tự

- Phụ thuộc TDU khác: `dynamic-field-foundation` — cần trước: bảng định nghĩa field, Solr field dynamic (foundation §7), bộ test case validator FE (foundation §6.4). Không cần seed permission cho 5 path mới (hook kiểm quyền `eca/product-item` sẵn có). API nội bộ `eca/dynamic-field-definitions` cần migration tạo 2 quyền `create` / `delete-any` ở foundation (§4.4) — không chặn TDU này.
- Contract dùng chung giữa 3 child (đề xuất, chốt khi code):
  - Message job nền: exchange `ynm-eca`, routing key / queue đề xuất `ecomheat.dynamic_field_bulk`, payload `{ tracker_id, chunk_no, product_item_ids }` — chunk 200 ID; action, field, value đọc từ `trackers.metadata`.
  - Đếm toast job nền: `[TOTAL]` = `loaded_count`, `[OK]` = `processed_count`, `[SKIP]` = `metadata.skipped_count`, `[FAIL]` = `[TOTAL]` − `[OK]` − `[SKIP]` ([ynm-ecomheat.md §4.1](#dev-packages-dynamic-field-product-management-ynm-ecomheat)).
  - Lịch sử: audit log Mongo `audit_log_headers` + `audit_log_values` — `action` = `set_field` / `clear_field`; message API ở [social-listening-api.md §3.6](#dev-packages-dynamic-field-product-management-social-listening-api). So value theo cùng mục.
  - Ghi PI kèm `_version_: 1`; `409` → đọc lại bằng realtime get, PI không còn → SKIP (EC-05).
  - `tracker_type` mới: đề xuất `dynamic_field_set`, `dynamic_field_clear` — phải trùng chuỗi ở SL-API, `ynm-ecomheat`, `eca-tool`.
  - Mã lỗi validator chỉ ở FE (message key S5.2); API không trả lỗi luật value — chốt B5.
- Thứ tự merge / release:
  1. Foundation (DDL, Solr schema, seed field).
  2. `social-listening-api` — endpoint đọc (danh sách field, filter, chi tiết) rồi endpoint ghi.
  3. `ynm-ecomheat` worker — trước khi bật nhánh ≥ 1.000 PI ở API.
  4. `eca-tool` — sau khi API có trên cùng môi trường.

---

## 5. NFR gói

Nguồn: FRD S4 (PM chốt 12/10/2026). Dev Lead nghiệm thu trên staging; không đạt thì quay lại PM, không tự nới số.

| Hạng mục | Mục tiêu |
| -------- | -------- |
| Lượt ghi ngay < 1.000 PI (bấm xác nhận → toast) | P95 ≤ 5 giây ở 999 PI |
| Job nền 50.000 PI (bắt đầu ghi → kết thúc) | P50 ≤ 5 phút · P95 ≤ 15 phút |
| Trần thời gian một lượt job nền | **Không áp dụng** — chốt BA 30/11/2026: giữ hành vi cũ ([_code-vs-business-gaps.md](#dev-code-vs-business-gaps) mục B3). Lệch FRD S4 / EC-02 |
| Lỗi hạ tầng | Thử lại mỗi `failedIdleTimeout` như consumer Report Sync, không giới hạn số lần, không trạng thái treo — chốt B2. Lệch FRD S4 / EC-01 |
| Job song song | Chốt đề xuất 27/11/2026 (Dev review): trần theo chunk = `prefetchCount` × số pod, khởi điểm 11; job mới nằm chờ trong queue FIFO (tracker `PROCESSING`, 0 % — như mapping field), không lỗi, không trần thời gian chờ. Benchmark 11 job là mục test ([ynm-ecomheat.md §4.3, §6](#dev-packages-dynamic-field-product-management-ynm-ecomheat)) |
| Đếm xem trước trên 50.000 PI | P95 ≤ 3 giây |
| Lưu value 1 PI | P95 ≤ 2 giây |
| Danh sách 100 dòng, lọc 4 field go-live + filter khác, kho ≥ 1 triệu PI | P95 ≤ 3 giây |
| Chi tiết PI (≤ 200 dòng lịch sử) | P95 ≤ 2 giây |
| Đồng thời | 11 ECI member không làm vượt các mốc trên |
| Xóa field (API nội bộ — §4.8) | Không re-index Solr, không ghi document PI. Mỗi lượt: 2 lượt đếm `rows=0` + 1 soft commit + chờ 5 giây. Không có mốc FRD — đo trên staging [TBD - cần Dev xác nhận]. Chi phí Solr thật nằm ở bước gỡ value trước đó (`Clear Segmentation` — cùng NFR job nền) ([social-listening-api.md §4.8](#dev-packages-dynamic-field-product-management-social-listening-api)) |
| Data freshness | Value ghi xong hiện ở lần nạp lại kế tiếp — Chốt đề xuất 27/11/2026 (Dev review): mọi lượt ghi gửi `commitWithin=1000` ([social-listening-api.md §3.5](#dev-packages-dynamic-field-product-management-social-listening-api)). Dự phòng sau benchmark [TBD - cần Dev xác nhận] |

---

## 6. Quyết định mở của TDU

| # | Quyết định | Khuyến nghị | Chi tiết |
| --- | --- | --- | --- |
| 1 | Validate server bằng Joi hay Ajv | **Đóng** — chốt BA 30/11/2026: SL-API không kiểm value ([_code-vs-business-gaps.md](#dev-code-vs-business-gaps) mục B5). Shape request vẫn theo hook hiện có | [social-listening-api.md §3.3](#dev-packages-dynamic-field-product-management-social-listening-api) |
| 2 | All-or-nothing cho lượt < 1.000 PI | **Đóng** — chốt BA 30/11/2026: ghi 1 update request, không ghi bù ([_code-vs-business-gaps.md](#dev-code-vs-business-gaps) mục B1) | [social-listening-api.md §4.5](#dev-packages-dynamic-field-product-management-social-listening-api) |
| 3 | Nơi lưu tập PI đã chốt (≤ 50.000 ID) | **Chốt 26/11/2026:** theo mẫu Sync Request — API chia chunk 200 ID, mỗi chunk một message; tập PI nằm trong queue. `trackers` chỉ giữ đếm + trạng thái | [social-listening-api.md §4.5](#dev-packages-dynamic-field-product-management-social-listening-api) |
| 4 | Package đặt worker | Processor mới trong `workers/src` (`@ynm/ecomheat-worker`) | [ynm-ecomheat.md §2](#dev-packages-dynamic-field-product-management-ynm-ecomheat) |
| 5 | Cơ chế retry | **Đóng** — chốt BA 30/11/2026: như consumer Report Sync — chờ `failedIdleTimeout`, chạy lại từ con trỏ, không trần; không cờ treo, không đồng hồ ([_code-vs-business-gaps.md](#dev-code-vs-business-gaps) mục B2, B3) | [ynm-ecomheat.md §4](#dev-packages-dynamic-field-product-management-ynm-ecomheat) |
| 6 | Trần job song song | **Đóng** — Chốt đề xuất 27/11/2026 (Dev review): theo chunk, `prefetchCount` × số pod, khởi điểm 11 | [ynm-ecomheat.md §4.3](#dev-packages-dynamic-field-product-management-ynm-ecomheat) |
| 8 | Kiểm quyền 5 path mới | **Đóng** — Chốt đề xuất 27/11/2026 (Dev review): hook kiểm 2 quyền có sẵn (phương án B) | [social-listening-api.md §3.1](#dev-packages-dynamic-field-product-management-social-listening-api) |
| 9 | Nhất quán value ↔ lịch sử khi lỗi / chạy lại | **Đóng** — Chốt BA 30/11/2026: audit log Mongo; chấp nhận thiếu dòng khi lỗi giữa bước ghi Solr và ghi lịch sử. Còn: độ trễ lịch sử đường API, index Mongo [TBD - cần Dev xác nhận] | [social-listening-api.md §3.6](#dev-packages-dynamic-field-product-management-social-listening-api) · [ynm-ecomheat.md §4.4](#dev-packages-dynamic-field-product-management-ynm-ecomheat) |
| 10 | Data freshness | **Đóng** — Chốt đề xuất 27/11/2026 (Dev review): `commitWithin=1000` | [social-listening-api.md §3.5](#dev-packages-dynamic-field-product-management-social-listening-api) |
| 7 | Chia lại panel `Filter By` ở `YnmCrudSearch` dùng chung hay chỉ ListPage | Chỉ ListPage (prop opt-in), tránh regression module khác | [eca-tool.md §C7](#dev-packages-dynamic-field-product-management-eca-tool) |

---

<a id="dev-packages-dynamic-field-product-management-social-listening-api"></a>

# Phần 7 — TDU dynamic-field-product-management — social-listening-api

> Nguồn: [packages/dynamic-field-product-management/social-listening-api.md](https://git.portal.younetmedia.com/YNM/product-ai-docs/-/blob/feature/dynamic-field-dev/EcomHeat/specs/07-dynamic-field/technical-specs/packages/dynamic-field-product-management/social-listening-api.md)

# Technical Spec — social-listening-api · 07-F01 Dynamic Field on Product Management & Sync

| Thuộc tính | Giá trị |
|-----------|--------|
| Repo | `social-listening-api` |
| Initiative | `07-dynamic-field` |
| Feature ID | 07-F01 |
| FRD | Dynamic Field on Product Management & Sync |
| Technical spec folder | `packages/dynamic-field-product-management` |
| Primary FRD / parent PRD | [07-F01](dynamic-field-ba-docs.md#frd-07-f01) · [PRD-07](dynamic-field-ba-docs.md#prd-07) |
| TDU | `dynamic-field-product-management` · [overview.md](#dev-packages-dynamic-field-product-management-overview) |
| Owner team | `application` |
| Child kind | `http_api` |
| Parent | [architecture.md](#dev-architecture) |
| Status | Draft |
| Date | 27/11/2026 |

> Stack: Feathers.js v4 · Node.js · Objection.js · Mongoose (`eci`) · Solr (`feathers-solr-node`) · MySQL · RabbitMQ (qua ingestor HTTP)
>
> Repo conventions: `docs/index.md`, `.cursor/rules/architecture/code-organization.mdc`, `.cursor/rules/architecture/*`, `.cursor/rules/coding/*`
>
> Validation: `docs/validate-joi-schema-hook.md`
>
> **Artefacts triển khai** (trong repo SL-API, nếu có Spec Kit):
> plan · research · data-model · contracts · tasks · quickstart — đường dẫn [TBD - cần Dev xác nhận] (tạo khi chạy SpecKit)

Khảo sát `social-listening-api` branch `development` @ `302f4593d` (25/11/2026). Tên service, field, `appCode` mới trong file là **đề xuất**.

---

## Table of contents

- [1. Scope](#1-scope)
- [2. Module layout](#2-module-layout)
- [3. Cross-cutting concerns](#3-cross-cutting-concerns)
- [4. Capabilities](#4-capabilities)
- [5. Errors & contracts](#5-errors--contracts)
- [6. Verification](#6-verification)
- [7. Open questions](#7-open-questions)

---

## 1. Scope

### 1.1 IN

- Danh sách field đang mở, sort theo thứ tự tạo (BR-04).
- Lọc danh sách PI theo dynamic field: khoảng số, chứa chuỗi, chưa có value; AND với filter khác và `Search` (BR-06, BR-07).
- Ghi value 1 PI: kiểm quyền, kiểm shape request, bỏ qua khi value không đổi, ghi value + phát 1 event audit log (BR-09, BR-10, BR-18, BR-19, EC-05, EC-14).
- Đếm xem trước số PI bị ghi đè / mất value (BR-14, BR-15, EC-15).
- Gắn / gỡ hàng loạt: kiểm quyền lúc chốt, chốt tập PI (BR-12); < 1.000 PI ghi ngay bằng 1 update request, không ghi bù (lệch EC-03 — chốt B1); ≥ 1.000 PI tạo tracker + publish cho worker `ynm-ecomheat` (BR-16).
- Chi tiết dynamic field 1 PI: value hiện tại + lịch sử đọc từ audit log Mongo (BR-20, EC-16).
- API nội bộ để team khác tạo / xóa field (quyền `eca/dynamic-field-definitions` trong MySQL, gán role sau): chặn trùng `code`, chỉ xóa khi 0 PI còn value (BR-04, BR-21) — §4.8. Không có UI.
- **Không** kiểm luật value phía server — chỉ FE kiểm, như các field đang có. Chốt BA 30/11/2026: giữ hành vi cũ — xem [_code-vs-business-gaps.md](#dev-code-vs-business-gaps) mục B5.

### 1.2 OUT

- UI — [eca-tool.md](#dev-packages-dynamic-field-product-management-eca-tool).
- Worker job nền — [ynm-ecomheat.md](#dev-packages-dynamic-field-product-management-ynm-ecomheat).
- DDL MySQL, schema Solr, seed field — TDU `dynamic-field-foundation`.
- Report Synchronization (Sync Mode mới, BR-27) — [`../dynamic-field-report-sync/social-listening-api.md`](#dev-packages-dynamic-field-report-sync-social-listening-api).

### 1.3 Deliverables cho Dev

- 6 service mới (5 cho màn hình + 1 API nội bộ `eca/dynamic-field-definitions`) + 1 hook lọc trên service có sẵn (§2.2).
- Hằng số `DYNAMIC_FIELD` (§3.4), `tracker_type` mới, routing key mới.
- Bảng `appCode` (§5).

---

## 2. Module layout

Service dưới `src/services/eca/<svc>/<child>/` được `src/services/auto.index.js` tự đăng ký thành `eca/<svc>/:id/<child>`, trừ khi child tự `app.use`. Scaffold bằng `npm run generate` (Plop).

### 2.1 Cấu trúc thư mục (dự kiến)

```text
src/
├── constants/eci/DYNAMIC_FIELD.js            # mới — APP_CODE, ACTION_TYPE, ngưỡng, TRACKER_TYPE
├── dispatcher/
│   ├── solr/solrEcaAdapter.js                # có sẵn — client Solr product_items
│   └── eca-rabbitmq/constants.js             # có sẵn — thêm routing key job nền
├── helpers/eca/dynamic-fields/               # mới
│   ├── build-field-code.js                   # name → code → solr_field (dùng chung với seed foundation)
│   ├── build-filter-query.js                 # điều kiện dynamic field → fq
│   └── resolve-scope.js                      # tick ID / bộ lọc → tập PI đã chốt
├── hooks/eca/
│   ├── dynamic-fields/authorize-dynamic-field-permission.js  # mới — quyền 5 path mới (§3.1)
│   └── product-item/filter-dynamic-fields.js # mới — before.find của eca/product-item
└── services/eca/
    ├── dynamic-fields/                       # mới — danh sách field
    ├── dynamic-field-definitions/            # mới — API nội bộ tạo / xóa field (§4.8)
    ├── product-item/                         # có sẵn
    │   ├── dynamic-field-values/             # mới — ghi 1 PI
    │   ├── dynamic-field-preview/            # mới — đếm xem trước
    │   ├── dynamic-field-bulk/               # mới — Set / Clear hàng loạt
    │   └── dynamic-field-detail/             # mới — chi tiết + lịch sử
    └── trackers/                             # có sẵn
```

### 2.2 Endpoint / service registry

| Path | Method(s) | Ref (FRD/US) | Type | Ghi chú |
|------|-----------|--------------|------|---------|
| `eca/dynamic-fields` | `GET` find | BR-04, BR-22 · US-01, US-06-AC-11 | Objection | Mới — field đang mở, sort theo thứ tự tạo, không phân trang. Dùng cả ở popup `Create Sync Request` (TDU `dynamic-field-report-sync`) |
| `eca/dynamic-field-definitions` | `POST` create · `DELETE` remove `:id` | BR-04, BR-21 · US-08 | Custom | Mới — **API nội bộ** cho team khác tạo / xóa field, không có UI. Quyền riêng `create` / `delete-any` (§3.1, §4.8) |
| `eca/product-item-listing` | `POST` create (= search) | BR-05 → BR-07 · US-01, US-02 | Reuse | Có sẵn — gọi `eca/product-item.find`; thêm hook lọc |
| `eca/product-item/dynamic-field-values` | `PATCH` | BR-09, BR-10 · US-03 | Custom | Mới — 1 PI × 1 field |
| `eca/product-item/dynamic-field-preview` | `POST` | BR-14, BR-15 · US-04, US-05 | Custom | Mới — đếm trên phạm vi |
| `eca/product-item/dynamic-field-bulk` | `POST` | BR-11 → BR-16 · US-04, US-05, US-07 | Custom | Mới — `set` / `clear` |
| `eca/product-item/dynamic-field-detail` | `GET` get `:id` | BR-20 · US-01 | Custom | Mới |
| `eca/trackers` | `GET` find / get | BR-16, BR-17 · US-07 | Reuse | Có sẵn — FE poll ô `Progress` |

### 2.3 Tách file spec con

Không tách. Phần Report Sync nằm ở TDU `dynamic-field-report-sync`.

---

## 3. Cross-cutting concerns

### 3.1 Authentication & authorization

| Thành phần | File / vị trí | Behaviour |
|------------|--------------|-----------|
| Global `authorize()` | `src/app.hooks.js` → `src/hooks/authorization/standard.js` | CASL: `resource_code === context.path` (hoặc `all`); find / get → read, create → create, patch / update → update. Xem `docs/authorization-system.md` |
| Industry scope | `src/hooks/eca/check-industries-access.js` | Theo `page_access: 'management'` |
| Hook quyền path mới | `src/hooks/eca/dynamic-fields/authorize-dynamic-field-permission.js` (mới) | Kiểm `eca/product-item` · `read-any` / `update-any` thay CASL theo path (§3.1). Riêng `eca/dynamic-fields` find nhận thêm `eca/report-synchronization` · `create`. Không seed permission cho 5 path này. Tên hook không gắn `product-item` vì hook nhận cả quyền Report Sync |
| API nội bộ `eca/dynamic-field-definitions` | Global `authorize()` chuẩn | CASL theo path, quyền trong MySQL `permissions`: `eca/dynamic-field-definitions` · `create` (POST) và · `delete-any` (DELETE — `remove` nhận `delete-any`, `docs/authorization-system.md` dòng 205). Tạo bằng migration (`sl-api-migrates`), **không** `isAutoPermission`. Gán vào role có sẵn: việc sau (§4.8) |

- Quyền nghiệp vụ ↔ resource code: `Can view product item management` = `eca/product-item` · `read-any`; `Can edit product item` = `eca/product-item` · `update-any`.
- CASL kiểm theo **path**, nên path mới là resource code mới. FRD cấm thêm quyền **nghiệp vụ** mới (BR-01).
- **Chốt đề xuất 27/11/2026 (Dev review): phương án B.** 5 path mới bỏ kiểm CASL theo path, dùng hook riêng `authorize-dynamic-field-permission` kiểm quyền có sẵn của `eca/product-item`:
  - find `eca/dynamic-fields` → `eca/product-item` · `read-any` (`Can view product item management`) **hoặc** `eca/report-synchronization` · `create` (quyền tạo sync request). Lý do: tooltip `Sync Only Segmentation` (BR-22, FRD 1.6) đọc danh sách field. Tooltip hiện với mọi user mở được popup `Create Sync Request`, như tooltip `Sync All Fields`. Danh sách chỉ có định nghĩa field, không có dữ liệu PI.
  - get `dynamic-field-detail` → `read-any` (`Can view product item management`) — không đổi.
  - patch / create (`dynamic-field-values`, `dynamic-field-preview`, `dynamic-field-bulk`) → `update-any` (`Can edit product item`).
  - **Không** seed resource code mới cho 5 path — foundation không cần dòng `permissions` cho các path này.
  - Một nguồn quyền, khớp BR-01; role đổi quyền `eca/product-item` thì 5 path tự theo.
  - Khác chuẩn CASL theo path của repo → ghi rõ trong hook và `docs/authorization-system.md`, gồm ngoại lệ `eca/report-synchronization` · `create` của `GET eca/dynamic-fields`.
- **Đối chiếu mapping field (07/12/2026):**

  | API mapping field | Cách kiểm quyền | Nguồn |
  |---|---|---|
  | `POST eca/product-item/bulk-action` (`Set Model` / `Set Brand` theo bộ lọc) | CASL chuẩn theo path: `eca/product-item/bulk-action` · `create`. `before.create` không kiểm `eca/product-item` · `update-any` | `sl-api-migrates` `20231003072004_add_permission_update_product_item_bulk_action.js`: tạo quyền và gán `basic_role` |
  | `GET eca/labels`, `eca/brands`, `eca/models`, `eca/product-lines` (danh sách chọn value) | CASL chuẩn theo path (`eca/labels` · `read` …), thêm `checkIndustriesAccess` ở brands / product-lines | `20230418065332_create_label_permission.js` … — quyền tạo bằng migration, gán qua form role |

  Dynamic field **không** chép mẫu này:
  - Gán quyền path mới cho `basic_role` như `bulk-action` → mọi user gọi thẳng API ghi được value, trái BR-02.
  - Thêm resource code mới (`eca/dynamic-fields` · `read` …) → hiện trên form role thành quyền mới, trái BR-01; role đang có cũng phải gán thêm.
  - Giữ phương án B: một nguồn quyền `eca/product-item`. Phần giống mapping field: list field chỉ trả định nghĩa (như list label), ghi hàng loạt dùng tracker + queue như `bulk-action`.

- Ghi value (1 PI và hàng loạt) bị từ chối khi thiếu quyền sửa, kể cả gọi thẳng API (BR-02). Job nền chỉ kiểm quyền **lúc chốt** (EC-07).
- API nội bộ `eca/dynamic-field-definitions` **không** đi qua hook `authorize-dynamic-field-permission`: user có `Can edit product item` không được tạo / xóa field. Quyền vận hành, seed ở [foundation sl-api-migrates.md §4.4](#dev-packages-dynamic-field-foundation-sl-api-migrates).

### 3.2 Data stores

| Store | Dùng cho | Connection / accessor | Ghi chú |
|-------|----------|------------------------|---------|
| Solr `product_items` | Đọc / lọc / ghi value | `src/dispatcher/solr/solrEcaAdapter.js` | Ghi atomic update `{<f>: {set: v}}` như `many-update`. Tên field theo foundation §7 (đề xuất `dynamic_field_number_<code>` / `dynamic_field_text_<code>`). Mọi lượt ghi dynamic field gửi `commitWithin=1000` (§3.5) |
| MySQL (bảng định nghĩa field) | Danh sách field | Objection | DDL ở foundation `sl-api-migrates` |
| Mongo `eci` — `audit_log_headers`, `audit_log_values` | Đọc lịch sử thao tác (BR-20) | `app.get('mongooseEciClient')` (`src/mongoose.js`, config `mongodb.eci`); model mới ở `src/models/eca/` theo mẫu `report-synchronizations.model.js` | Collection sẵn có, `ynm-ecomheat` ghi — §3.6 |
| MySQL `monitoring_app_new.trackers` | Job nền | `src/models/trackers.model.js` · service `eca/trackers` | `tracker_type` mới |
| RabbitMQ | Publish job nền; publish event audit log | `src/dispatcher/eca-rabbitmq/RabbitMQProvider.js` — HTTP tới ingestor | Exchange `ynm-eca`; audit: `sendToQueue(ECA_QUEUE.AUDIT_LOG_EVENT, messages)` như `many-update` |

- VN / TH: đợt 1 chỉ release VN. 2 deployment riêng, mỗi bên có collection và DB riêng ([architecture.md §2](#dev-architecture)). Đọc collection PI từ `solr.collection.eca_product_items`, **không** viết cứng tên: branch TH đã đặt `th_product_items`.

### 3.3 Validation / helpers / libraries

| Tên | Path | Dùng bởi |
|-----|------|----------|
| Request schemas | `src/services/eca/…/<service>.schemas.js` | `validateJoiSchema` (`src/hooks/commons/validate-joi-schema.js`, Joi 13.7) |
| Build fq | `src/helpers/eca/dynamic-fields/build-filter-query.js` (mới) | Hook lọc + preview |
| Chốt phạm vi | `eca/restricted-product-item-filters` (có sẵn) + `parseSolrQuery` | Bulk theo bộ lọc |
| Ghi người sửa | `setUpdatedByUser` (dùng ở `many-update`) | Ghi 1 PI + bulk |

Kiểm luật value (Number / Text): **không áp dụng ở API**. Chốt BA 30/11/2026: giữ hành vi cũ — xem [_code-vs-business-gaps.md](#dev-code-vs-business-gaps) mục B5. Endpoint ghi PI hiện có cũng không kiểm value. API chỉ kiểm shape request bằng hook Joi có sẵn (`field_id` là số, `value` là chuỗi / số / `null`).

Hệ quả: gọi thẳng API hoặc migration 07-F02 có thể ghi value sai luật FRD. Lệch FRD — BA đã chấp nhận.

### 3.4 Constants & config

- `src/constants/eci/DYNAMIC_FIELD.js` (mới, mẫu `src/constants/eci/LABEL_VALIDATION.js`):
  - `ACTION_TYPE = { SET_FIELD: 'set_field', CLEAR_FIELD: 'clear_field' }`.
  - `SYNC_THRESHOLD = 1000` · `BULK_LIMIT = 50000`. Hằng số luật value (`0 – 1.000.000`, `255`) chỉ ở FE — chốt B5.
  - `TRACKER_TYPE = { SET: 'dynamic_field_set', CLEAR: 'dynamic_field_clear' }` — trùng chuỗi với `ynm-ecomheat`, `eca-tool`.
- `src/dispatcher/eca-rabbitmq/constants.js`: thêm `ECA_QUEUE.DYNAMIC_FIELD_BULK = 'ecomheat.dynamic_field_bulk'` (đề xuất). Branch TH đổi thành `'th.ecomheat.dynamic_field_bulk'`, như `AUDIT_LOG_EVENT` đang có. Không được dùng chung queue: worker VN sẽ tra `tracker_id` của TH trong DB VN và có thể trúng job khác.

### 3.5 Data freshness — FRD S4.1

**Chốt đề xuất 27/11/2026 (Dev review):**

- Mọi lượt ghi dynamic field trên Solr gửi `commitWithin=1000`: ghi 1 PI (§4.3), ghi ngay < 1.000 PI (§4.5), worker job nền ([ynm-ecomheat.md §4.1](#dev-packages-dynamic-field-product-management-ynm-ecomheat)).
- Soft commit tự động 15 giây (`autoSoftCommit` `maxTime` 15000) không đạt "thấy value ở lần nạp lại kế tiếp": user nạp lại trong 15 giây sau khi ghi có thể chưa thấy value. `commitWithin=1000` đưa value lên searcher trong ≤ 1 giây.
- Benchmark tải Solr trên staging (job 50.000 PI + 11 job song song). Vượt mốc FRD S4 (job 50.000 PI P95 ≤ 15 phút; danh sách PI P95 ≤ 3 giây) thì phương án dự phòng: chunk job nền dùng soft commit mặc định, chỉ chunk cuối gửi `commitWithin` — [TBD - cần Dev xác nhận].

### 3.6 Lịch sử thao tác — audit log Mongo — BR-19, BR-20

**Chốt BA 30/11/2026:** lịch sử dynamic field lưu ở **audit log Mongo hiện có của PI** — `audit_log_headers` + `audit_log_values` (DB Mongo `ecomheat_*`). Không bảng MySQL, không collection mới. Thay thiết kế 2 pha `pending` / `committed` + sweeper (Chốt đề xuất 27/11/2026 — bỏ).

**Hiện trạng (code 30/11/2026):**

- `many-update` (`setupAuditLog`) đọc PI cũ trên Solr, publish `{ new, raw, table: 'product_item', user }` vào queue `ecomheat.audit_log_event`.
- `ynm-ecomheat` `AuditLogEventWorker` ghi 1 header (`record_pk`, `table`, `user`, `action`) + 1 value cho mỗi field đổi (`field_name`, `previous_value`, `new_value`). Không field nào đổi → xóa header.
- Chưa có API / màn hình nào đọc 2 collection này.

**Map 1 dòng lịch sử BR-19:**

| BR-19 | Nơi lưu |
|---|---|
| PI | header `record_pk`, `table = 'product_item'` |
| Người thao tác (gồm tài khoản hệ thống 07-F02) | header `user` |
| Thời điểm | header `created_at` |
| `set_field` / `clear_field` | header `action` — giá trị mới (hiện chỉ có `update`) |
| Field | value `field_name` = `solr_field` (vd `dynamic_field_number_pack_size`). Tên hiển thị lấy từ bảng định nghĩa field, gồm field đã xóa |
| Value sau thao tác | value `new_value` (`null` khi gỡ) |
| Value trước (thêm, không bắt buộc theo BR-19) | value `previous_value` |

**Message** (đường API) — 1 message cho mỗi PI × field đổi value. Job nền ghi cùng nội dung, gọi thẳng:

```json
{ "new": { "id": "<pi>", "<solr_field>": "<value mới> | null" },
  "raw": { "id": "<pi>", "<solr_field>": "<value cũ> | null" },
  "table": "product_item", "user": 123,
  "action": "set_field | clear_field" }
```

- `new` **chỉ** có `id` + đúng 1 dynamic field. Không kèm `updated_by` / `updated_at` / field khác — worker ghi 1 value cho mỗi field khác `raw` trong `new`.
- Nhánh industry–brand của worker không chạy: `raw` / `new` không có `industry_id`, `brand_id`.
- Sửa worker cần cho message này (`null`, `0`, index): [ynm-ecomheat.md §4.4](#dev-packages-dynamic-field-product-management-ynm-ecomheat).

**Thứ tự ghi** — dùng chung 1 PI, < 1.000 PI, job nền:

1. Đọc value hiện tại trên Solr của tập PI → value cũ.
2. Diff với value đích theo *So value* (dưới) → PI đổi value. Không đổi → không ghi, không message (BR-10).
3. Solr atomic update `set` cho PI đổi value, `commitWithin=1000`, mỗi doc kèm `_version_: 1` (EC-05, [solr-schemas.md §3.2](#dev-packages-dynamic-field-foundation-solr-schemas)).
4. Ghi lịch sử cho PI **đã ghi Solr thành công** — luôn sau bước 3, không trước:
   - API (1 PI, < 1.000 PI): publish message vào `ecomheat.audit_log_event` như `many-update`; `AuditLogEventWorker` của `ynm-ecomheat` ghi header + value (bất đồng bộ).
   - Job nền: `DynamicFieldBulkWorker` ghi thẳng qua `AuditLogWriter` trong cùng pod, không qua queue ([ynm-ecomheat.md §4.1](#dev-packages-dynamic-field-product-management-ynm-ecomheat) bước 6).

**So value** — diff BR-10:

- NULL-safe: `null` = `null`; `null` ≠ mọi value. Gỡ = `null`; Solr không có field = `null`.
- Text: so chính xác từng ký tự — phân biệt hoa thường và dấu (BR-10).
- Number: so theo giá trị số (Solr `double`). Hiển thị dùng helper [foundation overview §6.5](#dev-packages-dynamic-field-foundation-overview).

**PI bị xóa giữa bước 1 và 3 (EC-05):** Solr trả `409`, không tạo doc rác. Solr có thể đã ghi một phần doc của request (`product_items` không bật `TolerantUpdateProcessorFactory`). Xử lý:

- đọc lại id tập PI bằng realtime get `/get?ids=…` (không dùng `/select`: `autoSoftCommit` 15 s nên search có thể vẫn thấy doc vừa xóa); PI không còn → SKIP, không phát message;
- gửi lại update cho PI còn lại (`set` idempotent);
- tối đa 3 vòng; vẫn `409` → xử lý như Solr lỗi.

**PI bị archive giữa bước 1 và 3:** `_version_: 1` không chặn → value vẫn ghi lên PI archive và có dòng lịch sử. Doc vẫn hợp lệ. **Chốt 07/12/2026: chấp nhận** ([_code-vs-business-gaps.md](#dev-code-vs-business-gaps) *Đã chốt*).

**Rủi ro đã chấp nhận** (theo chốt BA — đổi lấy dùng chung audit log PI):

- **Mất dòng lịch sử:** Solr ghi xong nhưng publish lỗi, hoặc request / pod chết giữa bước 3 và 4 → value đã đổi, không có dòng. Publish lỗi → log `error` kèm nguyên payload để phát lại tay; API vẫn trả thành công (value đã đổi). Job nền: Mongo lỗi thì thử lại (không mất); chỉ mất khi pod chết đúng giữa bước 3 và 4. Cùng mức rủi ro với audit log của `many-update` hôm nay. Lệch BR-19 ("mỗi lần value đổi ghi 1 dòng") ở trường hợp lỗi — ghi ở [_code-vs-business-gaps.md](#dev-code-vs-business-gaps) *Đã chốt*.
- **Trùng dòng lịch sử:** không chống trùng — giữ hành vi audit log hiện có (chốt 30/11/2026; cơ chế chống trùng nếu cần sẽ làm ở feature khác, ngoài scope). Trùng khi:
  - `AuditLogEventWorker` ghi xong nhưng chết trước khi ack → RabbitMQ giao lại event → ghi thêm 1 dòng giống hệt;
  - job nền thử lại trong cùng process sau lỗi Mongo giữa bước ghi lịch sử (giữ kết quả diff — [ynm-ecomheat.md §4.1](#dev-packages-dynamic-field-product-management-ynm-ecomheat)) → dòng đã ghi ở lần trước bị ghi lại.
  - Chunk giao lại **không** gây trùng: diff đọc lại Solr, PI đã ghi tính không đổi.
- **Trễ (đường API):** lịch sử hiện sau khi `AuditLogEventWorker` xử lý message — ghi 1 PI kiểm ≤ 10 giây (§6); lượt < 1.000 PI đẩy tới 999 message → độ trễ tới dòng cuối [TBD - cần Dev xác nhận] qua benchmark. Job nền ghi thẳng nên lịch sử có cùng lúc với value. Value thấy ở lần nạp lại kế tiếp (≤ 1 giây, §3.5).

---

## 4. Capabilities

### 4.1 Danh sách field — BR-04

#### Mục tiêu

Một nguồn danh sách field cho 5 chỗ của BR-04:
- Product Management: Column picker, nhóm `Segmentation` của panel `Filter By`, dropdown chọn field ở 2 popup hàng loạt.
- Report Synchronization: tooltip `Sync Only Segmentation` của popup `Create Sync Request` ([../dynamic-field-report-sync/eca-tool.md](#dev-packages-dynamic-field-report-sync-eca-tool)).

Field mở ở DB hiện từ lần nạp kế tiếp, không cần release.

#### Services & hooks

- `eca/dynamic-fields` (Objection, read-only). Hook: `authorize-dynamic-field-permission` (§3.1) — `eca/product-item` · `read-any` hoặc `eca/report-synchronization` · `create`.

#### Data flow (intent)

| Bước | Store | R/W | Intent |
|------|-------|-----|--------|
| 1 | MySQL bảng định nghĩa field | R | Field chưa xóa, sort theo thứ tự tạo |

#### API sketch

`GET eca/dynamic-fields` → `[{ id, name, code, type: 'NUMBER' | 'TEXT', solr_field, created_at }]`. Không phân trang (field tăng 2 – 3 field / quý — BR-04, PRD-07 S4). Field đã xóa không trả về (BR-21).

### 4.2 Lọc danh sách PI — BR-05 → BR-07

#### Mục tiêu

Lọc theo dynamic field trong cùng query danh sách PI; P95 ≤ 3 giây cho trang 100 dòng trên ≥ 1 triệu PI.

#### Services & hooks

- Thêm `filterDynamicFields` vào `before.find` của `eca/product-item` (`product-item.hooks.js`), **trước** `wrapper()` và `omitInvalidQueryField`.

#### Data flow (intent)

| Điều kiện | fq |
|---|---|
| `min` / `max` | `<f>:[min TO max]`; thiếu một đầu thì `*`; gồm 2 đầu mút; PI trống tự bị loại |
| `contains` | Trim; query theo field type chốt ở foundation §7 — không phân biệt hoa thường, có phân biệt dấu; escape ký tự đặc biệt Solr |
| `missing` | `-<f>:[* TO *]` — cùng mẫu `unknown_model` (`{'-model_id': '[* TO *]'}`) |

AND với điều kiện khác qua `setFqParams` (`src/utils/feathers-solr.js`). Không làm tròn `min` / `max` — so theo giá trị số.

`min` / `max` từ FE có thể là **số thập phân** (vd `1.5`) — FE dùng `rangeNumber` + `allowDecimal` (Chốt BA 30/11/2026 — [_code-vs-business-gaps.md](#dev-code-vs-business-gaps) mục A3 + B4). Joi kiểm shape bằng `Joi.number()` (nhận chuỗi số); dựng fq bằng giá trị số, không làm tròn.

#### API sketch

Body `eca/product-item-listing`:

```json
{ "dynamic_fields": [
  { "field_id": 1, "min": 1, "max": 20 },
  { "field_id": 4, "contains": "hộp" },
  { "field_id": 2, "missing": true }
] }
```

Rủi ro đã thấy:
- `omitInvalidQueryField` lọc key theo `getSchemaField()` — field Solr dynamic phải được nhận là hợp lệ.
- `dataRow.js` có whitelist field (gồm `labels`) — thêm field dynamic vào whitelist / `$select`.

### 4.3 Ghi value 1 PI — BR-09, BR-10, BR-18, BR-19, EC-05, EC-14

#### Mục tiêu

Lưu value 1 PI × 1 field, P95 ≤ 2 giây. Không đổi value thì không ghi gì.

#### Services & hooks

- `eca/product-item/dynamic-field-values` — `before.patch`: hook quyền sửa (§3.1) → `checkIndustriesAccess` → Joi (shape request).

#### Data flow (intent)

| Bước | Store | R/W | Intent |
|------|-------|-----|--------|
| 1 | — | — | Auth (hook quyền §3.1) → industry scope → Joi (shape) |
| 2 | MySQL | R | Field tồn tại + kiểu. Không kiểm luật value — chốt B5 |
| 3 | Solr PI | R | PI tồn tại, `is_archive = false`; đọc value hiện tại |
| 4 | — | — | Value không đổi theo §3.6 *So value* (NULL-safe, Number so theo giá trị số, Text phân biệt hoa thường và dấu) → `{changed: false}`, không ghi gì |
| 5 | Solr PI | W | Atomic `{<f>: {set: v}}`; gỡ = `{set: null}`; `setUpdatedByUser`; `commitWithin=1000`; kèm `_version_: 1` (chỉ cập nhật doc đang tồn tại) |
| 6 | RabbitMQ | W | Publish 1 message audit (§3.6): `action` = `set_field` / `clear_field`, `raw` = value đọc ở bước 3 |

Nhất quán value ↔ lịch sử — **Chốt BA 30/11/2026:** audit log Mongo §3.6.

- Bước 5 lỗi → value không đổi, không message, trả lỗi → FE giữ ô sửa (EC-14).
- Bước 5 trả `409` (PI bị xóa sau bước 3 — EC-05) → không message, trả `400 DYNAMIC_FIELD_PI_UNAVAILABLE`. Không tạo doc rác.
- Bước 6 lỗi → value đã ghi; log `error` kèm payload, trả thành công. Thiếu dòng lịch sử — rủi ro đã chấp nhận (§3.6).

After-hook `update-product-item-side-effects.js` hiện publish `eca.update_directly_product_item` cho mỗi lần ghi PI. Ghi dynamic field có phát event này không: §7 #3. Event `ecomheat.audit_log_event`: **có** — chính là đường ghi lịch sử (§3.6).

#### API sketch

`PATCH eca/product-item/dynamic-field-values/:product_item_id` `{ field_id, value | null }` → `{ changed, value }`.

### 4.4 Đếm xem trước — BR-14, BR-15, EC-15

#### Mục tiêu

Con số PI bị ghi đè (Set) / mất value (Clear) trên phạm vi; P95 ≤ 3 giây ở 50.000 PI.

#### Services & hooks

- `eca/product-item/dynamic-field-preview` — `before.create`: quyền sửa → Joi → `resolve-scope` (không chốt ID, chỉ dựng query).

#### Data flow (intent)

| Bước | Store | R/W | Intent |
|------|-------|-----|--------|
| 1 | Solr PI | R | `$limit: 0` trên phạm vi → `total` |
| 2 | Solr PI | R | `$limit: 0` + `<f>:[* TO *]` (Set) hoặc `(<f1>:[* TO *] OR …)` (Clear) → `affected` |

- Phạm vi tick ID (tới 50.000 ID): `{!terms f=id}` trong body POST, không ghép `id:(a OR b …)`.
- Phạm vi bộ lọc: qua `restricted-product-item-filters`.

#### API sketch

`POST eca/product-item/dynamic-field-preview` `{ scope, field_ids }` → `{ total, affected }`.

### 4.5 Gắn / gỡ hàng loạt — BR-11 → BR-17, EC-03, EC-05, EC-06

#### Mục tiêu

Một request cho mọi cỡ phạm vi; server quyết định ghi ngay hay tạo job.

#### Services & hooks

- `eca/product-item/dynamic-field-bulk` — `before.create`: quyền sửa → Joi (shape) → `checkHealthQueueRabbit` (mẫu Report Sync) → `resolve-scope`.

#### Data flow (intent)

1. **Chốt tập PI** (BR-12) ngay lúc request: tick ID dùng nguyên; bộ lọc → `restricted-product-item-filters` + đọc ID bằng `cursorMark`. Vượt 50.000 → `400`.
   - Luồng `Set Label` theo bộ lọc hiện **chốt câu query** (`trackers.filters` = JSON bộ lọc, `bulk-action.hooks.js`), không chốt tập ID. BR-12 yêu cầu chốt **tập PI** → không dùng lại nguyên mẫu đó.
2. **< 1.000 PI — ghi ngay bằng 1 update request, không ghi bù:**
   - Chốt BA 30/11/2026: giữ hành vi cũ — xem [_code-vs-business-gaps.md](#dev-code-vs-business-gaps) mục B1. Thao tác hàng loạt đang có (`Set Label`) cũng không rollback.
   - Lịch sử theo §3.6 (Chốt BA 30/11/2026):
     1. Đọc value hiện tại của tập PI; bỏ PI bị xóa / archive (EC-05), bỏ PI value không đổi (BR-10 — so theo §3.6 *So value*).
     2. 1 update request Solr cho PI đổi value, `commitWithin=1000`, mỗi doc kèm `_version_: 1`. `409` (PI bị xóa sau bước 1) → PI đó tính SKIP, xử lý như §3.6.
     3. Publish message audit cho PI đã ghi (1 lần `sendToQueue` với mảng message, như `many-update`).
   - **Solr lỗi ở bước 2** (không phải `409`) → Solr không có transaction nhiều document nên **có thể** một phần PI đã đổi value. Đọc lại tập PI bằng `/get?ids=…`; PI đã mang value đích → vẫn publish message audit cho PI đó (lịch sử khớp phần đã ghi thật). Trả lỗi, FE hiện `bulk.updateFailed`. Lệch FRD EC-03 — BA đã chấp nhận B1.
   - **Publish lỗi ở bước 3** → value đã ghi; log `error` kèm payload, trả thành công. Thiếu dòng lịch sử — rủi ro đã chấp nhận (§3.6).
   - Trả `{ mode: 'sync', ok, skipped, total }`.
3. **≥ 1.000 PI — job nền, theo mẫu Sync Request** (chốt 26/11/2026; mẫu: `services/eca/report-synchronization/hooks/send-synchronization.js`):
   1. Tập ID đã chốt ở bước 1 (≤ 50.000).
   2. INSERT `trackers` **theo mẫu mapping field** (`Set Label` — `push-label-action-to-queue.class.js` ghi `status: PROCESSING`; `bulk-action.hooks.js` để default `PROCESSING` của model): `tracker_type` mới, `status = PROCESSING`, `created_by` = user gửi request (bắt buộc — worker dùng làm `user` của header audit log), `loaded_count` = tổng PI, `processed_count = 0`; `metadata` = `{ action, field_id(s), value, chunk_total }`. **Không** ghi danh sách ID vào tracker.
   3. Chia tập ID thành chunk **200 ID** (như `CHUNK_SIZE` của Sync Request) → mỗi chunk một message `{ tracker_id, chunk_no, product_item_ids }` (hoặc filter `id:(…)` như Sync). 50.000 PI → 250 message.
   4. Publish toàn bộ message vào queue job nền (tên queue đề xuất `ecomheat.dynamic_field_bulk` — [TBD - cần Dev xác nhận]).
   5. Publish lỗi → xóa tracker, trả `500` (mẫu `publishMessages` của `bulk-action`). Không để tracker mồ côi trên ô `Progress`.
      - Tracker phải insert xong (commit) **trước** khi publish, để worker luôn đọc thấy tracker của chunk hợp lệ.
      - Publish lỗi không đảm bảo 0 message đã vào queue (vd timeout sau khi ingestor đã nhận). Chunk còn lại trong queue không có tracker → worker log, ack, không ghi ([ynm-ecomheat.md §4.1](#dev-packages-dynamic-field-product-management-ynm-ecomheat) bước 1). Chunk worker đã ghi trước khi tracker bị xóa giữ nguyên value; user chạy lại lượt đó được vì ghi là `set`.
   6. Trả `{ mode: 'async', tracker_id }`.
   - **Tập PI đã chốt nằm trong message queue** — không lưu `trackers.metadata`, không bảng riêng, không Redis. Hết hạn chờ không phải lo vì queue durable (quorum) không có TTL.
   - Kích thước chunk: 200 theo Sync Request; Dev có thể chỉnh khi benchmark NFR job nền — [TBD - cần Dev xác nhận].

#### API sketch

`POST eca/product-item/dynamic-field-bulk` `{ action: 'set' | 'clear', field_id | field_ids, value?, scope: { product_item_ids } | { filters } }` → `{ mode: 'sync', ok, skipped, total }` hoặc `{ mode: 'async', tracker_id }`.

### 4.6 Chi tiết dynamic field 1 PI — BR-20, EC-16

#### Mục tiêu

Value hiện tại mọi field + lịch sử, P95 ≤ 2 giây với ≤ 200 dòng.

#### Services & hooks

- `eca/product-item/dynamic-field-detail` — `before.get`: hook quyền xem (§3.1) → `checkIndustriesAccess`. Join tên user (header `user` → `users`) bằng `customRelationship` như các service ECA khác.

#### Data flow (intent)

| Bước | Store | R/W | Intent |
|------|-------|-----|--------|
| 1 | MySQL | R | Danh sách field đang mở |
| 2 | Solr PI | R | Value hiện tại |
| 3 | Mongo `audit_log_headers` | R | `{ record_pk: id, table: 'product_item', action: { $in: ['set_field', 'clear_field'] } }`, sort `created_at` giảm dần, limit 200 — index `{ record_pk, table, created_at }` ([ynm-ecomheat.md §4.4](#dev-packages-dynamic-field-product-management-ynm-ecomheat)) |
| 4 | Mongo `audit_log_values` | R | `{ audit_log_id: { $in: <id header> } }` → `field_name`, `new_value`. Map `field_name` → tên field bằng bảng định nghĩa field (gồm field đã xóa). Number hiển thị qua helper foundation §6.5 |

- Mỗi header dynamic field có đúng 1 value (1 message = 1 PI × 1 field) → 200 header = 200 dòng. Trần 200 dòng mới nhất: **chốt 07/12/2026** ([_code-vs-business-gaps.md](#dev-code-vs-business-gaps) *Đã chốt*).
- Lọc theo `action` để không lẫn header `update` của luồng sửa PI khác.

#### API sketch

`GET eca/product-item/dynamic-field-detail/:id` → `{ current: [{field_id, name, type, value|null}], history: [{created_at, user, action, field, value|null}] }`.

### 4.7 Trackers — BR-16, BR-17

- `tracker_type` là chuỗi tự do → thêm 2 giá trị, không cần DDL.
- Status: dùng `PROCESSING` → `DONE` / `FAILED` như luồng mapping field (`Set Label`, `bulk-action`) — tracker tạo ra là `PROCESSING` ngay, worker chuyển `DONE` khi `chunk_done ≥ chunk_total` ([ynm-ecomheat.md §4.1](#dev-packages-dynamic-field-product-management-ynm-ecomheat) bước 8). Điểm này khác mapping field (`processed_count ≥ loaded_count`) vì `processed_count` của dynamic field không gồm PI SKIP. **Không** dùng `QUEUED` / `INITIALIZING`: migration `20260501040000_add_queued_status_to_trackers.js` có thêm `QUEUED`, nhưng model `trackers.model.js`, `TRACKER_STATUS` của worker và ô `Progress` đều chưa dùng; comment `src/constants/eci/LABEL_VALIDATION.js` (dòng 66 – 72) ghi DB thật chưa có `QUEUED`. Job đang chờ trong queue vẫn là `PROCESSING`, tiến độ 0 % (EC-09). Không thêm trạng thái treo (EC-01) — chốt BA 30/11/2026: giữ hành vi cũ, xem [_code-vs-business-gaps.md](#dev-code-vs-business-gaps) mục B2 và [ynm-ecomheat.md §4](#dev-packages-dynamic-field-product-management-ynm-ecomheat).

### 4.8 API nội bộ tạo / xóa field — vận hành

#### Mục tiêu

Team khác mở và xóa dynamic field mà không cần Dev viết migration hay release. Thay quy trình "Dev / Data mở field ở database" (PRD-07 S6) bằng 2 endpoint nội bộ. Field tạo xong hiện ở cả 5 chỗ của BR-04 từ lần nạp kế tiếp. Field xóa xong biến khỏi 5 chỗ đó (BR-21).

"Nội bộ" nghĩa là (giữ đơn giản — chốt 07/12/2026):

- Không có màn hình — team khác gọi bằng HTTP client / service với JWT của tài khoản được cấp quyền.
- Quyền theo mẫu API nội bộ đang có của repo (ToD pipeline cho RnD — `sl-api-migrates` migration `migrations/monitoring_app_new/20261113074842_add_permissions_tod_rnd_api_for_rnd_dev_support.js`): migration tạo 2 dòng `permissions` `eca/dynamic-field-definitions` · `create` và · `delete-any`; gán 2 quyền vào **role có sẵn** của team gọi API là **việc sau**, không thuộc đợt này. Chi tiết: [sl-api-migrates.md §4.4](#dev-packages-dynamic-field-foundation-sl-api-migrates).
- Tới khi gán role: chỉ system admin (`all` · `manage`) gọi được. Quyền không hiện trên form role của FE.
- `eca-tool` không gọi 2 endpoint này.

#### Services & hooks

- `eca/dynamic-field-definitions` — service custom, `isAutoPermission: false` (như service ToD — quyền tạo bằng migration, không sinh lúc app start). Chỉ có `create` và `remove`; method khác → `405 MethodNotAllowed`. Xem danh sách field dùng `GET eca/dynamic-fields` (§4.1).
- Hook: global `authenticate('jwt')` + `authorize()` chuẩn · `validateJoiSchema` cho body `create`.
- Helper `build-field-code.js` (§2.1): `name` → `code` → `solr_field`, theo quy tắc [solr-schemas.md §4.1](#dev-packages-dynamic-field-foundation-solr-schemas). Seed 4 field go-live ở `sl-api-migrates` dùng cùng thuật toán + cùng bộ test case.

#### Tạo field — data flow

| Bước | Store | R/W | Intent |
|------|-------|-----|--------|
| 1 | — | — | Joi: `name` chuỗi, trim, 1 – 100 ký tự · `type` ∈ `NUMBER`, `TEXT` (cùng key với `GET eca/dynamic-fields` §4.1) |
| 2 | — | — | `name` có ký tự ngoài ASCII → `400 DYNAMIC_FIELD_NAME_INVALID` |
| 3 | — | — | Dựng `code`. Rỗng → `400 DYNAMIC_FIELD_NAME_INVALID` |
| 4 | MySQL bảng định nghĩa field | R | Tra theo `code`, **tính cả dòng đã xóa mềm**. Có → `409 DYNAMIC_FIELD_CODE_EXISTS`, trả field đang giữ mã đó |
| 5 | MySQL bảng định nghĩa field | W | Insert `name`, `code`, `data_type` (= `type` của body — cột MySQL giữ tên `data_type`, key API luôn là `type`), `solr_field` = `dynamic_field_<number\|text>_<code>`, `created_by` = user gọi API. Lỗi unique (2 lượt song song cùng `code`) → `409 DYNAMIC_FIELD_CODE_EXISTS` |

- Không ghi Solr: pattern `<dynamicField>` nhận field mới tự động ([solr-schemas.md §4.1](#dev-packages-dynamic-field-foundation-solr-schemas)). Field mới trống trên mọi PI.
- Sync PI → PIW / PIM và job WS / MS đọc danh sách field từ bảng → tự có field mới, không release.

#### Xóa field — data flow

| Bước | Store | R/W | Intent |
|------|-------|-----|--------|
| 1 | MySQL bảng định nghĩa field | R | Lấy field theo `:id`. Không có hoặc đã xóa → `404 DYNAMIC_FIELD_NOT_FOUND` |
| 2 | MySQL `trackers` | R | Có job nền **chưa kết thúc** trên field này: `tracker_type` ∈ {`dynamic_field_set`, `dynamic_field_clear`}, `status` ∉ {`DONE`, `FAILED`} (thực tế `PROCESSING` — §4.7), `metadata.field_id` = `:id` hoặc `metadata.field_ids` chứa `:id` (`JSON_CONTAINS`). Có → `409 DYNAMIC_FIELD_JOB_RUNNING`, trả `running_jobs: [{ tracker_id }]`. Chờ job xong rồi gọi lại |
| 3 | Solr PI — collection của deployment (`solr.collection.eca_product_items`) | R | Đếm `<solr_field>:[* TO *]`, `rows=0`. Lỗi Solr → `503 DYNAMIC_FIELD_SOLR_UNAVAILABLE`, không xóa |
| 4 | — | — | Còn ≥ 1 PI → `409 DYNAMIC_FIELD_HAS_VALUES`, trả `pi_count`. Người gọi gỡ value trước (`Clear Segmentation`, BR-15) |
| 5 | MySQL bảng định nghĩa field | W | `UPDATE … SET deleted_at, deleted_by WHERE id = :id AND deleted_at IS NULL`. 0 dòng → lượt xóa khác đã chạy trước → `404 DYNAMIC_FIELD_NOT_FOUND` |
| 6 | Solr PI — collection như bước 3 | W + R | Chờ **5 giây** (mốc P95 ≤ 5 giây của lượt ghi ngay 999 PI, FRD S4.1) cho lượt ghi đang bay xong → gửi **soft commit tường minh** (`commit=true&softCommit=true`) → đếm lại. Vẫn 0 → `200` |
| 7 | MySQL bảng định nghĩa field | W | Đếm lại ≥ 1 (có lượt ghi value chen giữa bước 3 và 5) → set lại `deleted_at = NULL`, `deleted_by = NULL` → `409 DYNAMIC_FIELD_HAS_VALUES`. Lỗi Solr ở bước 6 → cũng hoàn tác rồi `503` |

- **Bước 2 + 6 không phụ thuộc chế độ commit** (§3.5): đếm lại dùng soft commit tường minh, nên vẫn đúng khi áp phương án dự phòng (chunk job nền dùng soft commit tự động 15 giây). Chi phí: thêm 1 soft commit / lượt xóa — so sánh ở *Hiệu năng xóa field* (dưới).
- Bước 2 chặn job nền (lệch EC-10, **chốt 07/12/2026: chấp nhận** — [_code-vs-business-gaps.md](#dev-code-vs-business-gaps) *Đã chốt*); bước 6 – 7 chặn lượt ghi 1 PI / ghi ngay < 1.000 PI đã qua bước kiểm field tồn tại trước khi field bị xóa. Sau bước 5, lượt ghi mới bị chặn bằng `DYNAMIC_FIELD_NOT_FOUND` (§5); chunk job nền tới sau bị chặn ở bước 2 của worker (EC-10, [ynm-ecomheat.md §4.1](#dev-packages-dynamic-field-product-management-ynm-ecomheat)).
- **VN / TH (chốt 07/12/2026):** mỗi deployment có bảng định nghĩa field, `trackers` và collection PI riêng ([architecture.md §2](#dev-architecture)). API VN kiểm và xóa field VN; API TH kiểm và xóa field TH. Không kiểm chéo: field VN không bị chặn vì TH có field cùng `code` còn value.
- Rủi ro còn lại: job `DONE` sớm do chunk giao lại (B2, BA đã chấp nhận) — bước 2 không thấy job nhưng chunk tới muộn vẫn có thể ghi. Worker kiểm field tồn tại trước khi ghi (bước 2 của worker), nên chỉ hở khi chunk qua kiểm đó trước bước 5 nhưng ghi Solr sau lượt đếm lại ở bước 6. Không xử lý thêm.
- Không xóa dòng, không xóa value trên snapshot PIW / PIM và lịch sử (BR-21). Không tạo lại được field cùng `code` ([sl-api-migrates.md §4.1](#dev-packages-dynamic-field-foundation-sl-api-migrates)).

#### Hiệu năng xóa field — không re-index

Xóa field **không** re-index Solr:

- **Không đổi schema Solr:** value nằm dưới pattern `<dynamicField>` `dynamic_field_number_*` / `dynamic_field_text_*` khai một lần ([solr-schemas.md §4.1](#dev-packages-dynamic-field-foundation-solr-schemas)). Xóa field không sửa `managed-schema.xml`, không reload collection.
- **Không ghi document PI:** lượt xóa chỉ đi tiếp khi 0 PI còn value (bước 3 – 4). Bước 5 và 7 chỉ ghi MySQL.
- **Chi phí Solr của 1 lượt xóa:** 2 lượt đếm `rows=0` (bước 3 và 6) + 1 soft commit tường minh (bước 6).
  - Soft commit chỉ mở searcher mới để thấy dữ liệu mới nhất, không ghi lại index.
  - `product_items` và `th_product_items` đã tự soft commit mỗi 15 giây (`solrconfig.xml`: `autoSoftCommit` `maxTime` 15000, `maxDocs` 10000). Lượt ghi value còn gửi `commitWithin=1000` (§3.5).
  - So sánh: 1 lượt xóa thêm 1 soft commit. Soft commit tự động đã chạy 86.400 / 15 = 5.760 lần / collection / ngày (chưa tính `commitWithin`).
  - Nhịp xóa field: FRD / PRD chỉ có nhịp **mở** field (2 – 3 field / quý — PRD-07 S4), không có nhịp xóa [TBD - cần BA xác nhận].
  - Cache nạp sẵn khi mở searcher mới: 10 entry / cache (`autowarmCount="10"`).
- **Thời gian 1 lượt xóa:** ước tính ≈ 5 giây chờ cố định (bước 6) + thời gian soft commit + 2 lượt đếm. Chưa có mốc FRD — đo trên staging [TBD - cần Dev xác nhận sau benchmark].
- **Lúc Solr bận:** soft commit ở bước 6 có thể chờ searcher đang warm (`maxWarmingSearchers` = 2). Chỉ kéo dài thời gian lượt xóa, không chặn truy vấn đọc. Hết timeout → bước 7 hoàn tác, trả `503`, không mất dữ liệu; người gọi thử lại.

**Chi phí thật nằm ở bước gỡ value trước khi xóa** (`Clear Segmentation`, BR-15 — luồng §4.5, không nằm trong API xóa):

- Gỡ value là atomic update `set: null`: Solr ghi lại **toàn bộ** document của từng PI — tương đương re-index từng PI đó.
- Chạy như mọi lượt gỡ hàng loạt: < 1.000 PI ghi ngay; ≥ 1.000 PI là job nền chunk 200 ID, tối đa 50.000 PI / lượt, cùng NFR job nền ([overview.md §5](#dev-packages-dynamic-field-product-management-overview)).
- Field có value trên > 50.000 PI → gỡ nhiều lượt (vd 300.000 PI → 6 lượt).
- Khuyến nghị đội vận hành gỡ value field có value trên ≥ 1.000 PI (chạy job nền) ngoài giờ cao điểm — khung giờ [TBD - cần Dev xác nhận]. Đây là khuyến nghị vận hành, không phải luật hệ thống.

#### API sketch

```http
POST eca/dynamic-field-definitions
{ "name": "Pack Size", "type": "NUMBER" }

201 { "id": 1, "name": "Pack Size", "code": "pack_size", "type": "NUMBER",
      "solr_field": "dynamic_field_number_pack_size", "created_by": 123, "created_at": "…" }

409 { "appCode": "DYNAMIC_FIELD_CODE_EXISTS",
      "data": { "existing": { "id": 1, "name": "Pack Size", "code": "pack_size",
                              "type": "NUMBER", "deleted_at": null } } }
```

```http
DELETE eca/dynamic-field-definitions/4

200 { "id": 4, "name": "Pack Type", "code": "pack_type",
      "solr_field": "dynamic_field_text_pack_type", "deleted_at": "…", "deleted_by": 123 }

409 { "appCode": "DYNAMIC_FIELD_HAS_VALUES",
      "data": { "pi_count": 1520 } }

409 { "appCode": "DYNAMIC_FIELD_JOB_RUNNING",
      "data": { "running_jobs": [{ "tracker_id": 88 }] } }
```

- `DELETE` không có `:id` (xóa nhiều) → `405`.
- Mỗi lượt tạo / xóa thành công ghi log `info` kèm user, `code`, `solr_field`. Người tạo / xóa còn lưu ở `created_by` / `deleted_by`.

### Map BR → implementation

| BR (FRD) | Nơi implement |
|----------|----------------|
| BR-01, BR-02 | §3.1 |
| BR-04, BR-22 (tooltip) | `eca/dynamic-fields` (đọc bằng quyền Product Management hoặc quyền tạo sync request — §3.1) · tạo field: `eca/dynamic-field-definitions` create (§4.8) |
| BR-21 | `eca/dynamic-field-definitions` remove (§4.8) |
| BR-06, BR-07 | `filter-dynamic-fields` + `build-filter-query` |
| BR-09, BR-18 | `dynamic-field-values` |
| BR-10 | FE `eca-tool` — API không kiểm luật value (chốt B5, lệch FRD — BA đã chấp nhận) |
| BR-11 → BR-13, BR-16 | `dynamic-field-bulk` + `resolve-scope` |
| BR-14, BR-15 | `dynamic-field-preview` |
| BR-17 | tracker + worker ([ynm-ecomheat.md](#dev-packages-dynamic-field-product-management-ynm-ecomheat)) |
| BR-19 | Audit log Mongo §3.6: `dynamic-field-values`, `dynamic-field-bulk` (ghi ngay) publish `ecomheat.audit_log_event` → `AuditLogEventWorker` ghi; worker job nền ghi thẳng qua `AuditLogWriter` ([ynm-ecomheat.md §4.1](#dev-packages-dynamic-field-product-management-ynm-ecomheat) bước 6) |
| BR-20 | `dynamic-field-detail` — đọc `audit_log_headers` + `audit_log_values` |

---

## 5. Errors & contracts

Mẫu `new BadRequest(msg, { appCode })` (`src/constants/eci/LABEL_VALIDATION.js`). FE map lỗi qua `appCode` + `violation`, không parse message.

| HTTP | appCode (đề xuất) | Điều kiện | Ref |
|------|---------|-----------|-----|
| 400 | (Joi có sẵn) | Shape request sai (`field_id` không phải số, thiếu `value`…). Không có lỗi luật value — chốt B5 | — |
| 400 | `DYNAMIC_FIELD_PI_UNAVAILABLE` | PI bị xóa / archive khi ghi 1 PI | EC-05 |
| 400 | `DYNAMIC_FIELD_SCOPE_LIMIT` | Phạm vi > 50.000 PI | BR-11 |
| 400 | `DYNAMIC_FIELD_NOT_FOUND` | Field không tồn tại / đã xóa | BR-21, EC-10 |
| 403 | (hook quyền §3.1) | Thiếu quyền `read-any` / `update-any` trên `eca/product-item`. Riêng `GET eca/dynamic-fields`: thiếu cả `eca/product-item` · `read-any` lẫn `eca/report-synchronization` · `create` | BR-01, BR-02, BR-22 |
| 503 | `DYNAMIC_FIELD_QUEUE_UNAVAILABLE` | Queue không sẵn sàng khi tạo job | BR-16 |
| 400 | `DYNAMIC_FIELD_NAME_INVALID` | API nội bộ tạo field: `name` có ký tự ngoài ASCII, hoặc `code` dựng ra rỗng | §4.8 |
| 409 | `DYNAMIC_FIELD_CODE_EXISTS` | API nội bộ tạo field: đã có field cùng `code` (kể cả đã xóa) | §4.8 |
| 404 | `DYNAMIC_FIELD_NOT_FOUND` | API nội bộ xóa field: `:id` không có hoặc đã xóa | BR-21 |
| 409 | `DYNAMIC_FIELD_HAS_VALUES` | API nội bộ xóa field: còn ≥ 1 PI giữ value ở collection PI của deployment | BR-21 |
| 409 | `DYNAMIC_FIELD_JOB_RUNNING` | API nội bộ xóa field: còn job nền gắn / gỡ chưa kết thúc trên field | BR-21, EC-10 |
| 503 | `DYNAMIC_FIELD_SOLR_UNAVAILABLE` | API nội bộ xóa field: không đếm / soft commit được trên Solr — không xóa (hoặc đã hoàn tác) | BR-21 |
| 403 | (CASL chuẩn) | API nội bộ: user không có `eca/dynamic-field-definitions` · `create` (POST) / · `delete-any` (DELETE) qua role hoặc `user_permissions`, và không phải system admin | §3.1 |

---

## 6. Verification

| Loại | Mô tả |
|------|--------|
| Unit test | `build-filter-query`, `resolve-scope`, hook quyền §3.1 (role có / không `read-any`, `update-any`; `GET eca/dynamic-fields` với role chỉ có `eca/report-synchronization` · `create` → `200`, role không có quyền nào → `403`; role chỉ có `eca/report-synchronization` · `create` gọi `dynamic-field-detail` → `403`). Thư mục `test/services/eca/`. Bộ test luật value chạy ở FE (chốt B5) |
| Lệnh | `npm test` (eslint + mocha) · `npm run mocha:test` |
| Integration (staging) | Ghi 1 PI → nạp lại ≤ 1 giây thấy value (§3.5); PI bị xóa giữa bước đọc và bước ghi (chặn tạm trước bước ghi Solr): 1 PI → `400 DYNAMIC_FIELD_PI_UNAVAILABLE`, không có header audit mới; bulk 999 PI có 1 PI bị xóa → `409` → đọc lại bằng `/get` → PI đó SKIP, phần còn lại ghi xong, trả thành công, `id:<pi>` trả 0 doc; bulk 999 PI có giả lỗi Solr giữa đường → API trả lỗi; PI đã đổi value có header audit, PI chưa đổi không có (§4.5); lịch sử: gắn lần đầu (value cũ trống), gỡ value `0`, gỡ Text → mỗi lần đúng 1 header + 1 value trong ≤ 10 giây, popup chi tiết hiện đủ; giả lỗi publish → value đổi, log `error` có payload; bulk 1.000 PI → có tracker + message; preview 50.000 PI |
| API nội bộ tạo / xóa field (staging) | Tạo `Pack Size` khi đã có → `409`; tạo `pack size`, `Pack-Size`, `Pack Size` kiểu Text → đều `409`; tên có dấu tiếng Việt → `400`; tạo field mới → hiện ở `GET eca/dynamic-fields` và Column picker ở lần nạp kế tiếp, ghi được value; xóa field còn 1 PI có value → `409` kèm `pi_count`; (khi mở TH) field cùng `code` có ở cả VN và TH, 0 PI VN và 1 PI TH có value → xóa ở VN `200`, xóa ở TH `409`; xóa khi còn job nền `PROCESSING` trên field → `409 DYNAMIC_FIELD_JOB_RUNNING`, trả đúng `tracker_id`; job dùng `field_ids` nhiều field có chứa field cần xóa → cũng `409`; giả lỗi Solr → `503`, field không bị xóa; ghi 1 PI chen giữa bước 3 và 5 → field được hoàn tác, `409`; gỡ hết rồi xóa → `200`, biến khỏi 5 chỗ BR-04; tạo lại tên vừa xóa → `409`; user chỉ có `Can edit product item` gọi → `403`; user được cấp `eca/dynamic-field-definitions` · `create` (gán tạm qua `user_permissions` trên staging) → `POST` được, `DELETE` vẫn `403` tới khi có · `delete-any`. Unit test `build-field-code` dùng chung bộ case với seed |
| NFR | k6 theo FRD S4 — số ở [overview.md §5](#dev-packages-dynamic-field-product-management-overview). Xóa field (staging): đo thời gian `DELETE` khi Solr rảnh và khi đang chạy 1 job nền 50.000 PI; P95 truy vấn danh sách PI trong lúc xóa ≤ 3 giây (overview §5); kiểm `managed-schema.xml` không đổi, không reload collection |

---

## 7. Open questions

| # | Câu hỏi | Owner | Status |
|---|---------|-------|--------|
| 1 | §3.1 — kiểm quyền path mới: seed resource code (A) hay hook kiểm 2 quyền có sẵn (B) | Dev + PO | Đóng — Chốt đề xuất 27/11/2026 (Dev review): B |
| 2 | §4.3 — nhất quán value ↔ lịch sử. Joi/Ajv, all-or-nothing, nơi lưu tập PI đã đóng 26/11/2026 | Dev | Đóng — **Chốt BA 30/11/2026:** audit log Mongo §3.6 (thay thiết kế 2 pha 27/11/2026). Còn: độ trễ lịch sử đường API khi lượt ghi ngay tới 999 PI [TBD - cần Dev xác nhận] |
| 3 | Ghi dynamic field có phát `eca.update_directly_product_item` không? Consumer có cần value dynamic field không? (`ecomheat.audit_log_event`: **có** — đường ghi lịch sử, §3.6) | Dev | Open |
| 4 | Soft commit Solr (15 giây) → value vừa ghi có thể chưa hiện ở lần nạp lại ngay sau | Dev + PM | Đóng — Chốt đề xuất 27/11/2026 (Dev review): `commitWithin=1000` (§3.5). Phương án dự phòng sau benchmark [TBD - cần Dev xác nhận] |
| 5 | Deployment TH trỏ `th_product_items` thế nào; tracker job TH có cùng bảng với VN không | Dev | **Đóng 07/12/2026** (đối chiếu branch TH): config branch TH đã đặt `th_product_items`; tracker TH ở DB riêng `th_monitoring_app_new`. VN / TH độc lập — [architecture.md §2](#dev-architecture) |
| 6 | §4.8 — role nào được gán quyền `eca/dynamic-field-definitions` | PO + Dev | **Chốt 07/12/2026:** đợt này chỉ tạo 2 quyền `create` / `delete-any` trong MySQL bằng migration. Gán vào role có sẵn của team gọi API là việc sau — ngoài phạm vi tech spec này |

---

<a id="dev-packages-dynamic-field-product-management-eca-tool"></a>

# Phần 8 — TDU dynamic-field-product-management — eca-tool

> Nguồn: [packages/dynamic-field-product-management/eca-tool.md](https://git.portal.younetmedia.com/YNM/product-ai-docs/-/blob/feature/dynamic-field-dev/EcomHeat/specs/07-dynamic-field/technical-specs/packages/dynamic-field-product-management/eca-tool.md)

# Tech Spec — FE / UI · eca-tool · TDU dynamic-field-product-management

| Thuộc tính | Giá trị |
|-----------|--------|
| Repo | `eca-tool` |
| Child kind | `fe_ui` |
| Owner team | `application` |
| Initiative | `07-dynamic-field` |
| TDU | `dynamic-field-product-management` |
| Technical spec folder | `packages/dynamic-field-product-management` |
| Feature / FRD cover | 07-F01 Dynamic Field on Product Management & Sync |
| Primary FRD / parent PRD | [07-F01](dynamic-field-ba-docs.md#frd-07-f01) · [PRD-07](dynamic-field-ba-docs.md#prd-07) |
| Parent | [architecture.md](#dev-architecture) |
| Status | Draft |
| Date | 27/11/2026 |

> Stack: React 16 · Redux (reducer chung `YnmCrud`) · react-router v4 · antd v5 · Formik + Yup · react-intl · axios · SCSS (theo [03-F01 eca-tool.md](https://git.portal.younetmedia.com/YNM/product-ai-docs/-/blob/feature/dynamic-field-dev/EcomHeat/specs/03-qc-duplicate-label/technical-specs/03-F01-label-validation/eca-tool.md))
>
> Chi tiết UI architecture sâu (US → flow → component): có thể bổ sung bằng
> skill `yn-dev-ui-architecture` cùng package path.

Khảo sát `eca-tool` branch `development` @ `8411b1a6c` (25/11/2026). Tên component / service mới là **đề xuất**. Prototype: `EcomHeat/prototype/07-dynamic-field/dynamic-field-product-management.html` + 13 ảnh `business-specs/_assets/`.

---

## Core (bắt buộc)

### C1. Scope IN / OUT

- **IN** (FRD BR-01 → BR-20, EC-04 → EC-10, EC-14 → EC-16):
  - Nạp danh sách field **một lần**, dùng chung cho Column picker, nhóm `Segmentation` của `Filter By`, dropdown 2 popup (BR-04).
  - Cột dynamic field + Column picker 2 nhóm (BR-03, BR-05).
  - Panel `Filter By`: chia 6 nhóm, ô tìm nhanh control, 8 cờ gom 1 multi-select `Special product flags` (FRD S8); nhóm `Segmentation` (BR-06 → BR-08).
  - Ô nhập value ở Edit Mode + validate client (BR-09, BR-10, EC-14). FE là nơi **duy nhất** kiểm luật value — chốt BA 30/11/2026: giữ hành vi cũ, xem [_code-vs-business-gaps.md](#dev-code-vs-business-gaps) mục B5.
  - Popup `Set Segmentation` / `Clear Segmentation value`: đếm xem trước, báo trước chạy nền (BR-11 → BR-16, EC-06, EC-15).
  - Ô `Progress` + toast job gắn / gỡ (BR-16, BR-17, EC-09). Không có toast treo (EC-01), không có `Failed` do quá trần một lượt (EC-02) — chốt B2, B3.
  - Menu `⋮` → `View segmentation detail` (BR-20, EC-16).
  - Chế độ chỉ xem, mất quyền giữa phiên (BR-01, BR-02, EC-07).
  - 64 message key S5.2 phần Product Management (EN + VN — FRD S5.1) qua react-intl; 6 key `sync.*` thuộc TDU `dynamic-field-report-sync`. Không dùng 3 key treo `job.pausedTitle` / `job.paused` / `job.statusPaused` — chốt B2.
- **OUT:**
  - REST API, kiểm quyền server (API không kiểm luật value) — [social-listening-api.md](#dev-packages-dynamic-field-product-management-social-listening-api).
  - Job nền — [ynm-ecomheat.md](#dev-packages-dynamic-field-product-management-ynm-ecomheat).
  - UI Report Synchronization (Sync Mode thứ 3) — [`../dynamic-field-report-sync/eca-tool.md`](#dev-packages-dynamic-field-report-sync-eca-tool).

### C2. Inputs / Outputs

| Direction | Contract | Ghi chú |
|-----------|----------|---------|
| API / BFF consume | `GET /eca/dynamic-fields` · `POST /eca/product-item-listing` (+ `dynamic_fields`) · `PATCH /eca/product-item/dynamic-field-values/:id` · `POST …/dynamic-field-preview` · `POST …/dynamic-field-bulk` · `GET …/dynamic-field-detail/:id` · `GET /eca/trackers` | Chi tiết: [social-listening-api.md §4](#dev-packages-dynamic-field-product-management-social-listening-api) |
| User actions → side effect | Lưu ô value → ghi 1 PI. Xác nhận popup → ghi ngay (< 1.000 PI) hoặc tạo job (≥ 1.000 PI). Đổi bộ lọc → xóa lựa chọn PI (BR-08) | Không dùng socket; kết quả job qua poll `/eca/trackers` |

### C3. Flow chính (user)

```mermaid
flowchart LR
  LOAD["Mở Product Management"] --> FIELDS["Nạp danh sách field (1 lần)"]
  FIELDS --> LIST["Bảng + cột dynamic field"]
  LIST --> EDIT["Edit Mode: sửa ô value"] --> PATCH["PATCH 1 PI"] --> TOAST1["toast.updated / updateFailed"]
  LIST --> BULK["Chọn PI → Set / Clear"] --> PREVIEW["Đếm xem trước"] --> CONFIRM["Xác nhận"]
  CONFIRM -->|"< 1.000 PI"| TOAST2["toast bulk.*"]
  CONFIRM -->|"≥ 1.000 PI"| PROGRESS["job.started → ô Progress → toast job.*"]
```

### C4. Data / schema impact

| Store (client) | Object | Change |
|----------------|--------|--------|
| Context ListPage | Danh sách field `{ id, name, type, solrField }` | Mới — nạp 1 lần lúc mount |
| localStorage `productManagement-column-list` | `{ id, name, checked }[]` | Thêm item cho từng field; merge field mới (`checked: false`), gỡ field đã xóa (BR-21) |
| Reducer `YnmCrud` (`reducerCode = 'productManagement'`) | `formData` filter | Thêm key `dynamic_fields` |
| Server (qua API) | xem child API / foundation | |

### C5. NFR + failure / retry

| Hạng mục | Mục tiêu | UI khi lỗi |
|----------|----------|------------|
| Lưu value 1 PI | P95 ≤ 2 giây | `toast.updateFailed`; ô giữ trạng thái sửa với value vừa gõ (EC-14). Value hiện ở lần nạp lại kế tiếp nhờ `commitWithin=1000` phía API ([social-listening-api.md §3.5](#dev-packages-dynamic-field-product-management-social-listening-api)) |
| Danh sách 100 dòng có lọc dynamic field | P95 ≤ 3 giây | Lỗi + `Retry`, không hiện bảng rỗng (EC-08) |
| Đếm xem trước | P95 ≤ 3 giây | Skeleton lúc đếm; lỗi → `preview.countError` + `Retry`, disable nút xác nhận (EC-15) |
| Lượt ghi ngay < 1.000 PI | P95 ≤ 5 giây | `bulk.updateFailed` (EC-03). Không all-or-nothing: lỗi giữa đường có thể còn một phần PI đã đổi — chốt B1 |
| Danh sách field lỗi | — | Chỉ khóa phần dynamic field: nhóm Column picker, nhóm filter, dropdown popup + disable nút xác nhận (`field.loadError`) |
| Chi tiết PI | P95 ≤ 2 giây | Pattern Error `ux-standards.md` — `detail.loadErrorTitle` / `detail.loadErrorDesc` (EC-16) |
| Permission denied | — | Thoát Edit Mode, xóa lựa chọn PI, alert `perm.viewOnly` (BR-02, EC-07) |
| Độ trễ toast job | Poll 30 giây (`PROGRESS_MESSAGE_DELAY`) | FRD không có số — §C7 #2 |

### C6. FRD / BR / US cover

| ID | File tech cover | Ghi chú |
|----|-----------------|--------|
| BR-01, BR-02, EC-07 | this file §E5 | |
| BR-03 → BR-05 | §E2, §E3 | |
| BR-06 → BR-08 | §E2 (filter) | Bảng bộ lọc Number: nhận số thập phân theo FRD (chốt BA 30/11/2026, mục A3 + B4). Còn lệch nhỏ — BA đã chấp nhận theo luật bộ lọc hiện có: ô text như `Sell Price` thay cho number input (FRD: bước `any`); hiển thị dấu phẩy ngăn hàng nghìn |
| BR-09, BR-10, EC-14 | §E2 (ô nhập) | |
| BR-11 → BR-16, EC-06, EC-15 | §E2 (popup) | EC-03: **lệch FRD — BA đã chấp nhận** B1 |
| BR-16, BR-17, EC-09 | §E2 (ô `Progress`) | Công thức `[OK]` / `[FAIL]` / `[SKIP]` / `[TOTAL]`; poll `PROCESSING` như cũ, thêm 2 `tracker_type` (07/12/2026 — theo mẫu mapping field) |
| EC-10 | §E2 (ô `Progress`) | Job `FAILED`: PI chưa ghi rơi vào `[FAIL]` theo công thức |
| EC-01, EC-02 | — | **Lệch FRD — BA đã chấp nhận** B2, B3: không `job.paused` / `job.statusPaused`, không `Failed` do trần một lượt |
| US-07-AC-03 | §E2 | **Lệch FRD — BA đã chấp nhận** B2: job có thể `DONE` sớm khi chunk giao lại bị đếm 2 lần → toast `job.done*` hiện trước khi chunk còn lại ghi xong. FE không xử lý thêm; nạp lại sau đó thấy value đúng |
| BR-20, EC-16 | §E2 (popup chi tiết) | |
| US-01 → US-05, US-07 (phần UI) | §E1 | |

### C7. Open questions

| # | Câu hỏi | Owner | Status |
|---|---------|-------|--------|
| 1 | Chia lại `Filter By` (nhóm thu gọn, tìm control) sửa ở `YnmCrudSearch` dùng chung hay chỉ ListPage? Bảng phương án ở §E2 | Dev FE | Open |
| 2 | Toast kết quả job phụ thuộc poll 30 giây → trễ tối đa 30 giây (1 chu kỳ poll). Giữ 30 giây hay giảm khi có job dynamic field đang chạy? | Dev + PM | Open |
| 3 | Chuẩn đọc `error.data.appCode` (FE chưa có xử lý `appCode`) — làm chung hay riêng cho dynamic field | Dev FE + BE | Open |
| 4 | Đặt validator ở `app/validators/` (cạnh `PasswordValidator.js`) hay `app/utils/` | Dev FE | Open — khuyến nghị `app/validators/dynamicFieldValue.js` |
| 5 | Bộ lọc Number chỉ nhận số nguyên (`rangeNumber`): gõ `1.5` thành `15`, không báo lỗi. Có thêm tooltip / hint "chỉ số nguyên" không? | Dev FE + BA | Closed 30/11/2026 — BA chốt bộ lọc nhận số thập phân (§E2 `allowDecimal`); không cần hint |

---

## Extension — FE / UI

### E1. Screens / surfaces

| Screen / block | Route / entry | US liên quan |
|----------------|---------------|--------------|
| Bảng Product Management + cột dynamic field | `app/modules/product/containers/ListPage/index.js` | US-01 |
| Column picker | `app/modules/product/components/MultipleSelectionMenu/index.js` | US-01 |
| Panel `Filter By` + chip + `Remove All` | `app/components/core/YnmCrud/YnmCrudSearch/` · `YnmCrudFilterLabel/` | US-02 |
| Ô value ở Edit Mode | cột dynamic field trong `crudOptions.schema` | US-03 |
| Popup `Set Segmentation` / `Clear Segmentation value` | `BulkUpdateDropdown` → component mới | US-04, US-05 |
| Ô `Progress` + toast | `app/modules/product/components/ProgressMessageDropdown/` | US-07 |
| Popup `View segmentation detail` | menu `⋮` cột `title` (ListPage ~dòng 2896–2942) | US-01 |

### E2. Components — reuse vs new

| Type | Reuse | Create new | Why |
|------|-------|------------|-----|
| Layout / nav | `YnmCrud` (bảng, Edit Mode, chọn hàng loạt), `FilterButton` (chấm cam) | — | Giữ như màn đang chạy (FRD S8) |
| Form / filter | `YnmCrudSearch` (`rangeNumber` cho khoảng số), `YnmCrudFilterLabel`, `MultipleSelectionMenu` | `DynamicFieldFilterGroup` · `DynamicFieldValueCell` · `DynamicFieldBulkModal` (Set / Clear) | `rangeNumber` thêm tùy chọn `allowDecimal` (mặc định tắt) — chốt BA 30/11/2026, xem [_code-vs-business-gaps.md](#dev-code-vs-business-gaps) mục A3 + B4 |
| Display | `ProgressMessageDropdown`, `YnmToast` | `DynamicFieldDetailModal` | |
| Validator | — | `app/validators/dynamicFieldValue.js` | Nơi duy nhất kiểm luật value (chốt B5); bộ test case ở foundation §6.4 |

Chi tiết từng phần:

- **Cột + Column picker (BR-03, BR-05):**
  - Sinh 1 item `crudOptions.schema` / field, chèn **sau** cột `labels` (~dòng 2969), **trước** `ai_standard_category` (~dòng 2989), theo thứ tự tạo field. Không hardcode 4 field go-live.
  - `MultipleSelectionMenu` tách 2 nhóm thu gọn `System columns` / `Segmentation`; checkbox tiêu đề nhóm + `Select All`; `Apply` / `Cancel` như hiện tại.
  - Lưu cột theo cơ chế có sẵn, merge theo mẫu `appendLastTitleChangeColumn` (ListPage ~dòng 135).
  - Hiển thị: chưa gắn → `field.notSet`; Number dạng tối giản, không dấu phân cách hàng nghìn; Text đúng như lưu.
- **Filter (BR-06 → BR-08):**
  - Number: 2 ô `min` / `max` dùng `rangeNumber` như `Sell Price` / `Total Sold`, bật tùy chọn mới `allowDecimal: true`. Chốt BA 30/11/2026 — xem [_code-vs-business-gaps.md](#dev-code-vs-business-gaps) mục A3 + B4: nhận số thập phân.
    - Sửa `YnmCrudSearch.onRangeNumberChangeValue`: khi `allowDecimal`, bỏ ký tự ngoài chữ số và dấu chấm, **giữ dấu chấm đầu tiên**, bỏ các dấu chấm sau. `1.5` giữ `1.5` — không làm tròn, không giới hạn số chữ số thập phân.
    - Làm sạch ở **cả 2 nhánh** của hàm — nhánh đầu (lần gõ đầu khi `formData[name]` chưa có) hiện chỉ bỏ dấu phẩy.
    - Không bật `allowDecimal` (mặc định) → hành vi cũ: bỏ mọi dấu chấm. `Sell Price`, `Total Sold` không đổi.
    - Formatter riêng cho dynamic field: dấu phẩy ngăn hàng nghìn ở phần nguyên, giữ phần thập phân như gõ (kể cả dấu chấm cuối khi đang gõ `1.`).
    - Kẹp 2 biên theo FRD (S2 Nhóm 3, bảng bộ lọc dòng #1), không báo lỗi:
      - Vượt 1.000.000 → kẹp về 1.000.000 (như trần `rangeNumber` hiện có).
      - Số âm → kẹp về `0`: khi `allowDecimal`, **giữ** dấu `-` ở đầu lúc làm sạch, rồi value < 0 thì thay bằng `0` (`-5` → `0`, không thành `5`). Dấu `-` ở giữa chuỗi bị bỏ.
    - Ô chưa có chữ số nào sau khi làm sạch (`-`, `.`, `-.`) → coi là **rỗng**: không gửi `min` / `max` đó, không thu hẹp theo biên này. Tránh gửi `min = "-"` làm `Joi.number()` của SL-API trả `400`. Đang gõ thì ô vẫn hiện ký tự đã gõ.
    - Ô text như `Sell Price`, không phải number input bước `any` như FRD ghi (S2 Nhóm 3, bảng bộ lọc dòng #1) — theo luật bộ lọc hiện có, BA đã chấp nhận.
    - Gửi `min` / `max` đã bỏ dấu phẩy (vd `1.5`) — SL-API so theo giá trị số ([social-listening-api.md](#dev-packages-dynamic-field-product-management-social-listening-api) bộ lọc).
  - Text: ô text có nút xóa; trim trước khi gửi.
  - `Only items without a value`: xóa rỗng + disable ô `min` / `max` (Number) hoặc `Contains ...` (Text) của chính field đó; bỏ tick thì mở lại, không khôi phục giá trị cũ (BR-06).
  - Mỗi điều kiện 1 chip; `Remove All` + chấm cam giữ nguyên.
  - BR-08: mọi lần đổi bộ lọc / `Search` → hủy lựa chọn PI (kể cả `isUpdateByQuery`). Kiểm đủ đường: áp mới, gỡ chip, `Remove All`, `Reset`, đổi `Search` (cờ `isClearSelectedItems`, YnmCrud ~dòng 1068).
  - Chia lại panel 6 nhóm: `groupId` hiện dùng cho `FILTER_OPTION_GROUP = {PIR, PI, ALL}` (disable chéo nhóm) → nhóm hiển thị mới phải là thuộc tính **khác**.

| Phương án chia panel | Cách làm | Ưu / nhược |
|---|---|---|
| A | Thêm nhóm thu gọn + ô tìm vào `YnmCrudSearch` dùng chung | Tái dùng cho module khác. Nhược: regression mọi module dùng `YnmCrud` |
| B | Prop opt-in `displayGroups` trên `YnmCrudSearch`, chỉ ListPage bật | Regression khoanh trong Product Management |

**Khuyến nghị:** B. [TBD - cần Dev xác nhận]

- **Ô value (BR-09, BR-10, EC-14):**
  - Render input khi `showEditMode && canEditProductItem()`; `Enter` / blur = lưu, `Esc` = hủy.
  - Báo lỗi lần đầu lúc lưu; ô đang lỗi thì kiểm lại sau mỗi lần sửa; chỉ hiện lỗi của luật đầu tiên.
  - Value không đổi → không gọi API, không toast.
- **Popup hàng loạt (BR-11 → BR-16):**
  - 2 mục mới trong `BulkUpdateDropdown`; disable khi chưa chọn PI.
  - Trần 50.000: dùng lại `MASSIVE_UPDATE_LIMIT` + `checkForceDisabledBulkActions` (ListPage ~dòng 1525).
  - Phạm vi: tick PI → `product_item_ids`; chọn toàn bộ (`isUpdateByQuery`) → `filters` từ `parseFilterToQuery`.
  - Popup Set validate **khi gõ** — API không kiểm lại (chốt B5).
  - Xác nhận gửi **một** request — không chia chunk 1.000 như `Set Label` (`MAX_REQUEST_ITEMS`); server quyết định ghi ngay hay tạo job (BR-16). Sau khi gửi: xóa lựa chọn PI (BR-12).
  - Kết quả `mode: 'sync'` → toast `bulk.updated` / `bulk.updatedSkipped` / `bulk.updateFailed`; `mode: 'async'` → `job.started` + `fetchProgressMessageData()` (mẫu ListPage ~dòng 1310).
- **Ô `Progress` (BR-16, BR-17, EC-09):**
  - Thêm 2 `tracker_type` mới vào `TRACKER_TYPE` / `LIST_TRACKERS_TYPE` (`ProgressMessageDropdown/constant.js`).
  - Giữ poll `status = PROCESSING` như cũ, chỉ thêm 2 `tracker_type` (`dynamic_field_set`, `dynamic_field_clear`). Cập nhật 07/12/2026 — thay chốt 27/11/2026 (poll thêm `QUEUED`): job dynamic field tạo tracker `PROCESSING` ngay như mapping field ([social-listening-api.md §4.7](#dev-packages-dynamic-field-product-management-social-listening-api)), nên job đang chờ trong queue vẫn hiện như đang chạy, 0 % (EC-09). Không đổi điều kiện poll. Không có trạng thái treo — chốt B2.
  - Hiện toast thành công bằng diff danh sách, **chưa có** toast lỗi → job biến mất khỏi danh sách thì `GET /eca/trackers/:id` đọc trạng thái + đếm cuối → `job.doneSet` / `job.doneClear` / `job.doneSkipped*` / `job.failed` / `job.failedSkipped`.
  - **Đếm placeholder toast** — Chốt đề xuất 27/11/2026 (Dev review) (BR-16, EC-10), áp cho mọi toast `job.*`:
    - `[TOTAL]` = `loaded_count`.
    - `[OK]` = `processed_count`.
    - `[SKIP]` = `metadata.skipped_count`.
    - `[FAIL]` = `[TOTAL]` − `[OK]` − `[SKIP]`, kẹp về 0 nếu âm (chunk giao lại có thể cộng `[OK]` 2 lần — chốt B2).
    - Chọn key: `DONE` + `[SKIP]` = 0 → `job.doneSet` / `job.doneClear`; `DONE` + `[SKIP]` > 0 → `job.doneSkipped*`; `FAILED` + `[SKIP]` = 0 → `job.failed`; `FAILED` + `[SKIP]` > 0 → `job.failedSkipped`.
    - Không dùng `failed_count`. Nguồn: [ynm-ecomheat.md §4.1](#dev-packages-dynamic-field-product-management-ynm-ecomheat). **Không** dùng `job.paused` / `job.statusPaused` — chốt BA 30/11/2026: giữ hành vi cũ, xem [_code-vs-business-gaps.md](#dev-code-vs-business-gaps) mục B2. Lỗi hạ tầng thì job vẫn hiện như đang chạy tới khi service sống lại.
  - Text mới dùng react-intl (text hiện tại hardcode trong `functions.js`).
  - **Chuỗi khi không có job (`job.empty`, FRD 1.6 / S8):** đổi `messages.notFoundProgressMessage` (`ProgressMessageDropdown/messages.js` dòng 15–18) từ `Not found item!` sang `No running jobs` / `Không có tiến trình nào đang chạy`. Một chuỗi dùng chung cho **mọi** loại job của ô `Progress` (gồm `Set Label` / `Clear Label` đang chạy) — không tách chuỗi riêng cho job dynamic field.
- **Popup chi tiết (BR-20, EC-16):** mở được ngoài Edit Mode và khi chỉ có quyền xem; 2 khối `Current values` · `Action history` (mới nhất trên cùng). Lịch sử của lượt ghi ngay qua API có thể hiện trễ sau khi lưu — độ trễ [TBD - cần Dev xác nhận] qua benchmark (audit log ghi bất đồng bộ — [social-listening-api.md §3.6](#dev-packages-dynamic-field-product-management-social-listening-api)); FE không chờ, không báo.
  - **Nhãn loại thao tác (BR-19, FRD 1.6):** API trả mã lưu `action` = `set_field` / `clear_field` (không đổi — [social-listening-api.md §3.6](#dev-packages-dynamic-field-product-management-social-listening-api)). FE map sang nhãn hiển thị: `set_field` → `history.set` (`Set` / `Gắn`, tag xanh dương) · `clear_field` → `history.cleared` (`Cleared` / `Gỡ`, tag đỏ). **Không** hiện mã thô.
  - **Value đã gỡ:** `value = null` → hiện `—` màu nhạt (FRD S5.1). Không hiện chữ `null`. Value Number khác `null` hiện theo [foundation overview §6.5](#dev-packages-dynamic-field-foundation-overview).

### E3. State & data fetching

| State | Where | Fetch / mutate when |
|-------|-------|---------------------|
| Danh sách field | Context ListPage | Mount ListPage, 1 lần |
| Danh sách PI | Reducer `YnmCrud` | `fetchItems` → `POST /eca/product-item-listing`, 100 dòng / trang, `$select` thêm Solr field của dynamic field |
| Bộ lọc | Reducer `YnmCrud.formData` | Áp / gỡ filter; `searchCallback` (~dòng 2740) dựng `dynamic_fields` |
| Lựa chọn PI | Reducer `YnmCrud` | Xóa khi đổi bộ lọc (BR-08), sau khi gửi lượt (BR-12), khi mất quyền |
| Số đếm xem trước | State popup | Chọn field trong popup |
| Job nền | `ProgressMessageDropdown` | Poll 30 giây |
| Cột đã chọn | localStorage | `Apply` Column picker |

### E4. API client binding

| UI action | API (method path) | Child API spec |
|-----------|-------------------|----------------|
| Nạp field | `GET /eca/dynamic-fields` | [social-listening-api.md §4.1](#dev-packages-dynamic-field-product-management-social-listening-api) |
| Lọc danh sách | `POST /eca/product-item-listing` | §4.2 |
| Lưu ô value | `PATCH /eca/product-item/dynamic-field-values/:id` | §4.3 |
| Đếm xem trước | `POST /eca/product-item/dynamic-field-preview` | §4.4 |
| Xác nhận Set / Clear | `POST /eca/product-item/dynamic-field-bulk` | §4.5 |
| Mở chi tiết | `GET /eca/product-item/dynamic-field-detail/:id` | §4.6 |
| Ô `Progress` | `GET /eca/trackers`, `GET /eca/trackers/:id` | §4.7 |

Service mới đề xuất: `DynamicFieldService` trong `app/services/`, theo mẫu `ProductItemService` / `TrackerService`.

### E5. Permission / role

| Action | Role / permission | Ghi chú |
|--------|-------------------|---------|
| Xem màn, cột, filter, chi tiết PI | `Can view product item management` = `eca/product-item` · `read-any` (`app/modules/navigation.js` ~dòng 119) | |
| Edit Mode, ô value, Set / Clear | `Can edit product item` = `canEditProductItem()` → `eca/product-item` · `update-any` | Đọc `localStorage.permissions` |

- Thiếu quyền sửa — code hiện tại **ẩn** cả control `Edit Mode` và ô `Progress`:
  - `Edit Mode`: **sửa** theo BR-02 — hiện nhưng disable + alert `perm.viewOnly`.
  - Ô `Progress`: **giữ ẩn** (chốt 07/12/2026).
- Request ghi bị từ chối do quyền → `setEditing(false)` + `removeSelectedItems({isRemoveAll: true})` + `setUpdateByQuery(false)` + alert. Không push quyền.
- ListPage ~dòng 1413 truyền `isEditting` (sai chính tả) vào `isEditModeEnabled` — prop luôn `undefined`; kiểm lại khi sửa Edit Mode.

### E6. Verification

| Việc | Cách |
|------|------|
| Smoke màn chính | So prototype + 13 ảnh `_assets/`: cột, picker, filter, ô value, popup, ô `Progress`, chi tiết |
| Unit validator | Jest (`npm test`) — bộ test case luật value (foundation §6.4); API không chạy bộ này (chốt B5) |
| Error / empty state | Giả lỗi API: danh sách field (EC-08), đếm xem trước (EC-15), lưu 1 PI (EC-14), chi tiết (EC-16) |
| Regression | FRD S8: Column picker, từng control `Filter By` sau khi chia nhóm, 8 cờ → multi-select, `Set Label` / `Clear Label`, chọn toàn bộ PI khớp bộ lọc |
| User chỉ xem | Không có `Can edit product item`: `Edit Mode` hiện, disable, kèm alert `perm.viewOnly`; ô `Progress` không hiện |
| Ô `Progress` | Staging: job chạy / chờ / lỗi hạ tầng (job vẫn hiện đang chạy) / `Failed` (field bị xóa) / có PI bị bỏ qua — kiểm toast từng ca; `[OK]` + `[FAIL]` + `[SKIP]` = `[TOTAL]` |
| Regression ô `Progress` hiện có | Job `Set Label` / `Clear Label` và tracker type khác: vẫn chỉ hiện khi `PROCESSING`, toast thành công như cũ; điều kiện poll không đổi. Không có job nào → hiện `No running jobs` (`job.empty`), không còn `Not found item!` — kiểm cả khi chỉ từng chạy job `Set Label` |
| Nhãn `Action history` | PI có 1 lượt gắn và 1 lượt gỡ: dòng gắn hiện tag `Set` xanh dương kèm value; dòng gỡ hiện tag `Cleared` đỏ, value `—`. Không thấy `set_field`, `clear_field`, `null` trên UI; đổi ngôn ngữ VN → `Gắn` / `Gỡ` (US-01-AC-05, US-03-AC-03, US-03-AC-06, US-05-AC-04) |
| Filter Number (dynamic field) | Theo bảng US-02-AC-01: `max` = `1.555` giữ nguyên, PI value `1.55` có / `1.56` không; `min` = `-5` → `0`, PI value `0` có; `max` = `2000000` → `1000000`; gõ `1.2.3` → `1.23`; lần gõ đầu tiên cũng được làm sạch |
| Filter Number — ô chưa có chữ số | Gõ `-`, `.`, `-.` vào `min` rồi áp dụng → không gửi `min`, danh sách không lỗi, không có chip cho biên đó |
| Regression `Sell Price` / `Total Sold` | Không bật `allowDecimal` → hành vi cũ giữ nguyên: gõ `1.5` → `15`, vượt trần kẹp về trần, dấu phẩy ngăn hàng nghìn |

---

<a id="dev-packages-dynamic-field-product-management-ynm-ecomheat"></a>

# Phần 9 — TDU dynamic-field-product-management — ynm-ecomheat

> Nguồn: [packages/dynamic-field-product-management/ynm-ecomheat.md](https://git.portal.younetmedia.com/YNM/product-ai-docs/-/blob/feature/dynamic-field-dev/EcomHeat/specs/07-dynamic-field/technical-specs/packages/dynamic-field-product-management/ynm-ecomheat.md)

# Technical Spec — ynm-ecomheat · 07-F01 Dynamic Field on Product Management & Sync

| Thuộc tính | Giá trị |
|-----------|--------|
| Repo | `ynm-ecomheat` |
| Initiative | `07-dynamic-field` |
| Feature ID | 07-F01 |
| FRD | Dynamic Field on Product Management & Sync |
| Technical spec folder | `packages/dynamic-field-product-management` |
| Primary FRD / parent PRD | [07-F01](dynamic-field-ba-docs.md#frd-07-f01) · [PRD-07](dynamic-field-ba-docs.md#prd-07) |
| TDU | `dynamic-field-product-management` · [overview.md](#dev-packages-dynamic-field-product-management-overview) |
| Owner team | `application` |
| Child kind | `general` |
| Parent | [architecture.md](#dev-architecture) |
| Status | Draft |
| Date | 27/11/2026 |

> Stack: NestJS (`@ynm/nestjs-core`) · RabbitMQ (`@ynm/nestjs-rabbitmq`) · Solr (`@ynm/nestjs-solr`) · MySQL (`@ynm/nestjs-database`, sequelize-typescript) · Mongo (`MongoService`, connection `ecomheat_mongo`) · Lerna / Nx monorepo — package `workers/src` (`@ynm/ecomheat-worker`)
>
> Conventions: `CLAUDE.md` ở repo root. Repo **không có test suite** — verify thủ công (§6). Tiền lệ worker: 03-F01 `LabelValidationWorker` (`services/export/src/processors/label-validation.worker.ts`, spec `specs/001-label-validation-worker/`).

Khảo sát `ynm-ecomheat` branch `development` @ `ad3e789c` (20/10/2026). Tên processor, queue, `tracker_type` là **đề xuất**.

**Phân ranh giới:**

| Own trong repo này | Nằm repo khác |
|---------------------------|----------------------|
| Worker job nền gắn / gỡ value ≥ 1.000 PI: xử lý từng chunk PI trong message, ghi audit log, retry như consumer Report Sync, cập nhật `trackers` · Sửa `AuditLogEventWorker` + entity audit log cho lịch sử dynamic field (§4.4) | Chốt tập PI, tạo tracker, chia chunk và publish toàn bộ message, lượt < 1.000 PI — [social-listening-api.md](#dev-packages-dynamic-field-product-management-social-listening-api) §4.5 |
| Bổ sung hằng số / enum trong `libs/core` | Ô `Progress` + toast — [eca-tool.md](#dev-packages-dynamic-field-product-management-eca-tool) |
| | Bảng định nghĩa field, Solr field — TDU `dynamic-field-foundation` |

---

## Table of contents

- [1. Scope](#1-scope)
- [2. Component map](#2-component-map)
- [3. Cross-cutting concerns](#3-cross-cutting-concerns)
- [4. Work items](#4-work-items)
- [5. Deployment & config](#5-deployment--config)
- [6. Verification & ops](#6-verification--ops)
- [7. Open questions](#7-open-questions)

---

## 1. Scope

### 1.1 IN

- Tiêu thụ message chunk `{ tracker_id, chunk_no, product_item_ids }` của job gắn (`set`) / gỡ (`clear`) value dynamic field (BR-16). **Theo mẫu Sync Request** (chốt 26/11/2026): API publish sẵn toàn bộ chunk, tập PI đã chốt nằm trong queue.
- Ghi value theo **chunk**, commit từng chunk; bỏ qua PI bị xóa / archive (EC-05); bỏ qua PI value không đổi (BR-10).
- Ghi 1 dòng lịch sử cho mỗi PI đổi value (BR-19) vào **audit log Mongo** `audit_log_headers` + `audit_log_values` (Chốt BA 30/11/2026, [social-listening-api.md §3.6](#dev-packages-dynamic-field-product-management-social-listening-api)). Worker job nền ghi thẳng, không qua queue (§4.1 bước 6).
- Sửa `AuditLogEventWorker` + entity audit log để nhận event dynamic field của API: value `null`, value `0` (§4.4). Không thêm chống trùng — giữ hành vi audit log hiện có.
- Đếm `[OK]` / `[FAIL]` / `[SKIP]` vào `trackers` (BR-16).
- Lỗi hạ tầng: thử lại như consumer Report Sync — chờ `failedIdleTimeout`, chạy lại, không giới hạn. Không treo (EC-01), không trần một lượt (EC-02). Chốt BA 30/11/2026: giữ hành vi cũ — xem [_code-vs-business-gaps.md](#dev-code-vs-business-gaps) mục B2, B3.
- Field bị xóa → `Failed` (EC-10).
- Giới hạn chunk xử lý song song; job mới nằm chờ trong queue FIFO (EC-09, §4.3).
- Component chạm tới: §2.

### 1.2 OUT

- Lượt < 1.000 PI (ghi ngay ở API).
- Hủy job — FRD không có `Cancel` (BR-17).
- Push kết quả xuống trình duyệt — FE poll `/eca/trackers`.

---

## 2. Component map

| Component | Path | Vai trò trong FRD | Runtime |
|-----------|------|---------------------------|---------|
| `DynamicFieldBulkWorker` (mới) | `workers/src/src/processors/dynamic-field-bulk.worker.ts` | `@Consume('dynamicFieldBulk')` — điều phối §4 | Deployment `@ynm/ecomheat-worker` |
| `ProductItemSolrRepository` | `libs/core` — đã đăng ký trong `workers/src` (`SolrModule` name `ecomheat`) | Đọc value hiện tại, `is_archive`; atomic update | library |
| `Tracker` entity | `libs/core/src/entities/mysql/tracker.ts` | Trạng thái, đếm; cột `metadata` (JSON), `failed_count` đã có | library |
| `AuditLogHeader`, `AuditLogValue` (sửa) | `libs/core/src/entities/mongo/audit-log-header.ts`, `audit-log-value.ts` | Bỏ `required` ở `previous_value`, `new_value` (§4.4) | library |
| `AuditLogEventWorker` (sửa) | `workers/src/src/processors/audit-log-event.worker.ts` | `@Consume('auditLogEvent')` — ghi lịch sử từ event của API (§4.4) | Deployment `@ynm/ecomheat-worker` |
| `AuditLogWriter` (mới, tách từ `AuditLogEventWorker`) | `workers/src/src/services/mongo/audit-log-writer.service.ts` | Ghi header + value (logic hiện có của `AuditLogEventWorker`) — dùng chung cho `AuditLogEventWorker` và `DynamicFieldBulkWorker` | library trong worker |

Chọn package đặt worker:

| Phương án | Cách làm | Ưu / nhược |
|---|---|---|
| A | Processor mới trong `workers/src` | Đã có Solr `product_items` + MySQL `eca_report`, `monitoring_app_new` + Redis + `channels.<X>.prefetchCount`. Nhược: chung pod với 10 processor khác |
| B | Processor trong `services/export` (như 03-F01) | Tiền lệ gần nhất. Nhược: package export, sai vai trò (ghi PI) |
| C | Package mới `services/dynamic-field` | Scale độc lập. Nhược: thêm chart, env, pipeline |

**Khuyến nghị:** A — đã có sẵn connection Solr, MySQL, Redis cần dùng (cột *Ưu / nhược*), `prefetchCount` theo channel để chặn job song song. [TBD - cần Dev xác nhận]

### 2.1 Cấu trúc thư mục (phần chạm FRD)

```text
ynm-ecomheat/
├── libs/core/src/
│   ├── enum/index.ts             # TRACKER_TYPE: DYNAMIC_FIELD_SET, DYNAMIC_FIELD_CLEAR; TRACKER_STATUS: giữ nguyên (PROCESSING / DONE / FAILED) — không thêm QUEUED, PAUSED
│   ├── constant/index.ts         # QUEUE_INGESTOR.DYNAMIC_FIELD_BULK = 'ecomheat.dynamic_field_bulk'
│   └── entities/mongo/           # audit-log-header.ts, audit-log-value.ts (sửa — §4.4)
└── workers/src/
    ├── env.yaml                  # consumer dynamicFieldBulk + channels.DynamicFieldBulk.prefetchCount
    └── src/
        ├── processors/dynamic-field-bulk.worker.ts       # mới
        ├── processors/audit-log-event.worker.ts          # sửa — §4.4
        └── services/mongo/audit-log-writer.service.ts    # mới — §4.4
```

### 2.2 Entry & chạy local

| Component | Lệnh dev | Entry / env |
|-----------|----------|-------------|
| `@ynm/ecomheat-worker` | `yarn worker:dev` (root) | `workers/src/env.yaml` |
| Build / lint | `yarn build` · `yarn lint` (root) | — |

---

## 3. Cross-cutting concerns

### 3.1 Data access

| Component | Module / accessor | Store | Mục đích |
|-----------|-------------------|-------|----------|
| Worker | `ProductItemSolrRepository` | Solr `product_items` (TH: `th_product_items`) | Đọc value + `is_archive` theo lô; atomic update `{<f>: {set: v}}` (mẫu `product-item-ranking.service.ts` `atomicUpdate`), `commitWithin=1000` ([social-listening-api.md §3.5](#dev-packages-dynamic-field-product-management-social-listening-api)) |
| Worker | `Tracker` | MySQL `monitoring_app_new.trackers` | Trạng thái, `processed_count`, `failed_count`, `metadata` (đếm SKIP, số chunk xong). Nhiều chunk của cùng job chạy song song → cộng đếm bằng câu `UPDATE … SET processed_count = processed_count + n` / khóa dòng, không đọc-rồi-ghi |
| Worker | `AuditLogWriter` (`AuditLogHeaderService`, `AuditLogValueService`) | Mongo `audit_log_headers`, `audit_log_values` (connection `ecomheat_mongo`) | Ghi lịch sử sau khi ghi Solr (bước 6), **trước** khi cộng đếm tracker (bước 7) — 2 store khác nhau, không chung transaction (§4.1) |

**VN / TH (chốt 07/12/2026):** đợt 1 chỉ deploy worker VN; phần dưới dùng khi mở TH. Worker TH là deployment riêng, code không rẽ nhánh theo thị trường ([architecture.md §2](#dev-architecture)). Branch TH đã có env trỏ sang dữ liệu TH, không cần repository mới:

| Env có sẵn trên branch TH | Giá trị |
|---|---|
| `SOLR_ECOMHEAT_COLLECTION_NAMES_PRODUCT_ITEMS` | `th_product_items` — thay tên ở `@EntitySolr('product_items')` |
| `DATABASE_ECA_REPORT_DATABASE` | `th_eca_reports` |
| `DATABASE_MONITORING_APP_NEW_DATABASE` | `th_monitoring_app_new` |
| `DATABASE_ECOMHEAT_MONGO_DATABASE` (production) | `th_ecomheat_production` |

### 3.2 Messaging

| Field | Giá trị |
|-------|---------|
| Producer | `social-listening-api` `dynamic-field-bulk` — publish **toàn bộ** chunk lúc tạo job (mẫu `send-synchronization.js` của Report Synchronization) |
| Consumer | `DynamicFieldBulkWorker` — `@Consume('dynamicFieldBulk')` |
| Exchange / queue / topic | Exchange `ynm-eca` · queue + routing key `ecomheat.dynamic_field_bulk` (đề xuất; TH: `th.ecomheat.dynamic_field_bulk`) — queue durable (quorum) |
| Payload | `{ tracker_id, chunk_no, product_item_ids }` — chunk 200 ID (như `CHUNK_SIZE` của Sync Request). Action, field, value đọc từ `trackers.metadata` |
| On failure | Lỗi hạ tầng → thử lại không giới hạn (§4.2); exception khác → reject + requeue; lỗi nghiệp vụ (field đã xóa) → `Failed` |

- Một message = một chunk. Worker **không** tự publish chunk kế tiếp — khác mẫu self-chaining của 03-F01 / `ReportBuilderWorker`.
- Pod chết giữa chunk → message chưa ack được RabbitMQ giao lại → chunk chạy lại. Ghi value idempotent; lịch sử không ghi lại (PI đã đúng value) nên có thể thiếu (§4.1); đếm thì không idempotent. Không cần scheduler nhặt job đứng yên.
- Chunk của một job publish liền nhau → queue FIFO → job sau nằm chờ sau job trước (EC-09, §4.3).

### 3.3 External side effects

| Loại | Component gọi | Ghi chú |
|------|---------------|---------|
| Event `eca.update_directly_product_item` | Worker | Có phát không — cùng câu hỏi với API ([social-listening-api.md §7](#dev-packages-dynamic-field-product-management-social-listening-api) #3) |
| Ghi audit log Mongo | Worker | Ghi thẳng qua `AuditLogWriter`, **không** publish `ecomheat.audit_log_event` — cùng pod, tránh trễ và mất message (§4.1 bước 6) |

### 3.4 Shared library

- `libs/core`: thêm hằng số / enum; sửa entity audit log (§2.1, §4.4). `TRACKER_TYPE` phải **trùng chuỗi** với SL-API và `eca-tool`.

---

## 4. Work items

### 4.1 Ghi theo lô — BR-12, BR-16, BR-18, BR-19, EC-05

| Thuộc tính | Giá trị |
|------------|---------|
| Component | `DynamicFieldBulkWorker` · `workers/src/src/processors/` |
| Runtime | Deployment |
| Trigger | Queue `ecomheat.dynamic_field_bulk` |

#### Mục tiêu

Ghi value cho tập PI đã chốt, 50.000 PI (250 chunk) trong P50 ≤ 5 phút / P95 ≤ 15 phút.

#### Flow

```text
@Consume ← { tracker_id, chunk_no, product_item_ids }
1. Đọc trackers theo tracker_id (đọc primary, không đọc replica).
   Không có dòng (chunk mồ côi) → log warn, ack, return. Không ghi, không requeue.
   Lỗi kết nối MySQL không tính là "không có dòng" → thử lại theo §4.2.
   status = FAILED → ack, return. Không ghi, không cộng đếm:
   PI của chunk này rơi vào [FAIL] theo công thức đếm bên dưới.
   status = DONE → vẫn chạy bước 2 – 7 (ghi value + lịch sử), không đổi status.
   Ngoại lệ: field đã bị xóa → bước 2 ack, không ghi, giữ DONE.
   Lý do: chunk giao lại bị đếm 2 lần (B2) có thể làm job DONE sớm; bỏ qua chunk tới
   sau DONE sẽ làm mất ghi thật (vi phạm BR-12, BR-13).
   status = PROCESSING (API tạo sẵn, như mapping field) → giữ nguyên, chạy tiếp.
2. Field còn tồn tại? Không:
   - status ≠ DONE → FAILED (EC-10), ack.
   - status = DONE (DONE sớm — B2) → ack, không ghi, **không** đổi sang FAILED: toast đã báo kết quả, không lật trạng thái.
3. Đọc Solr các PI trong chunk: value hiện tại + is_archive. PI không còn / archive → SKIP.
4. Diff với value đích (So value — social-listening-api §3.6) → tập PI đổi value.
   PI value không đổi → tính OK, không sinh lịch sử (BR-10). Giữ value cũ trong bộ nhớ cho bước 6.
5. Atomic update Solr (set v | set null) **chỉ cho PI đổi value** ở bước 4 (như đường API), commitWithin=1000,
   mỗi doc kèm _version_: 1 → Solr chỉ cập nhật doc đang tồn tại (EC-05).
   Set idempotent → chạy lại cho cùng kết quả.
   Không ghi PI value không đổi: tránh đè value user vừa sửa giữa bước 3 và 5 mà không có dòng lịch sử (BR-19).
   409 (PI bị xóa sau bước 3) → đọc lại id các PI của chunk bằng realtime get
   (/get?ids=…, thấy cả thay đổi chưa soft commit — autoSoftCommit 15 s):
   - PI không còn → SKIP, không ghi lịch sử;
   - gửi lại update cho PI còn lại. Tối đa 3 vòng; vẫn 409 → lỗi §4.2.
6. Ghi audit log Mongo cho PI đổi value đã ghi Solr — AuditLogWriter (§4.4), không qua queue:
   1 header (record_pk = PI, table = product_item, user = trackers.created_by (người chốt job),
   action = set_field | clear_field) + 1 value (field_name, previous_value, new_value).
   Không chống trùng — giữ hành vi audit log hiện có (chốt 30/11/2026).
7. monitoring_app_new.trackers (UPDATE cộng nguyên tử) — store khác Mongo, không chung transaction:
   processed_count += số PI OK (đổi + không đổi);
   metadata.skipped_count += số PI SKIP; metadata.chunk_done += 1.
   Chết giữa 6 và 7 → message giao lại → chạy lại chunk: PI đã đúng value → không ghi lại lịch sử, đếm cộng thêm 1 lần
   — như hôm nay (chốt B2).
   UPDATE ảnh hưởng 0 dòng (tracker bị xóa khi chunk đang chạy) → log warn, bỏ bước 8, ack.
8. chunk_done ≥ chunk_total → DONE (toast kết quả theo đếm trên tracker).
9. Ack message.
Lỗi ở bước 3 – 7 → §4.2.
```

**Đếm cho toast** — Chốt đề xuất 27/11/2026 (Dev review) (BR-16, EC-10):

| Placeholder | Nguồn trên `trackers` |
|---|---|
| `[TOTAL]` | `loaded_count` — tổng PI đã chốt (API ghi lúc tạo job) |
| `[OK]` | `processed_count` |
| `[SKIP]` | `metadata.skipped_count` |
| `[FAIL]` | `[TOTAL]` − `[OK]` − `[SKIP]` — FE tính ([eca-tool.md §E2](#dev-packages-dynamic-field-product-management-eca-tool)) |

- Job `FAILED` (EC-10): chunk tới sau khi `FAILED` được ack ở bước 1, không cộng gì → PI của các chunk đó tự rơi vào `[FAIL]`.
- Job `DONE` sớm (đếm 2 lần — B2): chunk tới sau vẫn được ghi. Toast đã hiện có thể báo trước khi ghi xong; value và lịch sử vẫn ghi đủ khi chunk cuối chạy xong.
- `failed_count` không dùng cho toast.
- Chunk giao lại có thể làm `[OK]` vượt thật → `[FAIL]` âm; FE kẹp `[FAIL]` về 0 — chốt B2.

#### Implementation

| Item | Giá trị |
|------|---------|
| Class / processor / handler | `DynamicFieldBulkWorker.process()` |
| Cỡ chunk | 200 PI, do API chia (theo Sync Request) — chỉnh sau benchmark [TBD - cần Dev xác nhận] |
| Idempotency | Ghi value là `set` → chạy lại chunk cho cùng kết quả. Lịch sử (Chốt BA 30/11/2026 — audit log Mongo): không chống trùng, giữ hành vi audit log hiện có. Chunk giao lại: diff đọc lại Solr, PI đã ghi tính không đổi → không ghi lại lịch sử. Thử lại trong cùng process (§4.2) giữ kết quả diff bước 4 → vẫn ghi đủ lịch sử, nhưng lỗi Mongo giữa bước 6 → lần thử lại ghi lại cả chunk → **trùng dòng** cho PI đã ghi ở lần trước (rủi ro đã chấp nhận). Chết giữa bước 5 và 6 → lần chạy lại thấy PI đã đúng value → **không** ghi lịch sử cho PI đó → thiếu dòng (rủi ro đã chấp nhận, [social-listening-api.md §3.6](#dev-packages-dynamic-field-product-management-social-listening-api)). Đếm: cộng theo chunk như Sync Request, **không** ghi nhận `chunk_no` đã xong → chunk giao lại bị cộng 2 lần; số chunk xong có thể chạm `chunk_total` sớm → `DONE` khi còn chunk đang ghi (giống rủi ro `Synced` theo message cuối của Report Sync). Chunk tới sau `DONE` **vẫn ghi** (bước 1) → không mất ghi, chỉ lệch thời điểm toast. Chốt BA 30/11/2026: giữ hành vi cũ — xem [_code-vs-business-gaps.md](#dev-code-vs-business-gaps) mục B2 |
| Đồng thời | Nhiều chunk của cùng job có thể chạy cùng lúc trên nhiều consumer → mọi cập nhật tracker là phép cộng nguyên tử hoặc có khóa dòng |
| Last-write-wins | Không so phiên bản cụ thể (`_version_: 1` chỉ đòi doc tồn tại); ghi đè value người khác vừa sửa (BR-18, EC-04) |

#### Inputs & outputs

| Nguồn | Đích | Intent |
|-------|------|--------|
| Message chunk + `trackers` | — | Chunk cần ghi, cấu hình lượt |
| Solr PI | Solr PI | Value dynamic field |
| — | Mongo audit log, MySQL `trackers` | Lịch sử, tiến độ, đếm |

#### Failure handling

| Lỗi | Hành vi |
|-----|---------|
| Transient (Solr / MySQL / Mongo / mạng) | Thử lại không giới hạn — §4.2 |
| Permanent (field đã xóa) | `FAILED`, giữ phần đã ghi; chunk còn lại ack, không ghi, PI tính vào `[FAIL]` (EC-10). Job đã `DONE` sớm (B2) → ack, không ghi, **giữ** `DONE` (bước 2) |
| Chunk mồ côi — tracker không còn vì API publish lỗi rồi xóa tracker ([social-listening-api.md §4.5](#dev-packages-dynamic-field-product-management-social-listening-api)) | Log `warn` `{ tracker_id, chunk_no, pi_count }`, ack. Không ghi value, không lịch sử, không requeue. Chunk đã ghi xong **trước** khi tracker bị xóa giữ nguyên value, không ghi bù |
| Chết giữa bước 5 và 6 | Message giao lại → chạy lại chunk; PI đã ghi Solr được tính không đổi → thiếu dòng lịch sử cho PI đó. Rủi ro đã chấp nhận ([social-listening-api.md §3.6](#dev-packages-dynamic-field-product-management-social-listening-api)) |
| Chết giữa bước 6 và 7 | Message giao lại → chạy lại chunk; PI đã đúng value → tính không đổi, không ghi lại lịch sử |
| PI bị xóa giữa bước 3 và 5 (EC-05) | Solr trả `409` nhờ `_version_: 1` → PI tính SKIP, không ghi lịch sử, ghi lại phần còn lại (bước 5). Không tạo doc rác |

### 4.2 Retry khi lỗi — EC-01, EC-02 (giữ hành vi cũ)

Chốt BA 30/11/2026: giữ hành vi cũ — xem [_code-vs-business-gaps.md](#dev-code-vs-business-gaps) mục B2, B3. Worker thử lại **như consumer Report Sync** (`ynm-eca` `report-synchronization.consumer.ts` + `libs/job-trigger-service-core/src/job-consumer.ts`). **Không** có trạng thái treo, giãn cách 1 → 5 → 15 phút, trần treo hay trần một lượt.

| Thuộc tính | Giá trị |
|------------|---------|
| Component | `DynamicFieldBulkWorker` |
| Runtime | Deployment |
| Trigger | Lỗi khi ghi chunk |

#### Flow

```text
Lỗi hạ tầng (Solr / MySQL / Mongo / mạng) ở chunk k
  → giữ message, chờ failedIdleTimeout (Report Sync: 10 giây), chạy lại từ con trỏ trong chunk
  → không giới hạn số lần; status giữ PROCESSING
Exception khác (thoát khỏi vòng thử lại) → reject + requeue → cả chunk chạy lại
Lỗi không phải hạ tầng (field đã bị xóa — EC-10) → FAILED, ack
Không có dòng tracker (chunk mồ côi) → log warn, ack (§4.1 bước 1)
```

#### Implementation

| Item | Giá trị |
|------|---------|
| Trạng thái | `status`: `PROCESSING` (API tạo) → `DONE` / `FAILED` (đã có) — `DONE` khi `chunk_done ≥ chunk_total` (§4.1 bước 8). **Không** dùng lại `TrackerService.increaseProcessCount` của mapping field: hàm này xét `processed_count ≥ loaded_count`, mà `processed_count` không gồm PI SKIP nên job có PI SKIP sẽ không `DONE`; hàm cũng đọc rồi ghi, không cộng nguyên tử. Không cờ treo, không mốc giờ trong `metadata`. Thử lại trong chunk giữ kết quả diff, ghi lại bước 5 – 7; lỗi Mongo giữa bước 6 → lần thử lại có thể trùng dòng lịch sử (chấp nhận) |
| `failedIdleTimeout` | Lấy theo Report Sync (10 giây) — đặt trong `env.yaml` [TBD - cần Dev xác nhận giá trị] |
| FE | Ô `Progress` poll job `PROCESSING` như cũ ([eca-tool.md §E2](#dev-packages-dynamic-field-product-management-eca-tool)). Lỗi hạ tầng → job vẫn hiện đang chạy |

#### Failure handling

| Lỗi | Hành vi |
|-----|---------|
| Lỗi hạ tầng kéo dài | Thử lại mãi, job không `Failed`. Giữ 1 slot prefetch → chunk phía sau chờ |
| Giữ message quá `consumer_timeout` (mặc định RabbitMQ 30 phút) | Broker đóng channel → message giao lại → chunk chạy lại. Như Report Sync hôm nay [TBD - cần Dev xác nhận cấu hình broker] |
| Pod chết giữa chunk | RabbitMQ giao lại message chưa ack → chạy lại cả chunk |

#### Lệch FRD — BA đã chấp nhận

- EC-01: không treo, không toast `job.paused`, không `Failed` sau 60 phút treo. Job kẹt ở `PROCESSING` tới khi service sống lại, không báo.
- EC-02: không trần 60 phút thời gian ghi.
- EC-01 "không ghi lại lô đã commit" và BR-16: chunk giao lại chạy lại và **cộng đếm lần nữa** (§4.1).

### 4.3 Job song song & hàng đợi — EC-09

| Thuộc tính | Giá trị |
|------------|---------|
| Component | Channel RabbitMQ của consumer |
| Runtime | Deployment |
| Trigger | — |

#### Mục tiêu

Giới hạn tải ghi cùng lúc theo năng lực Solr; vượt trần thì nằm chờ, không lỗi, không trần thời gian chờ.

#### Implementation — Chốt đề xuất 27/11/2026 (Dev review)

| Item | Giá trị |
|------|---------|
| Trần | Số **chunk** xử lý song song = `prefetchCount` × số pod worker. Khởi điểm **11** (khớp benchmark 11 job, FRD S4) |
| Nơi cấu hình | `workers/src/env.yaml` → `rabbitmq.channels.DynamicFieldBulk.prefetchCount` (mẫu `channels.ReportBuilder.prefetchCount: 20`) |
| Hàng đợi | Queue FIFO theo chunk. API publish liền toàn bộ chunk của một job → chunk của job mới nằm sau chunk của job trước |
| Job chờ | Tracker `PROCESSING` từ lúc tạo, `processed_count = 0` tới khi worker xử lý chunk đầu. Ô `Progress` hiện như đang chạy, tiến độ 0 % (EC-09) |
| Vượt trần | Không báo lỗi, không trần thời gian chờ |
| Không làm | Không đếm job `PROCESSING` trong `trackers` để chặn theo job |

### 4.4 Audit log Mongo cho dynamic field — BR-19

Chốt BA 30/11/2026: lịch sử dynamic field dùng audit log Mongo hiện có của PI. Hợp đồng dữ liệu (map BR-19, message, thứ tự ghi, rủi ro): [social-listening-api.md §3.6](#dev-packages-dynamic-field-product-management-social-listening-api).

| Thuộc tính | Giá trị |
|------------|---------|
| Component | `AuditLogEventWorker` (sửa) · `AuditLogWriter` (mới) · entity `libs/core/src/entities/mongo/audit-log-*.ts` (sửa) |
| Runtime | Deployment `@ynm/ecomheat-worker` |
| Trigger | Queue `ecomheat.audit_log_event` (event của API) · gọi thẳng từ `DynamicFieldBulkWorker` (§4.1 bước 6) |

#### Hiện trạng (code 30/11/2026)

- `AuditLogEventWorker.auditLogActivity`: insert header → với mỗi field trong `new` (trừ `updated_at`) so `raw[field]` ↔ `new[field]` bằng `isChanged` → `insertMany` value. Không field nào đổi → xóa header.
- `isChanged`: `isNumber(raw) ? raw !== +value : raw !== value`.
- `AuditLogValue.previous_value`, `new_value`: `@Prop({ required: true, type: Mixed })`.
- Không khai index Mongo cho 2 collection trong code.

#### Sửa

| Sửa | Lý do |
|---|---|
| Bỏ `required: true` ở `previous_value`, `new_value` | Mongoose `required` từ chối `null` → gắn lần đầu (cũ trống) và gỡ value (mới `null`) không lưu được |
| `isChanged`: xét `null` / `undefined` trước — `null` = `null`, `null` ≠ mọi value; sau đó mới so số | `+null` = `0` → gỡ value `0` (Number cho phép `0`) bị coi là không đổi, mất dòng |
| `AuditLogEventMessage.action` nhận thêm `set_field`, `clear_field` | Nhãn BR-19. Event cũ của `many-update` giữ nguyên |
| Tách phần ghi header + value thành `AuditLogWriter.write({ raw, new, table, user, action })` | `DynamicFieldBulkWorker` gọi thẳng; `AuditLogEventWorker` gọi lại hàm này rồi mới chạy nhánh industry–brand như cũ |

#### Không chống trùng (giữ hành vi cũ)

Chốt 30/11/2026: **không** thêm field hay index chống trùng vào audit log. Ghi như hiện tại — insert header → insertMany value → không field nào đổi thì xóa header. Event giao lại hoặc thử lại sau lỗi Mongo có thể sinh dòng trùng — rủi ro đã chấp nhận ([social-listening-api.md §3.6](#dev-packages-dynamic-field-product-management-social-listening-api)). Cơ chế chống trùng, nếu cần, làm ở feature khác (ngoài scope).

#### Index Mongo

| Collection | Index | Dùng cho |
|---|---|---|
| `audit_log_headers` | `{ record_pk: 1, table: 1, created_at: -1 }` | API chi tiết đọc 200 dòng mới nhất của 1 PI (BR-20, P95 ≤ 2s) |
| `audit_log_values` | `{ audit_log_id: 1 }` | Lấy value theo header |

- Index đang có trên production: [TBD - cần Dev xác nhận] (code không khai).
- Tạo index trên collection đã có dữ liệu production: build nền, khung giờ chạy [TBD - cần Dev xác nhận]. Nơi khai (`@Schema` / `SchemaFactory.index` hay script vận hành): [TBD - cần Dev xác nhận].

#### Failure handling

| Lỗi | Hành vi |
|-----|---------|
| Mongo lỗi khi `DynamicFieldBulkWorker` ghi | Như lỗi hạ tầng §4.2 — thử lại, giữ kết quả diff; dòng đã ghi ở lần trước có thể bị ghi trùng (chấp nhận) |
| Mongo lỗi ở `AuditLogEventWorker` | Theo hành vi ack của `@ynm/nestjs-rabbitmq` khi handler throw — §7 #5 |
| Event giao lại sau khi đã ghi | Ghi thêm 1 dòng trùng — hành vi hiện có, chấp nhận |

---

## 5. Deployment & config

| Work item | Component | Manifest | Config |
|-----------|-----------|----------|--------|
| §4.1 → §4.4 | `@ynm/ecomheat-worker` | `workers/src/k8s/` · `workers/src/Dockerfile` | `workers/src/env.yaml`: consumer `dynamicFieldBulk` (`queue: ecomheat.dynamic_field_bulk`, `exchange: ynm-eca`, `routingKeys`, `createQueueIfNotExists`, `enable`) + `channels.DynamicFieldBulk.prefetchCount` (11). Consumer `auditLogEvent` giữ nguyên. **Branch TH (khi mở TH):** override queue của consumer `dynamicFieldBulk` thành `th.ecomheat.dynamic_field_bulk` trong `values.*.yaml` (env đề xuất `RABBITMQ_CONSUMER_DYNAMIC_FIELD_BULK_QUEUE`, mẫu `RABBITMQ_CONSUMER_AUDIT_LOG_EVENT_QUEUE`); collection và DB đã có sẵn. Index Mongo §4.4 cho cả Mongo VN và TH |

Ghi chú hạ tầng: Jenkins lọc package đổi theo hậu tố `-service` / `-worker` / `-job`; Docker build dùng package `@ynm/*` **đã publish** — sửa `libs/core` chỉ có hiệu lực sau flow Lerna / CI (theo 03-F01).

---

## 6. Verification & ops

| Việc | Component | Cách |
|------|-----------|------|
| Chạy local | Worker | `yarn worker:dev` + `env.yaml` trỏ testing; bơm message chunk `{ tracker_id, chunk_no, product_item_ids }` |
| Lượt thường | Worker | Job 1.000 · 10.000 · 50.000 PI → `PROCESSING → DONE`; đếm OK + FAIL + SKIP = tổng; lịch sử: mỗi PI đổi value có 1 header (lọc `record_pk` thuộc tập PI, `user` = người chốt job, `created_at` trong khoảng chạy job), mỗi header 1 value; nạp lại ≤ 1 giây thấy value |
| VN / TH — khi mở TH | Worker | Job tạo trên tool TH → chỉ worker TH nhận message, value chỉ đổi ở `th_product_items`, tracker ở `th_monitoring_app_new`; `product_items` không đổi. Job VN ngược lại |
| Chunk mồ côi | Worker | Bơm chunk có `tracker_id` không tồn tại → 1 log `warn`, message rời queue sau 1 lần giao, 0 PI đổi, 0 dòng lịch sử. Ngắt MySQL khi worker đọc tracker → chunk **không** bị ack, mở lại thì ghi đủ |
| Skip | Worker | Archive ≥ 1 PI sau khi chốt → SKIP, job không `Failed` |
| Lỗi hạ tầng | Worker | Chặn Solr sau khi ≥ 1 chunk commit → worker thử lại mỗi `failedIdleTimeout`, job vẫn `PROCESSING`; mở lại → chạy tiếp tới `DONE` |
| Chunk giao lại | Worker | Kill pod sau bước 6, trước bước 7 → chunk chạy lại; PI đã ghi không sinh thêm dòng lịch sử (diff thấy đã đúng value); số đếm có thể vượt tổng (hành vi đã chấp nhận). Kill giữa bước 5 và 6 → thiếu dòng cho PI đã ghi (rủi ro đã chấp nhận) |
| Audit log | Worker | Event API và ghi thẳng từ job:<br>(1) gắn lần đầu (value cũ trống) → `previous_value` `null`, lưu được;<br>(2) gỡ value `0` → có dòng, `new_value` `null`;<br>(3) gỡ Text → có dòng;<br>(4) event `many-update` cũ → hành vi như trước |
| PI bị xóa giữa đọc và ghi (EC-05) | Worker | Xóa doc PI sau bước 3 (chặn tạm giữa bước 3 và 5) → Solr `409`; PI tính SKIP, không có doc rác (`id:<pi>` trả 0 doc), không có header audit cho PI đó |
| Field bị xóa | Worker | Set `deleted_at` của field trong MySQL staging khi job đang chạy (API xóa trả `409` khi còn job) → `FAILED`; `[FAIL]` = `loaded_count` − `processed_count` − `metadata.skipped_count` |
| Song song (benchmark) | Worker | 11 job cùng lúc (k6 / script), `prefetchCount` 11 → job sau nằm chờ (`PROCESSING`, `processed_count = 0`), ô `Progress` hiện 0 %; đo P50 / P95 job 50.000 PI và tải Solr với `commitWithin=1000` |
| Kiểm tra output | Solr, Mongo | Query value trên Solr; đếm header `audit_log_headers` theo `record_pk` thuộc tập PI + `user` + khoảng thời gian chạy job |
| Monitor lỗi | Worker | Log theo `tracker_id`; kênh alert [TBD - cần Dev xác nhận] |

---

## 7. Open questions

| # | Câu hỏi | Owner | Status |
|---|---------|-------|--------|
| 1 | Package đặt worker (§2) — khuyến nghị A `workers/src` | Dev | Open |
| 2 | Cơ chế thử lại (§4.2) | Dev | Closed 26/11/2026 — như consumer Report Sync, chốt B2 |
| 3 | Trần job song song thật; giới hạn theo lô hay theo job (§4.3) | Dev / Infra | Đóng — Chốt đề xuất 27/11/2026 (Dev review): theo chunk, `prefetchCount` × số pod, khởi điểm 11; benchmark ở §6 |
| 4 | Cỡ chunk (API chia, mặc định 200 theo Sync Request). Chống cộng đếm 2 lần: không làm — chốt B2 | Dev | Open (chỉ cỡ chunk) |
| 5 | Hành vi ack của `@ynm/nestjs-rabbitmq` khi handler throw (requeue / bỏ) — cùng câu hỏi F-01 của 03-F01 | Dev | Open |
| 6 | Trạng thái tracker job dynamic field | Dev | **Đóng 07/12/2026:** theo mẫu mapping field — `PROCESSING` → `DONE` / `FAILED`, không dùng `QUEUED`, không đổi `TRACKER_STATUS`, không thêm `PAUSED` (chốt B2). FE giữ poll `PROCESSING` ([eca-tool.md §E2](#dev-packages-dynamic-field-product-management-eca-tool)) |
| 7 | Index Mongo §4.4: index đang có trên production, nơi khai index | Dev | Open |

---

<a id="dev-packages-dynamic-field-report-sync-overview"></a>

# Phần 10 — TDU dynamic-field-report-sync — overview

> Nguồn: [packages/dynamic-field-report-sync/overview.md](https://git.portal.younetmedia.com/YNM/product-ai-docs/-/blob/feature/dynamic-field-dev/EcomHeat/specs/07-dynamic-field/technical-specs/packages/dynamic-field-report-sync/overview.md)

# TDU overview — dynamic-field-report-sync

| Thuộc tính | Giá trị |
| ---------- | ------- |
| Product | EcomHeat |
| Initiative | `07-dynamic-field` |
| TDU | `dynamic-field-report-sync` |
| Layout | TDU |
| Owner team | `application` |
| Child kinds | `http_api`, `fe_ui`, `general` |
| FRD cover | 07-F01: BR-22 → BR-27 · US-06, US-09 (phần BR-27) · BR-04 / EC-08 (tooltip `Sync Only Segmentation`) · Analysis Report chép value dynamic field (chốt BA 30/11/2026, chưa có BR) |
| Phụ thuộc TDU | `dynamic-field-foundation` · `dynamic-field-product-management` (`GET eca/dynamic-fields` + hook quyền cho tooltip — §4) |
| Root architecture | [architecture.md](#dev-architecture) |
| Document version | 0.1 |
| Date | 25/11/2026 |
| Status | Draft |

**Owner team** (một trong): `application` · `data_processing` · `data_crawler` · `rnd`  
**Child kinds** (checklist, có thể nhiều): `http_api` · `fe_ui` · `data_pipeline` · `crawler` · `ai_solution` · `general`

---

## 1. Phạm vi TDU

- **IN:**
  - Sync Mode thứ 3 `Sync Only Segmentation` trên popup `Create Sync Request`: radio, ghi chú `sync.modeNote` + tooltip `sync.modeNoteTip`, `ⓘ` cạnh từng mode (BR-22, BR-24).
  - Tooltip mode mới liệt kê field đang mở từ `GET eca/dynamic-fields`; lỗi thì hiện chữ `Segmentation` (BR-04, EC-08 — FRD 1.6 / 1.7). Quyền đọc như tooltip `Sync All Fields`: `eca/report-synchronization` · `create`.
  - Mode mới chỉ gửi danh sách dynamic field xuống PIW / PIM; áp cổng lock Restricted Industries như `Sync All Fields` (BR-23, BR-24 — D1, D2, D3).
  - `Sync All Fields` gửi thêm danh sách dynamic field cùng mapping và `labels` (BR-27).
  - Danh sách sync request: cột `Sync Mode` ngay sau `Title`, bộ lọc `Sync Mode` 3 lựa chọn (BR-26). Giữ nhánh `all_fields` của `filter-parser.js`, chỉ thêm nhánh lọc mode mới — Chốt BA 30/11/2026: giữ hành vi cũ — xem [_code-vs-business-gaps.md](#dev-code-vs-business-gaps) mục B6.
  - Verify consumer `ynm-eca` ghi đúng value dynamic field, gồm value trống (BR-23, EC-11, EC-13).
  - Analysis Report đã approve gửi thêm danh sách dynamic field cùng `MAPPING_FIELDS` (`ynm-ecomheat`) — Chốt BA 30/11/2026: dynamic field đi theo luật field mapping (mục C4).
- **OUT:**
  - Định nghĩa dynamic field, schema Solr, bảng định nghĩa field — TDU `dynamic-field-foundation`.
  - Ghi value trên PI, job nền gắn / gỡ hàng loạt — TDU `dynamic-field-product-management`.
  - Job tính WS/MS và Sync industry (BR-28, BR-29) — TDU `dynamic-field-wsms-snapshot`.
  - Cách chọn PI, trần số Product ID (FE 5.000, super system admin 10.000), quyền tạo request, callback `synced`, rebuild Industry–Brand relationship — giữ nguyên (BR-25, D4).
  - Kiểm `form_data.sync_mode` ở SL-API, chặn tên field sai trước khi gửi, trạng thái `Failed` cho sync request — không làm (Chốt BA 30/11/2026: giữ hành vi cũ — xem [_code-vs-business-gaps.md](#dev-code-vs-business-gaps) mục C1 – C3).
- **Ship:** 4 repo, theo thứ tự ở §4.

---

## 2. FRD / BR / US cover

| FRD | BR / US in-scope | Ghi chú |
| --- | ---------------- | ------- |
| [07-F01](dynamic-field-ba-docs.md#frd-07-f01) | BR-22, BR-24 · US-06-AC-01 | Popup: radio thứ 3, `sync.modeNote` + `sync.modeNoteTip`, `ⓘ` từng mode — `eca-tool` + giá trị mode ở SL-API |
| 07-F01 | BR-04 (chỗ thứ 5) · EC-08 `[Sync]` · US-06-AC-11 · US-08-AC-01, AC-03 (phần tooltip) · US-01-AC-08 (dòng popup) | Tooltip `Sync Only Segmentation` nạp `GET eca/dynamic-fields` mỗi lần mở popup; lỗi → chữ `Segmentation` — `eca-tool`. Quyền đọc `eca/report-synchronization` · `create`: hook ở TDU `dynamic-field-product-management` (`social-listening-api.md` §3.1) |
| 07-F01 | BR-23 · EC-11 · US-06-AC-02 → AC-04 | `fields` chỉ có dynamic field; consumer chỉ ghi record đã có, value trống → `null` — SL-API + verify `ynm-eca` |
| 07-F01 | BR-24 · EC-12 · US-06-AC-05, AC-06 | Lock plan như `Sync All Fields`; log lý do skip = lock — SL-API |
| 07-F01 | BR-25 · US-06-AC-07 | Không đổi — `Select Data Set`, trần Product ID, quyền. Trần FE 5.000 khớp FRD 1.4 (mục A1); trần 10.000 của super system admin giữ theo code, FRD không cần nêu (chốt 07/12/2026) |
| 07-F01 | BR-26 · US-06-AC-08, AC-09 | Cột + bộ lọc — `eca-tool`. **Lệch FRD — BA đã chấp nhận:** giữ nhánh `all_fields` của `filter-parser.js`, lọc `Sync All Fields` trả cả request mode mới (mục B6) |
| 07-F01 | EC-13 · US-06-AC-10 | Hai mode cùng ghi một record: last-write-wins, mode mới không đè mapping / `labels` — verify `ynm-eca` |
| 07-F01 | BR-27 · US-09-AC-01 → AC-03 | `Sync All Fields` = `MAPPING_FIELDS` + dynamic field; `Sync Only Labels` không đổi — SL-API |

Nghiệm thu nghiệp vụ vẫn theo FRD. Tech coverage qua ma trận trong
[`../../README.md`](#dev-readme).

---

## 3. Repo & child specs

| Repo | Child kind | File child | Vai trò |
| ---- | ---------- | ---------- | ------- |
| `social-listening-api` | `http_api` | [social-listening-api.md](#dev-packages-dynamic-field-report-sync-social-listening-api) | **Phần lớn thay đổi** (§6.2, §6.2a): Sync Mode mới, mode mới chỉ gửi dynamic field, lock plan như `Sync All Fields`, BR-27 |
| `eca-tool` | `fe_ui` | [eca-tool.md](#dev-packages-dynamic-field-report-sync-eca-tool) | UI Report Synchronization: radio Sync Mode thứ 3, `ⓘ` từng mode + tooltip danh sách field, cột + bộ lọc `Sync Mode` |
| `ynm-eca` | `general` | [ynm-eca.md](#dev-packages-dynamic-field-report-sync-ynm-eca) | Consumer ghi PIW / PIM (`services/k8s-job-trigger`) — **dự kiến chỉ verify**, điều kiện ở §6.3 |
| `ynm-ecomheat` | `general` | [ynm-ecomheat.md](#dev-packages-dynamic-field-report-sync-ynm-ecomheat) | Analysis Report approve: `fields` = `MAPPING_FIELDS` + dynamic field (§6.4) |

Mọi child phải đủ **Core sections** (C1–C7). Extension theo kind — xem
`ai-workflow/tech/write-tech-spec.md`.

---

## 4. Phụ thuộc & thứ tự

- Phụ thuộc TDU `dynamic-field-product-management` — **chặn** phần tooltip: endpoint `GET eca/dynamic-fields` và hook quyền nhận `eca/report-synchronization` · `create` phải deploy trước `eca-tool` của gói này.
- Phụ thuộc TDU khác: `dynamic-field-foundation` — **chặn**: cách lưu value dynamic field trên Solr (`solr-schemas`) phải chốt trước, vì quyết định consumer `ynm-eca` có phải sửa không (§6.3).
- Contract shared: giá trị Sync Mode mới dùng chung `social-listening-api` (`hooks/constants.js`) và `eca-tool` (2 file hằng số) — phải trùng chuỗi. Tên Solr field dynamic field: quy tắc ở §6.2a + `dynamic-field-foundation` §7.
- Thứ tự merge trong TDU:
  1. `social-listening-api` — nhận và xử lý mode mới, BR-27, nhánh lọc mode mới. Deploy trước để request tạo từ FE mới không rơi vào nhánh mặc định.
  2. `eca-tool` — radio thứ 3, `ⓘ` từng mode + tooltip danh sách field, cột, bộ lọc. Deploy sau `social-listening-api` của TDU `dynamic-field-product-management` (`GET eca/dynamic-fields` + hook quyền).
  3. `ynm-eca` — không đổi code; chạy kiểm thử §6.3 trên staging sau khi `solr-schemas` đã có field dynamic.
  4. `ynm-ecomheat` — Analysis Report gửi thêm dynamic field; sau `solr-schemas` và bảng định nghĩa field (foundation).

---

## 5. NFR gói

FRD S4 không đặt mốc riêng cho sync. Gói giữ hiệu năng luồng đang chạy.

| Hạng mục | Mục tiêu |
| -------- | -------- |
| Kích thước message | `Sync All Fields` thêm N tên dynamic field vào `fields` (4 field go-live). Không đổi số message: vẫn 1–2 message mỗi chunk 200 PI |
| Thời gian sync một request | Đề xuất: không chậm hơn `Sync All Fields` hiện tại quá **20%** với 4 field go-live, đo cùng request 1.000 PI × 12 tuần trên staging. Mốc do Dev đề xuất, FRD không đặt — [TBD - cần Dev xác nhận] |
| Đọc định nghĩa field | **1** lần đọc mỗi request, không đọc lại theo chunk |
| Data freshness | Value ghi xuống là value của PI **lúc consumer chạy** (BR-23, BR-27) — đúng hành vi consumer hiện tại |

---

## 6. Tái dùng luồng `Sync All Fields` — hiện trạng & thay đổi

`Sync Only Segmentation` chạy **cùng luồng** với `Sync All Fields`, cùng áp cổng lock Restricted Industries (BR-24 — popup hiện "(Apply Restricted Industries)" dưới cả 2 mode). Khác biệt duy nhất về kỹ thuật là **danh sách field** gửi trong message.

**Nhãn `(Apply Restricted Industries)`** (BA xác nhận 30/11/2026, đã kiểm code):

- Chỉ là **cảnh báo** trên UI: lượt sync này **không** áp cho industry đang bị restricted. Nhãn không quyết định hành vi.
- Hành vi nằm ở SL-API `buildIndustryLockPlan` (`send-synchronization.js`): `appliesIndustryLock = sync_mode === ALL_FIELDS && có industry đang lock` → tách filter `industry_id` đang lock / không lock, chỉ sync kỳ còn mở của industry đang lock.
- Hiện nhãn chỉ hiện dưới `Sync All Fields` (`eca-tool` `ReportSynchronization/index.js` dòng 624, `messages.lockIndustryWarning`).
- `Sync Only Segmentation`: hiện cùng nhãn và áp cùng cổng lock — hành vi giống hệt `Sync All Fields` (§6.2, quyết định D3).

Khảo sát 25/11/2026 trên nhánh `development`: `social-listening-api` (commit `302f4593d`) · `ynm-eca` (commit `e61b9047f`).

### 6.1 Luồng hiện tại

1. **SL-API** — `src/services/eca/report-synchronization/hooks/send-synchronization.js`:
   - Chọn field: `fields = sync_mode === ONLY_LABELS ? ['labels'] : MAPPING_FIELDS`. `MAPPING_FIELDS` = `industry_id`, `brand_id`, `model_id`, `product_line_id`, `manual_standard_category_id-standard_category_id`, `labels`.
   - Cổng lock: `buildIndustryLockPlan` — `appliesIndustryLock = sync_mode === ALL_FIELDS && …`; thêm `lookupFilters` để SKIP period đã chốt của industry đang lock.
   - Gửi message vào queue `app.eci.trigger.report_synchronization`.
2. **Consumer `ynm-eca`** — `services/k8s-job-trigger/src/consumers/report-synchronization.consumer.ts`:
   - Đọc PI với đúng danh sách `fields` của message.
   - Tìm record PIW / PIM **đã có** theo ID (`{prefix}_{product_item_id}`), áp `lookupFilters`. Không tạo record mới.
   - Mỗi field: `doc[toField] = item[fromField] ?? null` (dạng `from-to` để map tên khác nhau), rồi update Solr.
   - Không phụ thuộc Sync Mode.
   - Lỗi Solr / mạng: chờ `failedIdleTimeout` rồi chạy lại từ cursor đang dở, không giới hạn số lần; exception khác → reject message.
3. **Đánh dấu `synced`** — consumer gọi `PUT report-synchronizations/:id` của `ynm-ecomheat` (`services/api`):
   - Có Redis tracking (khi có phần lock đang mở cần sync): mỗi message mang `processId` + `hash`, xóa key `eca:report-sync:{id}:{hash}`; hết key mới đổi `synced`.
   - Không có Redis tracking: chỉ message cuối mang `processId`, gọi API đổi `synced`.
   - Sau khi `synced`: rebuild + clean Industry–Brand relationship (queue `INDUSTRY_BRAND_RELATIONSHIP`), áp cho mọi mode.

Request được lưu ở Mongo `report_synchronizations` (status mặc định `waiting_for_execution`); trước khi lưu, SL-API kiểm queue sống (`checkHealthQueueRabbit`). Mỗi chunk 200 PI được lọc theo quyền dữ liệu của user (`restricted-product-item-filters`, `page_access: 'management'`).

### 6.2 Đối chiếu BR — thay đổi cần làm

| BR 07-F01 | Hiện trạng | Thay đổi |
|---|---|---|
| BR-22 Sync Mode thứ 3 | `SYNC_MODE` (`hooks/constants.js`) chỉ có `all_fields`, `only_labels` | SL-API: thêm giá trị mode mới (tên giá trị do Dev chốt) |
| BR-23 chỉ cập nhật value dynamic field | `fields` chọn theo mode | SL-API: mode mới → `fields` = danh sách dynamic field đang có (đọc từ nguồn danh sách field — BR-04) |
| BR-23 PI chưa có record PIW / PIM ở period → SKIP | Consumer chỉ update record tìm thấy | Không đổi |
| BR-23 field trống trên PI → ghi trống xuống record | `?? null` ghi null | Không đổi — QC kiểm Solr xóa giá trị khi nhận null |
| BR-24 áp cổng lock | `appliesIndustryLock` chỉ xét `ALL_FIELDS` | SL-API: áp cho `LOCKED_SYNC_MODES` = `ALL_FIELDS` + `ONLY_DYNAMIC_FIELDS`. Giá trị `sync_mode` lạ **không** áp lock (rủi ro C3, giữ hành vi cũ). Khớp [`social-listening-api.md`](#dev-packages-dynamic-field-report-sync-social-listening-api) §4.2 — Chốt đề xuất 27/11/2026 (Dev review) |
| BR-27 `Sync All Fields` ghi thêm value dynamic field | `MAPPING_FIELDS` là danh sách cố định | SL-API: nối danh sách dynamic field vào `MAPPING_FIELDS` lúc chạy — field mở sau không cần release |
| BR-26 lọc danh sách theo `Sync Mode` | `filter-parser.js`: filter `all_fields` = "`sync_mode` khác `only_labels` hoặc không có" | Giữ nhánh `all_fields` — Chốt BA 30/11/2026: giữ hành vi cũ — xem [_code-vs-business-gaps.md](#dev-code-vs-business-gaps) mục B6. Hệ quả: lọc `Sync All Fields` trả cả request `Sync Only Segmentation`. Lệch FRD — BA đã chấp nhận.<br>Vẫn thêm 1 nhánh cho mode mới: hiện giá trị lạ rơi vào `return {}` (không lọc) |

### 6.2a Quyết định Dev (25/11/2026)

| # | Quyết định | Áp dụng |
|---|---|---|
| D1 | Thêm **một giá trị Sync Mode mới** cho `Sync Only Segmentation` trong `SYNC_MODE` | SL-API `hooks/constants.js`; tên giá trị Dev đặt khi code |
| D2 | Mode mới **chỉ gửi danh sách dynamic field** trong `fields` — không gửi `MAPPING_FIELDS` | SL-API `send-synchronization.js` (chỗ chọn `fields` theo mode) |
| D3 | **Lock plan giống hệt `Sync All Fields`**: cùng `buildIndustryLockPlan` (rolling boundary, tách message locked / unlocked, `lookupFilters`), cùng cơ chế theo dõi hoàn tất (Redis khi có phần lock đang mở) | SL-API: `appliesIndustryLock = LOCKED_SYNC_MODES.includes(sync_mode) && …`, với `LOCKED_SYNC_MODES = [ALL_FIELDS, ONLY_DYNAMIC_FIELDS]` ([`social-listening-api.md`](#dev-packages-dynamic-field-report-sync-social-listening-api) §4.2) |
| D4 | Phần còn lại của luồng **giữ nguyên**: tạo request, chia chunk 200 PI, lọc theo quyền dữ liệu, consumer `ynm-eca`, callback `synced` về `ynm-ecomheat` | Không sửa code ngoài D1–D3 và mục *Vẫn phải làm* bên dưới |

**Cách dựng danh sách field** (D2, BR-27) — SL-API `send-synchronization.js`, dựng **một lần mỗi request**, trước vòng chia chunk:

```js
// đọc một lần / request, không đọc lại cho từng chunk 200 PI
const dynamicFieldNames = await getDynamicFieldSolrNames(app); // nguồn định nghĩa field (BR-04)

const fieldsByMode = {
  [SYNC_MODE.ALL_FIELDS]: [...MAPPING_FIELDS, ...dynamicFieldNames],   // BR-27
  [SYNC_MODE.ONLY_LABELS]: ['labels'],
  [SYNC_MODE.ONLY_DYNAMIC_FIELDS]: dynamicFieldNames                 // D2
};
const fields = fieldsByMode[sync_mode] || fieldsByMode[SYNC_MODE.ALL_FIELDS];
```

- `sync_mode` thiếu hoặc lạ → `ALL_FIELDS`, như hiện tại; lúc đó **không** áp cổng lock (C3). Snippet khớp [`social-listening-api.md`](#dev-packages-dynamic-field-report-sync-social-listening-api) §4.1 — Chốt đề xuất 27/11/2026 (Dev review).

- `getDynamicFieldSolrNames` đọc bảng định nghĩa dynamic field (`sl-api-migrates`, TDU `dynamic-field-foundation`) và trả tên Solr field của từng field. Tên service / bảng: [TBD - cần Dev xác nhận].
- Danh sách **chốt lúc gửi request**; field mở sau đó không thuộc request này.
- Field mở sau **không cần release** (BR-04): danh sách lấy từ data, không hardcode.
- Consumer `ynm-eca` không đổi khi PI và PIW / PIM dùng **cùng tên** Solr field (không cần dạng `from-to`).

**Quy tắc tên Solr field của dynamic field** (chốt ở `dynamic-field-foundation` / `solr-schemas`):

| Quy tắc | Lý do |
|---|---|
| Không chứa dấu `-` | Consumer tách mỗi phần tử theo `-` thành `from-to` |
| Dạng `dynamic_field_<kiểu>_<code>`, dựng từ kiểu + cột `code` lúc tạo (vd `dynamic_field_number_pack_size`) — [solr-schemas.md §4.1](#dev-packages-dynamic-field-foundation-solr-schemas) | Tên tường minh, đọc được trên Solr (feedback PM 01/12/2026). Chốt lúc tạo, không đổi → nếu sau này đổi tên hiển thị thì value trên PI và PIW / PIM không bị mất |
| Cùng tên trên PI và PIW / PIM | Consumer copy `doc[name] = PI[name] ?? null` |
| Liệt kê tên cụ thể, không dùng wildcard (`dynamic_field_*`) | Consumer chỉ copy tên có trong danh sách. Field trống trên PI không có trong kết quả Solr → wildcard không bao giờ xóa được value cũ. Tên cụ thể cho ra `null` → đúng BR-23 (field trống ghi trống) |

Nơi khác có `MAPPING_FIELDS`: `ynm-ecomheat` `workers/src/src/core/constant.ts` (luồng Analysis Report — §6.4) — hằng số không đổi, nối thêm dynamic field lúc chạy (chốt BA 30/11/2026, §7 #2); Sync industry chiều 1 đưa cùng tên field vào danh sách field cập nhật (xem `dynamic-field-wsms-snapshot` §6).

**Vẫn phải làm** (theo BR, không thuộc quyết định trên):

- BR-26 (tối thiểu): thêm nhánh lọc mode mới trong `buildSyncModeFilter`; nhánh `all_fields` giữ nguyên (§6.2).
- BR-27: `Sync All Fields` nối thêm danh sách dynamic field vào `MAPPING_FIELDS` (§6.2).

**Giữ như hiện tại** (không đổi theo D4):

- Sau khi request `synced`, `ynm-ecomheat` vẫn rebuild + clean Industry–Brand relationship cho mọi mode, kể cả mode mới (không đổi industry / brand nên là việc thừa, chấp nhận).
- Rủi ro sẵn có: không có Redis tracking thì `synced` dựa vào message cuối chạy xong sau cùng — mode mới thừa hưởng, không do 07-F01.
- Lỗi khi ghi: consumer thử lại mỗi `failedIdleTimeout` (10 giây), không giới hạn; sync request không có trạng thái `Failed`. Không thêm bước chặn tên field sai trước khi gửi — tên field lấy từ bảng định nghĩa field nên rủi ro thấp; một tên sai sẽ kẹt queue (prefetch 1).
- SL-API không kiểm `form_data.sync_mode`. FE luôn gửi 1 trong 3 giá trị.
- Chốt BA 30/11/2026: giữ hành vi cũ — xem [_code-vs-business-gaps.md](#dev-code-vs-business-gaps) mục C1 – C3.

### 6.3 Điều kiện để consumer `ynm-eca` không phải sửa

Consumer copy field **theo tên**. Nên phụ thuộc cách lưu value dynamic field (quyết định ở `dynamic-field-foundation` / `solr-schemas`):

- **Mỗi field là một Solr field riêng trên cả PI và PIW / PIM** (cùng tên, hoặc map được bằng dạng `from-to`): SL-API gửi danh sách tên field → consumer giữ nguyên. **Khuyến nghị.**
- **Mọi value gom một field nested / JSON:** consumer copy cả field vẫn chạy, nhưng tìm kiếm theo từng field (khoảng số, chứa chuỗi — BR-06) khó hơn.

Dù chọn cách nào: Dev chạy thử consumer với một dynamic field trong `fields` (gồm case value trống) trước khi chốt "không sửa".

### 6.4 Luồng khác cùng gửi vào queue này

- `ynm-ecomheat` `workers/src/src/processors/report-analyzer.worker.ts` (Analysis Report đã approve → `synchronize()`) gửi vào cùng queue với `MAPPING_FIELDS` riêng ở `workers/src/src/core/constant.ts` — danh sách này **không có** `labels`, không áp cổng lock. **Chốt BA 30/11/2026** (mục C4): dynamic field đi theo luật field mapping → gửi thêm danh sách dynamic field cùng `MAPPING_FIELDS`; `labels`, cổng lock, sheet impact giữ nguyên — [ynm-ecomheat.md](#dev-packages-dynamic-field-report-sync-ynm-ecomheat).
- Sync industry (Data Team) — chiều PI → PIW / PIM có thể cũng đi consumer này; xem [`../dynamic-field-wsms-snapshot/overview.md`](#dev-packages-dynamic-field-wsms-snapshot-overview) §6.

---

## 7. Câu hỏi mở của gói

| # | Câu hỏi | Phương án | Khuyến nghị | Status |
|---|---|---|---|---|
| 1 | Tên giá trị Sync Mode mới | A. `only_dynamic_fields`<br>B. `dynamic_fields` | **A** — cùng kiểu `only_labels` | [TBD - cần Dev xác nhận] |
| 2 | Luồng Analysis Report của `ynm-ecomheat` (`report-analyzer.worker.ts`, `MAPPING_FIELDS` riêng, không có `labels`) có thuộc BR-27 không | A. Không — BR-27 chỉ nói sync request trên màn Report Synchronization<br>B. Có — dùng cùng helper danh sách field | **A**, ghi rõ ngoài scope; mở ticket riêng nếu business cần | **Chốt B — BA 30/11/2026** (thay chốt A): dynamic field đi theo luật field mapping — [ynm-ecomheat.md](#dev-packages-dynamic-field-report-sync-ynm-ecomheat), mục C4 |
| 3 | Trần Product ID / request: FRD BR-25 ghi **1.000** (tới FRD 1.3); FE `eca-tool` đang cho **5.000** (`DEFAULT_MAX_CHARACTERS * 5`), super system admin **10.000** (`MAX_CHARACTER_SPECIFIC_PI`); SL-API không kiểm | A. Giữ hành vi FE hiện tại, sửa câu chữ FRD<br>B. Đổi FE về 1.000 | **A** — BR-25 nói "như 2 mode đang chạy"; báo BA sửa con số, không đổi code trong 07-F01 | Chốt A — Chốt BA 30/11/2026: giữ hành vi cũ — xem [_code-vs-business-gaps.md](#dev-code-vs-business-gaps) mục A1. **Đóng** — FRD 1.4 (01/12/2026) sửa BR-25 thành 5.000 |
| 4 | SL-API không kiểm `form_data.sync_mode` khi tạo request. Giá trị lạ hoặc thiếu → gửi `MAPPING_FIELDS` nhưng **không** áp cổng lock | A. Thêm kiểm `sync_mode` ∈ 3 giá trị ở `before.create`<br>B. Giữ nguyên | Giữ nguyên (B) | Chốt B — Chốt BA 30/11/2026: giữ hành vi cũ — xem [_code-vs-business-gaps.md](#dev-code-vs-business-gaps) mục C3. FE chỉ gửi 3 giá trị hợp lệ; rủi ro còn ở người gọi API trực tiếp |

---

<a id="dev-packages-dynamic-field-report-sync-social-listening-api"></a>

# Phần 11 — TDU dynamic-field-report-sync — social-listening-api

> Nguồn: [packages/dynamic-field-report-sync/social-listening-api.md](https://git.portal.younetmedia.com/YNM/product-ai-docs/-/blob/feature/dynamic-field-dev/EcomHeat/specs/07-dynamic-field/technical-specs/packages/dynamic-field-report-sync/social-listening-api.md)

# Technical Spec — social-listening-api · 07-F01 Dynamic Field on Product Management & Sync

| Thuộc tính | Giá trị |
|-----------|--------|
| Repo | `social-listening-api` |
| Initiative | `07-dynamic-field` |
| Feature ID | 07-F01 |
| FRD | Dynamic Field on Product Management & Sync |
| Technical spec folder | `packages/dynamic-field-report-sync` |
| Primary FRD / parent PRD | [07-F01](dynamic-field-ba-docs.md#frd-07-f01) · [PRD-07](dynamic-field-ba-docs.md#prd-07) |
| TDU | `dynamic-field-report-sync` · [overview.md](#dev-packages-dynamic-field-report-sync-overview) |
| Owner team | `application` |
| Child kind | `http_api` |
| Parent | [architecture.md](#dev-architecture) |
| Status | Draft |
| Date | 26/11/2026 |

> Stack: Feathers.js v4 · Node.js · Mongoose (MongoDB ECI) · RabbitMQ (`RabbitMQProvider`) · Redis (`app/redis-eca`)
>
> Repo conventions: `docs/index.md`, `.cursor/rules/architecture/code-organization.mdc`, `.cursor/rules/architecture/*`, `.cursor/rules/coding/*`
>
> Validation: `docs/validate-joi-schema-hook.md`
>
> **Artefacts triển khai** (trong repo SL-API, nếu có Spec Kit):
> plan · research · data-model · contracts · tasks · quickstart — đường dẫn [TBD - cần Dev xác nhận]

Khảo sát code: nhánh `development`, commit `302f4593d` (16/11/2026).

---

## Table of contents

- [1. Scope](#1-scope)
- [2. Module layout](#2-module-layout)
- [3. Cross-cutting concerns](#3-cross-cutting-concerns)
- [4. Capabilities](#4-capabilities)
- [5. Errors & contracts](#5-errors--contracts)
- [6. Verification](#6-verification)
- [7. Open questions](#7-open-questions)

---

## 1. Scope

### 1.1 IN

- Service có sẵn `eca/report-synchronization` (MongoDB ECI):
  - Nhận và lưu Sync Mode mới `Sync Only Segmentation` (BR-22, D1).
  - Mode mới gửi `fields` = danh sách dynamic field (BR-23, D2).
  - Áp lock plan như `Sync All Fields` cho mode mới (BR-24, D3); ghi log lý do skip = lock (EC-12, §4.2).
  - `Sync All Fields` gửi `MAPPING_FIELDS` + danh sách dynamic field (BR-27).
  - Lọc danh sách: giữ nhánh `all_fields` của `filter-parser.js`, thêm nhánh mode mới (BR-26 — lệch FRD, BA đã chấp nhận; §4.3).
- Helper đọc danh sách tên Solr field của dynamic field — gọi 1 lần mỗi request.
- Namespace Feathers: `eca/`.

### 1.2 OUT

- Consumer ghi PIW / PIM — `ynm-eca` ([ynm-eca.md](#dev-packages-dynamic-field-report-sync-ynm-eca)).
- Callback `synced` + rebuild Industry–Brand relationship — `ynm-ecomheat` `services/api`, không đổi (D4).
- UI popup, cột, bộ lọc — `eca-tool` ([eca-tool.md](#dev-packages-dynamic-field-report-sync-eca-tool)).
- Bảng định nghĩa dynamic field, migration, schema Solr — TDU `dynamic-field-foundation`.
- Kiểm `form_data.sync_mode`, chặn tên field sai trước khi gửi — không làm (Chốt BA 30/11/2026: giữ hành vi cũ — xem [_code-vs-business-gaps.md](#dev-code-vs-business-gaps) mục C1, C3).
- Preview PI trong popup (`eca/report-synchronization/preview-product-item`) — không đổi; preview đọc industry, không phụ thuộc mode.

### 1.3 Deliverables cho Dev

- Không thêm endpoint. Sửa `constants.js`, `send-synchronization.js`, thêm 1 nhánh trong `filter-parser.js` + thêm 1 helper.
- Hook chain giữ nguyên: `before.create` kiểm queue → lưu → `after.create` gửi message.
- Store: MongoDB ECI (request), Redis (theo dõi hoàn tất), RabbitMQ (message), nguồn định nghĩa dynamic field (đọc).

---

## 2. Module layout

### 2.1 Cấu trúc thư mục (phần chạm)

```text
src/
├── models/eca/report-synchronizations.model.js        # không đổi schema — sync_mode: String
├── constants/eci/index.js                             # REPORT_SYNCHRONIZATION_STATUS — không đổi
└── services/eca/report-synchronization/
    └── hooks/
        ├── constants.js                               # SYNC_MODE thêm giá trị mới
        ├── send-synchronization.js                    # fields theo mode, appliesIndustryLock, gọi helper
        └── filter-parser.js                           # thêm nhánh mode mới, giữ nhánh all_fields (chốt B6) — §4.3
```

Helper đọc danh sách dynamic field: đặt ở `src/helpers/eca/dynamic-field/` nếu ≥ 2 service dùng (report sync + product management); ngược lại đặt trong service. Tên file, service nguồn: [TBD - cần Dev xác nhận] — phụ thuộc bảng định nghĩa ở `dynamic-field-foundation`.

### 2.2 Endpoint / service registry

| Path | Method(s) | Ref (FRD/US) | Type | Ghi chú |
|------|-----------|--------------|------|---------|
| `eca/report-synchronization` | `POST` | BR-22 → BR-25, BR-27 · US-06, US-09-AC-01 → AC-03 | Reuse (Mongo) | Body có `form_data.sync_mode`. Không đổi shape |
| `eca/report-synchronization` | `GET` find | BR-26 · US-06-AC-08, AC-09 | Reuse (Mongo) | Query `form_data[sync_mode]=<mode>` |

### 2.3 Tách file spec con

Không tách — thay đổi gói trong 3 file của một service + helper.

---

## 3. Cross-cutting concerns

### 3.1 Authentication & authorization

| Thành phần | File / vị trí | Behaviour |
|------------|--------------|-----------|
| Global `authorize()` | `app.hooks.js` | Không đổi — quyền tạo sync request giữ như hiện tại (BR-25) |
| Lọc PI theo quyền dữ liệu | `send-synchronization.js` → `eca/restricted-product-item-filters` (`page_access: 'management'`) | Không đổi — áp cho cả 3 mode |

### 3.2 Data stores

| Store | Dùng cho | Connection / accessor | Ghi chú |
|-------|----------|------------------------|---------|
| MongoDB ECI | `report_synchronizations` — request, `form_data.sync_mode`, `locked_industry_ids`, `status` | `src/models/eca/report-synchronizations.model.js` | Không đổi schema. Request cũ không có `sync_mode` = `Sync All Fields` |
| MySQL | Bảng `industry` (`lock_sync`) qua service `eca/industries` | Feathers service | Đọc — không đổi |
| Nguồn định nghĩa dynamic field | Danh sách field đang mở + tên Solr field | [TBD - cần Dev xác nhận] — `dynamic-field-foundation` | Đọc 1 lần / request |
| Redis | Key `eca:report-sync:{id}:{hash}`, TTL 86.400 giây | `app/redis-eca` | Không đổi — chỉ dùng khi có phần lock đang mở cần sync |
| RabbitMQ | Queue `app.eci.trigger.report_synchronization` | `src/dispatcher/eca-rabbitmq/RabbitMQProvider.js` | Không đổi |

### 3.3 Validation / helpers / libraries

| Tên | Path | Dùng bởi |
|-----|------|----------|
| Helper danh sách dynamic field (mới) | [TBD - cần Dev xác nhận] — đề xuất `src/helpers/eca/dynamic-field/` | `send-synchronization.js` |

### 3.4 Constants & config

- `services/eca/report-synchronization/hooks/constants.js` — `SYNC_MODE` thêm giá trị mới (đề xuất `only_dynamic_fields` — [overview.md](#dev-packages-dynamic-field-report-sync-overview) §7 câu 1).
- Config `ecaIndustryLock.rollingBoundaryDay` — không đổi.

---

## 4. Capabilities

### 4.1 Sync Mode mới + danh sách field theo mode — BR-22, BR-23, BR-27

#### Mục tiêu

Mỗi mode gửi đúng danh sách field xuống consumer. Mode mới chỉ gửi dynamic field. `Sync All Fields` gửi thêm dynamic field.

#### Services & hooks

| Layer | Path | Vai trò |
|-------|------|---------|
| Constants | `hooks/constants.js` | `SYNC_MODE = { ALL_FIELDS, ONLY_LABELS, ONLY_DYNAMIC_FIELDS }` |
| Hook | `hooks/send-synchronization.js` (`after.create`) | Gọi helper 1 lần trước vòng chunk; chọn `fields` theo mode |

Hiện trạng: dòng 328 `const fields = sync_mode === SYNC_MODE.ONLY_LABELS ? ['labels'] : MAPPING_FIELDS;` nằm **trong** vòng lặp chunk. Đổi thành:

```js
// trước _.map(chunkedIncludeProductIds, …) — đọc 1 lần / request
const dynamicFieldNames = await getDynamicFieldSolrNames(app);

const fieldsByMode = {
  [SYNC_MODE.ALL_FIELDS]: [...MAPPING_FIELDS, ...dynamicFieldNames],   // BR-27
  [SYNC_MODE.ONLY_LABELS]: ['labels'],
  [SYNC_MODE.ONLY_DYNAMIC_FIELDS]: dynamicFieldNames                 // BR-23 (D2)
};
const fields = fieldsByMode[sync_mode] || fieldsByMode[SYNC_MODE.ALL_FIELDS];
```

- `sync_mode` thiếu (request tạo từ FE cũ) → `ALL_FIELDS`, như hiện tại.
- Tên trong `dynamicFieldNames`: tên Solr field cụ thể, không chứa `-`, cùng tên trên PI và PIW / PIM ([overview.md](#dev-packages-dynamic-field-report-sync-overview) §6.2a).

#### Data flow (intent)

```text
POST → checkHealthQueueRabbit → Mongo insert
     → after.create sendSynchronization
        → đọc industry lock → đọc danh sách dynamic field (1 lần)
        → chia chunk 200 PI → lọc quyền → build message (fields theo mode + lock plan)
        → (Redis key nếu có phần lock đang mở) → sendToQueue
```

| Bước | Store | Read/Write | Intent |
|------|-------|------------|--------|
| 1 | MySQL `industry` | Read | `lock_sync = true` → `locked_industry_ids`, ghi lại vào request |
| 2 | Nguồn định nghĩa dynamic field | Read | Danh sách tên Solr field đang mở |
| 3 | Solr `product_items` (qua `restricted-product-item-filters`) | Read | Dựng filter theo quyền cho từng chunk |
| 4 | Redis | Write | Key theo dõi hoàn tất — chỉ khi `hasLockedRangeToSync` |
| 5 | RabbitMQ | Write | Message `{ filters, fields, weekFrom/To, monthFrom/To, lookupFilters?, processId?, hash? }` |

#### API sketch

- **Input:** `form_data.sync_mode` ∈ `all_fields` · `only_labels` · giá trị mới. Các field khác không đổi.
- **Output:** document request như hiện tại.
- **Side effects:** message vào queue `app.eci.trigger.report_synchronization`.

#### Map BR → implementation

| BR (FRD) | Nơi implement |
|----------|----------------|
| BR-22 | `hooks/constants.js` — giá trị mới; lưu nguyên `form_data.sync_mode` |
| BR-23 | `send-synchronization.js` — `fields` = `dynamicFieldNames`. Chỉ ghi record đã có, value trống → `null`: consumer `ynm-eca`, không đổi |
| BR-27 | `send-synchronization.js` — `MAPPING_FIELDS` + `dynamicFieldNames` |

### 4.2 Cổng lock cho mode mới — BR-24 (D3)

#### Mục tiêu

Mode mới đi qua cổng lock giống hệt `Sync All Fields`.

#### Services & hooks

| Layer | Path | Vai trò |
|-------|------|---------|
| Hook | `hooks/send-synchronization.js` — `buildIndustryLockPlan` dòng 159 | Đổi điều kiện `appliesIndustryLock` |

Hiện trạng: `const appliesIndustryLock = sync_mode === SYNC_MODE.ALL_FIELDS && !!lockedIndustryIds.length;`

Đổi thành:

```js
const LOCKED_SYNC_MODES = [SYNC_MODE.ALL_FIELDS, SYNC_MODE.ONLY_DYNAMIC_FIELDS];
const appliesIndustryLock = LOCKED_SYNC_MODES.includes(sync_mode) && !!lockedIndustryIds.length;
```

Phần còn lại không đổi: rolling boundary, tách message locked / unlocked, `lookupFilters`, Redis tracking.

#### Log lý do skip = lock — EC-12, US-06-AC-06 (chốt 07/12/2026)

Code hiện tại chưa có log này. Thêm ở `sendSynchronization`, ngay sau khi gọi `buildIndustryLockPlan`, trước khi chia chunk — tối đa **1 dòng / request**:

```js
Log.info('sendSynchronization - skip reason = lock', {
  reason: 'lock',
  process_id: _id.toString(),
  sync_mode,
  locked_industry_ids: lockedIndustryIds,
  requested: { weekFrom, weekTo, monthFrom, monthTo },
  synced_for_locked: hasLockedRangeToSync ? { week: weekAllowedRange, month: monthAllowedRange } : null
});
```

- **Ghi khi:** `appliesIndustryLock` và lock cắt bớt period của industry lock. Tức là `hasLockedRangeToSync = false` (bỏ toàn bộ), hoặc `weekAllowedRange.from ≠ weekFrom`, hoặc `monthAllowedRange.from ≠ monthFrom`.
- **Không ghi khi:** không industry nào lock, `Sync Only Labels`, hoặc toàn bộ period yêu cầu còn mở.
- `synced_for_locked = null`: mọi record của industry lock trong request bị SKIP.
- Log nêu **industry và period bị cổng lock loại**, không liệt kê từng record: SL-API chặn bằng filter nên không đọc record PIW / PIM.
- Áp cho cả `Sync All Fields` vì dùng chung lock plan (02-F01 EC-01).

#### Map BR → implementation

| BR (FRD) | Nơi implement |
|----------|----------------|
| BR-24 | `buildIndustryLockPlan` — `LOCKED_SYNC_MODES` |
| BR-24 snapshot lock lúc tạo request | Có sẵn — `locked_industry_ids` đọc trong `after.create` |
| EC-12 toàn bộ record bị SKIP | Có sẵn: message unlocked không trả record; request vẫn `synced`. **Thêm:** log lý do skip = lock |

### 4.3 Lọc danh sách theo Sync Mode — BR-26 (giữ nhánh `all_fields`)

Chốt BA 30/11/2026: giữ hành vi cũ — xem [_code-vs-business-gaps.md](#dev-code-vs-business-gaps) mục B6.

| Layer | Path | Vai trò |
|-------|------|---------|
| Hook | `hooks/filter-parser.js` — `buildSyncModeFilter` (dòng 14–24) | Giữ nhánh `all_fields` và `only_labels`; **thêm 1 nhánh** cho mode mới |

Hành vi khi giữ nguyên:

| Giá trị lọc | Mongo filter hiện tại | Kết quả với mode mới |
|---|---|---|
| `all_fields` | `$or: [{ sync_mode: { $exists: false } }, { sync_mode: { $ne: 'only_labels' } }]` | Trả cả request `Sync All Fields` **và** request mode mới — **lệch BR-26, BA đã chấp nhận** |
| `only_labels` | `sync_mode = 'only_labels'` | Đúng |
| Giá trị mới | Hiện rơi vào `return {}` — **không lọc**, trả mọi request. Thêm nhánh `{ 'form_data.sync_mode': <giá trị mới> }` | Chỉ request mode mới |
| Rỗng | Không lọc | — |

Request cũ không có `sync_mode` vẫn thuộc `Sync All Fields` (US-06-AC-09).

Nhánh mới là thay đổi tối thiểu: không thêm thì chọn `Sync Only Segmentation` ở bộ lọc trả **mọi** request.

### 4.4 Kiểm `sync_mode` khi tạo request — không làm

Chốt BA 30/11/2026: giữ hành vi cũ — xem [_code-vs-business-gaps.md](#dev-code-vs-business-gaps) mục C3. SL-API giữ hành vi hiện tại: không kiểm `form_data.sync_mode`. Giá trị lạ đi nhánh `MAPPING_FIELDS` và **không** áp cổng lock. FE chỉ gửi 1 trong 3 giá trị; rủi ro còn ở người gọi API trực tiếp.

---

## 5. Errors & contracts

| HTTP | appCode | Điều kiện | Ref |
|------|---------|-----------|-----|
| Như hiện tại | — | Queue RabbitMQ không sống (`checkHealthQueueRabbit`) | Không đổi |

- FE map lỗi qua `appCode`, không parse message.
- Contract message queue (không đổi shape): `{ filters: string[], fields: string[], weekFrom?, weekTo?, monthFrom?, monthTo?, lookupFilters?: string[], processId?, hash? }`. Mỗi phần tử `fields` là `from` hoặc `from-to`.

---

## 6. Verification

| Loại | Mô tả |
|------|--------|
| Unit test | Repo chưa có test cho `send-synchronization` / `filter-parser` (thư mục `test/services/eca/report-synchronization/` chỉ test đăng ký service). Thêm: (1) `buildSyncModeFilter` với giá trị mode mới (không đổi nhánh `all_fields`); (2) `buildIndustryLockPlan` áp lock cho mode mới, không áp cho `only_labels`; (3) `fields` theo mode — mock helper trả 4 field go-live; (4) helper gọi 1 lần với request 1.000 PI (5 chunk); (5) log lock: period đã chốt toàn bộ → 1 dòng, `synced_for_locked = null`; period vắt qua mốc chốt → 1 dòng có khoảng còn sync; period còn mở toàn bộ / không industry lock / `only_labels` → 0 dòng; request 1.000 PI (5 chunk) → vẫn 1 dòng |
| Integration (staging) | Tạo request 3 mode với cùng 1 PI có record PIW / PIM ở period mở và đã chốt, industry lock / không lock. Kiểm message trên queue: `fields`, `lookupFilters`, số message. Kiểm log SL-API có `reason = lock` theo `process_id` (US-06-AC-06). Kiểm record sau `synced` theo US-06-AC-02 → AC-06, US-09-AC-01 → AC-03 |
| Regression | `Sync All Fields` vẫn ghi mapping + `labels`; `Sync Only Labels` không áp lock, `fields = ['labels']`; mặc định vẫn `all_fields` |

---

## 7. Open questions

| # | Câu hỏi | Owner | Status |
|---|---------|-------|--------|
| 1 | Tên giá trị mode mới — khuyến nghị `only_dynamic_fields` ([overview.md](#dev-packages-dynamic-field-report-sync-overview) §7) | Dev | Open |
| 2 | Service / bảng nguồn định nghĩa dynamic field + vị trí helper | Dev | Open — chờ `dynamic-field-foundation` |
| 3 | Thêm kiểm `sync_mode` (§4.4) | Dev | Closed — không làm (Chốt BA 30/11/2026: giữ hành vi cũ — xem [_code-vs-business-gaps.md](#dev-code-vs-business-gaps) mục C3) |

---

<a id="dev-packages-dynamic-field-report-sync-eca-tool"></a>

# Phần 12 — TDU dynamic-field-report-sync — eca-tool

> Nguồn: [packages/dynamic-field-report-sync/eca-tool.md](https://git.portal.younetmedia.com/YNM/product-ai-docs/-/blob/feature/dynamic-field-dev/EcomHeat/specs/07-dynamic-field/technical-specs/packages/dynamic-field-report-sync/eca-tool.md)

# Tech Spec — FE / UI · eca-tool · TDU dynamic-field-report-sync

| Thuộc tính | Giá trị |
|-----------|--------|
| Repo | `eca-tool` |
| Child kind | `fe_ui` |
| Owner team | `application` |
| Initiative | `07-dynamic-field` |
| TDU | `dynamic-field-report-sync` |
| Technical spec folder | `packages/dynamic-field-report-sync` |
| Feature / FRD cover | 07-F01 Dynamic Field on Product Management & Sync |
| Primary FRD / parent PRD | [07-F01](dynamic-field-ba-docs.md#frd-07-f01) · [PRD-07](dynamic-field-ba-docs.md#prd-07) |
| Parent | [architecture.md](#dev-architecture) |
| Status | Draft |
| Date | 07/12/2026 |

> Stack: React 16.13 · Webpack 4 · Formik 1.5 + Yup 0.32 · react-intl 2.7 · Redux 4 · antd 5
>
> Chi tiết UI architecture sâu (US → flow → component): có thể bổ sung bằng
> skill `yn-dev-ui-architecture` cùng package path.

Khảo sát code: nhánh `development`, commit `8411b1a6c` (27/10/2026). Module: `app/modules/report-synchronization/`.

---

## Core (bắt buộc)

### C1. Scope IN / OUT

- **IN:**
  - Popup `Create Sync Request`: radio `Sync Mode` thứ 3 `Sync Only Segmentation`; `sync.modeNote` dưới `Sync All Fields` **và** mode mới, di chuột hiện `sync.modeNoteTip` (BR-22, BR-24, US-06-AC-01).
  - Tooltip `ⓘ` cạnh **từng** mode, bỏ `ⓘ` chung cạnh tiêu đề `Sync Mode` (FRD 1.6). Tooltip `Sync Only Segmentation` liệt kê mọi segmentation đang mở: nạp `GET /eca/dynamic-fields` — chỗ dùng thứ 5 của BR-04. Nạp lỗi → chữ `Segmentation` (EC-08 `[Sync]`). Cover BR-04, BR-22, US-06-AC-11, US-08-AC-01, US-08-AC-03, US-01-AC-08.
  - Danh sách sync request: cột `Sync Mode` ngay sau `Title`, hiện tag màu (BR-26, US-06-AC-09).
  - Panel `Filter By`: `Sync Mode` có 3 lựa chọn (BR-26, US-06-AC-08).
- **OUT:**
  - `Select Data Set`, trần Product ID (5.000, super system admin 10.000), quyền tạo request — không đổi (BR-25). Trần 5.000 khớp FRD 1.4; trần 10.000 của super system admin giữ theo code — xem [_code-vs-business-gaps.md](#dev-code-vs-business-gaps) mục A1.
  - Logic gửi message, cổng lock — SL-API ([social-listening-api.md](#dev-packages-dynamic-field-report-sync-social-listening-api)).
  - Màn Product Management — TDU `dynamic-field-product-management`.

### C2. Inputs / Outputs

| Direction | Contract | Ghi chú |
|-----------|----------|---------|
| API consume | `POST /eca/report-synchronization` — body `{ title, description, form_data: { sync_mode, ... } }` | `ReportSynchronizationService` (`app/services/ReportSynchronizationService.js`). Chỉ thêm giá trị `sync_mode` mới |
| API consume | `GET /eca/report-synchronization?form_data[sync_mode]=<mode>` | Bộ lọc danh sách — container `containers/index.js` dòng 111–122 đã đưa `sync_mode` vào `form_data` |
| API consume | `GET /eca/dynamic-fields` → `[{ id, name, code, type, solr_field, created_at }]`, đã sort theo thứ tự tạo | Mới — chỉ dùng `name` cho tooltip `Sync Only Segmentation`. Contract + quyền: [../dynamic-field-product-management/social-listening-api.md](#dev-packages-dynamic-field-product-management-social-listening-api) §3.1, §4.1 |
| User action → side effect | Bấm `Sync` → tạo request → SL-API gửi message | Không đổi |

### C3. Flow chính (user)

```mermaid
flowchart LR
  LIST["Danh sách sync request"] --> OPEN["Mở Create Sync Request"]
  OPEN -.->|"song song, không chặn"| FIELDS["GET /eca/dynamic-fields → tooltip Sync Only Segmentation"]
  OPEN --> MODE["Chọn Sync Mode (3 radio)"]
  MODE --> PI["Nhập Product ID + Sync Period"]
  PI --> SUBMIT["Bấm Sync → POST"]
  SUBMIT --> BACK["Danh sách: cột Sync Mode + Status"]
  LIST --> FILTER["Filter By → Sync Mode"]
```

### C4. Data / schema impact

| Store (client) | Object | Change |
|----------------|--------|--------|
| Formik state | `sync_mode` = option object `{ label, value }` | Thêm option thứ 3; mặc định vẫn `SYNC_MODE_OPTIONS[0]` (`all_fields`) |
| State popup (ngoài Formik) | Danh sách tên field cho tooltip + trạng thái `loading` / `error` | Mới — không gửi lên server |
| Server (qua API) | `form_data.sync_mode` | Giá trị mới — xem [social-listening-api.md](#dev-packages-dynamic-field-report-sync-social-listening-api) §4.1 |

### C5. NFR + failure / retry

| Hạng mục | Mục tiêu | UI khi lỗi |
|----------|----------|------------|
| Perceived latency | Không đổi so với popup hiện tại — thêm 1 radio, 1 cột và 1 `GET /eca/dynamic-fields` chạy song song. Lời gọi này **không** chặn mở popup hay bấm `Sync` | — |
| Empty / error / loading | Tạo request: không đổi. Tooltip `Sync Only Segmentation`: lỗi / timeout nạp field → fallback (EC-08 `[Sync]`) | Tooltip hiện `sync.modeTipTitle` rồi chữ `Segmentation` thay danh sách. Tạo request vẫn bình thường. Không toast, không tự thử lại — lần mở popup sau nạp lại. Đang nạp: đề xuất hiện fallback tới khi nạp xong. SL-API không kiểm `sync_mode` (mục C3) — FE luôn gửi 1 trong 3 giá trị |
| Permission denied | `canCreate()` (`eca/report-synchronization`, `create`) — không đổi. `GET /eca/dynamic-fields` nhận cùng quyền này (§E5), nên user mở được popup thì nạp được field. Vẫn `403` → xử lý như lỗi (fallback) | — |

### C6. FRD / BR / US cover

| ID | File tech cover | Ghi chú |
|----|-----------------|--------|
| BR-22 · US-06-AC-01 | this file — E2 popup | Radio thứ 3, mặc định `Sync All Fields`; `ⓘ` cạnh từng mode, không còn `ⓘ` chung |
| BR-04 · BR-22 · US-06-AC-11 | this file — E2 tooltip, E3 | Tooltip từng mode; `Sync Only Segmentation` = danh sách field nạp từ `GET /eca/dynamic-fields` (chỗ thứ 5 của BR-04) |
| US-08-AC-01, US-08-AC-03 (phần tooltip) | this file — E3 | Nạp field mỗi lần mở popup → field mới mở hiện, field đã xóa biến mất, không cần release |
| EC-08 `[Sync]` · US-01-AC-08 (dòng popup `Create Sync Request`) | this file — C5, E2 tooltip | Fallback chữ `Segmentation`, tạo request vẫn chạy |
| BR-24 (UI) · US-06-AC-01 | this file — E2 popup | `sync.modeNote` dưới 2 mode áp lock, không dưới `Sync Only Labels`; di chuột hiện `sync.modeNoteTip` |
| BR-26 · US-06-AC-08, AC-09 | this file — E2 danh sách | Cột ngay sau `Title`, tag màu; bộ lọc 3 lựa chọn. **Lệch FRD — BA đã chấp nhận** (mục B6): lọc `Sync All Fields` trả cả request mode mới |
| BR-25 · US-06-AC-07 | — | Không đổi. Trần 5.000 khớp FRD 1.4 (mục A1); super system admin 10.000 giữ theo code, FRD không cần nêu (chốt 07/12/2026) |

### C7. Open questions

| # | Câu hỏi | Owner | Status |
|---|---------|-------|--------|
| 1 | Giá trị mode mới — phải trùng SL-API (khuyến nghị `only_dynamic_fields`) | Dev | Open |
| 2 | `SYNC_MODE` khai **2 lần** (`modules/report-synchronization/constant.js` và `components/Form/ReportSynchronization/constants.js`). Phương án: A. gộp về `constant.js`, form import lại; B. sửa cả 2 nơi. **Khuyến nghị A** — tránh lệch giá trị lần sau | Dev | Open |
| 3 | Trần Product ID: FE đang cho 5.000 (super system admin 10.000), FRD BR-25 ghi 1.000 (tới FRD 1.3) | BA | Closed — giữ FE (Chốt BA 30/11/2026: giữ hành vi cũ — xem [_code-vs-business-gaps.md](#dev-code-vs-business-gaps) mục A1); FRD 1.4 đã sửa BR-25 thành 5.000 |

---

## Extension — FE / UI

### E1. Screens / surfaces

| Screen / block | Route / entry | US liên quan |
|----------------|---------------|--------------|
| Danh sách sync request + panel `Filter By` | Module `report-synchronization` (`routes.js`) — `containers/index.js` | US-06-AC-08, AC-09 |
| Popup `Create Sync Request` | Nút tạo trên danh sách — `components/Form/ReportSynchronization/index.js` | US-06-AC-01, AC-07 |

### E2. Components — reuse vs new

| Type | Reuse | Create new | Why |
|------|-------|------------|-----|
| Hằng số mode | `SYNC_MODE`, `SYNC_MODE_OPTIONS` (2 file — C7 câu 2) | — | Thêm `ONLY_DYNAMIC_FIELDS` + option `{ label: 'Sync Only Segmentation', value }` |
| Radio `Sync Mode` | `index.js` dòng 595–633 — map `SYNC_MODE_OPTIONS` | — | Option thứ 3 tự hiện. Đổi điều kiện ghi chú dòng 624: `item.value === SYNC_MODE.ALL_FIELDS` → thuộc `[ALL_FIELDS, ONLY_DYNAMIC_FIELDS]`. Chuỗi giữ `messages.lockIndustryWarning` = `(Apply Restricted Industries)` (= `sync.modeNote`) |
| Tooltip `ⓘ` cạnh tiêu đề `Sync Mode` | `IconTooltip` + `messages.syncModeTooltip` | — | **Bỏ** (FRD 1.6, S8) — nội dung chuyển vào tooltip từng mode |
| Tooltip `ⓘ` cạnh từng mode | `IconTooltip` (`isHtml`) đặt cạnh nhãn radio trong vòng map `SYNC_MODE_OPTIONS` (dòng 595–633) | Map `mode → tooltip` (vd thêm `tooltipKey` vào option) | Dòng đầu `sync.modeTipTitle`, các dòng sau mỗi field một dòng (FRD S5.2):<br>`all_fields` → `sync.modeAllTip` (chuỗi tĩnh, giữ EN cả bản VN)<br>`only_labels` → `sync.modeLabelsTip` (tĩnh, giữ EN)<br>`only_dynamic_fields` → `sync.modeDynamicTip` = `[FIELDS]`: `name` các field theo thứ tự API trả, nối bằng `<br>`; escape `name` trước khi đưa vào `isHtml`. Lỗi / đang nạp → chữ `Segmentation` |
| Tooltip ghi chú lock | `messages.lockIndustryWarning` (dòng 624) | Bọc ghi chú bằng `Tooltip` | Di chuột vào `(Apply Restricted Industries)` hiện `sync.modeNoteTip` — áp cả dưới `Sync All Fields` (đổi UI của 02-F01) lẫn mode mới (BR-24) |
| Cột `Sync Mode` | Khối cột đang **comment** ở `containers/index.js` dòng 430–440 | Component tag mode (vd `SyncModeTag`) — hoặc mở rộng `HighlightTag` | Bật lại cột, chuyển ngay sau cột `title` (dòng ~354). Hiện tag màu: `Sync All Fields` xám · `Sync Only Labels` cyan · `Sync Only Segmentation` tím (FRD S5.3). Thiếu `sync_mode` → `Sync All Fields` |
| Bộ lọc `Sync Mode` | Khai báo search `name: 'sync_mode'` dòng 187–197 (`options: SYNC_MODE_OPTIONS`) | — | Option thứ 3 tự hiện khi thêm vào `SYNC_MODE_OPTIONS` |

### E3. State & data fetching

| State | Where | Fetch / mutate when |
|-------|-------|---------------------|
| `sync_mode` (form) | Formik — init dòng 969 `SYNC_MODE_OPTIONS[0]` | Đổi radio → `setFieldValue('sync_mode', item)` + `setPreview(false)` (có sẵn) |
| `sync_mode` khi xem lại request | `containers/index.js` dòng 73 — tìm option theo value, thiếu → option đầu | Mở request có sẵn. Option thứ 3 phải có trong `SYNC_MODE_OPTIONS` để hiện đúng |
| Bộ lọc danh sách | YnmCrud search → `form_data[sync_mode]` | Áp bộ lọc |
| Danh sách field cho tooltip | State cục bộ của popup `Create Sync Request` | Gọi `GET /eca/dynamic-fields` **mỗi lần mở popup**, 1 lần. Không cache qua các lần mở, nên field mới / field xóa hiện từ lần mở kế tiếp (US-08-AC-01, AC-03). Không gọi lại khi đổi radio. Lỗi → `error`, giữ fallback tới lần mở sau |

### E4. API client binding

| UI action | API (method path) | Child API spec |
|-----------|-------------------|----------------|
| Bấm `Sync` | `POST /eca/report-synchronization` — `form_data.sync_mode = sync_mode.value` (dòng 507) | [social-listening-api.md](#dev-packages-dynamic-field-report-sync-social-listening-api) §4.1 |
| Áp bộ lọc `Sync Mode` | `GET /eca/report-synchronization` — `form_data[sync_mode]` | [social-listening-api.md](#dev-packages-dynamic-field-report-sync-social-listening-api) §4.3 |
| Mở popup `Create Sync Request` | `GET /eca/dynamic-fields` (service mới, hoặc tái dùng client của màn Product Management) | [../dynamic-field-product-management/social-listening-api.md](#dev-packages-dynamic-field-product-management-social-listening-api) §4.1 |

### E5. Permission / role

| Action | Role / permission | Ghi chú |
|--------|-------------------|---------|
| Xem danh sách | `eca/report-synchronization` · `read-any` (`canAccess`) | Không đổi |
| Tạo request (cả 3 mode) | `eca/report-synchronization` · `create` (`canCreate`) | Không đổi — không thêm quyền riêng cho mode mới (BR-25) |
| Xem tooltip `ⓘ` từng mode (gồm danh sách field của `Sync Only Segmentation`) | `eca/report-synchronization` · `create` — cùng quyền thấy popup và tooltip `Sync All Fields` | Server: hook `authorize-dynamic-field-permission` — `GET /eca/dynamic-fields` nhận `eca/product-item` · `read-any` **hoặc** `eca/report-synchronization` · `create` ([../dynamic-field-product-management/social-listening-api.md](#dev-packages-dynamic-field-product-management-social-listening-api) §3.1). User Report Sync không cần quyền Product Management. Không thêm quyền nghiệp vụ mới |

### E6. Verification

| Việc | Cách |
|------|------|
| Smoke popup | Mở popup: 3 radio, mặc định `Sync All Fields`; ghi chú đỏ dưới radio 1 và 3, không dưới radio 2, di chuột hiện `sync.modeNoteTip`; `ⓘ` cạnh từng mode, không còn `ⓘ` cạnh tiêu đề (US-06-AC-01) |
| Tooltip từng mode | Di chuột từng `ⓘ`: `sync.modeTipTitle` + `sync.modeAllTip` / `sync.modeLabelsTip` / tên 4 field go-live mỗi tên một dòng theo thứ tự tạo (US-06-AC-11) |
| Quyền tooltip | Account chỉ có `eca/report-synchronization` · `create`, **không** có `Can view product item management`: tooltip `Sync Only Segmentation` vẫn liệt kê đủ field |
| Vòng đời field | Tạo field qua API nội bộ → mở lại popup: field mới đứng cuối tooltip. Xóa field 0 value → mở lại popup: field biến mất (US-08-AC-01, AC-03) |
| Lỗi nạp field | Giả lỗi / timeout `GET /eca/dynamic-fields`: tooltip hiện `sync.modeTipTitle` + `Segmentation`; tạo request mode bất kỳ vẫn thành công (EC-08, US-01-AC-08 dòng popup) |
| Smoke danh sách | Có request 3 mode + request cũ không có `sync_mode`: cột `Sync Mode` sau `Title`, tag đúng màu; request cũ hiện `Sync All Fields` (US-06-AC-09) |
| Bộ lọc | Lọc `Sync Only Labels` và mode mới chỉ trả đúng mode — cần SL-API §4.3 đã deploy. Lọc `Sync All Fields` trả cả request mode mới: hành vi đã chấp nhận (mục B6), QC không mở bug (US-06-AC-08) |
| Regression | Tạo request `Sync All Fields` / `Sync Only Labels` như cũ; xem lại request cũ hiện đúng mode; ghi chú lock 02-F01 dưới `Sync All Fields` vẫn hiện, có thêm tooltip |

---

<a id="dev-packages-dynamic-field-report-sync-ynm-eca"></a>

# Phần 13 — TDU dynamic-field-report-sync — ynm-eca

> Nguồn: [packages/dynamic-field-report-sync/ynm-eca.md](https://git.portal.younetmedia.com/YNM/product-ai-docs/-/blob/feature/dynamic-field-dev/EcomHeat/specs/07-dynamic-field/technical-specs/packages/dynamic-field-report-sync/ynm-eca.md)

# Technical Spec — ynm-eca · 07-F01 Dynamic Field on Product Management & Sync

| Thuộc tính | Giá trị |
|-----------|--------|
| Repo | `ynm-eca` |
| Initiative | `07-dynamic-field` |
| Feature ID | 07-F01 |
| FRD | Dynamic Field on Product Management & Sync |
| Technical spec folder | `packages/dynamic-field-report-sync` |
| Primary FRD / parent PRD | [07-F01](dynamic-field-ba-docs.md#frd-07-f01) · [PRD-07](dynamic-field-ba-docs.md#prd-07) |
| TDU | `dynamic-field-report-sync` · [overview.md](#dev-packages-dynamic-field-report-sync-overview) |
| Owner team | `application` |
| Child kind | `general` |
| Parent | [architecture.md](#dev-architecture) |
| Status | Draft |
| Date | 26/11/2026 |

> Stack: NestJS · RabbitMQ · Solr · Lerna monorepo — service `services/k8s-job-trigger` (`@ynm/eca-k8s-job-trigger-service`, version `2.5.6-a.31`) · thư viện `@ynm/eca-database-service-client`, `@ynm/job-trigger-service-core`
>
> Conventions: repo không có rules / AGENTS; `docs/` chỉ có `mobile-price-override.md`. Theo cấu trúc service hiện có.

Khảo sát code: nhánh `development`, commit `e61b9047f` (19/11/2026).

**Kết luận:** dự kiến **không sửa code**. Consumer ghi theo danh sách `fields` của message, không phụ thuộc Sync Mode. Việc của repo này là **verify** (§6) sau khi SL-API và `solr-schemas` đã deploy.

**Phân ranh giới:**

| Own trong repo này | Nằm repo khác |
|---------------------------|----------------------|
| Consumer `ReportSynchronizationConsumer`: đọc PI, ghi PIW / PIM, gọi callback `synced` | Chọn `fields` theo mode, cổng lock, Redis key — [social-listening-api.md](#dev-packages-dynamic-field-report-sync-social-listening-api) |
| Repo Solr PIW / PIM (`libs/database-service-client`) — atomic update `set` | Schema Solr field dynamic — `solr-schemas` (TDU `dynamic-field-foundation`) |
| | Callback `PUT report-synchronizations/:id`, rebuild Industry–Brand — `ynm-ecomheat` `services/api` |

---

## Table of contents

- [1. Scope](#1-scope)
- [2. Component map](#2-component-map)
- [3. Cross-cutting concerns](#3-cross-cutting-concerns)
- [4. Work items](#4-work-items)
- [5. Deployment & config](#5-deployment--config)
- [6. Verification & ops](#6-verification--ops)
- [7. Open questions](#7-open-questions)

---

## 1. Scope

### 1.1 IN

- Xác nhận consumer ghi đúng value dynamic field cho mode `Sync Only Segmentation` (BR-23) và `Sync All Fields` (BR-27).
- Xác nhận value trống trên PI xóa value trên record (BR-23).
- Xác nhận PI chưa có record PIW / PIM bị SKIP, không tạo record (EC-11).
- Xác nhận 2 mode cùng ghi một record: last-write-wins, mode mới không đè mapping / `labels` (EC-13).
- Component chạm tới: `ReportSynchronizationConsumer`, `ProductItemWeeklyService`, `ProductItemMonthlyService`, `ProductItemService` (§2).

### 1.2 OUT

- Job tính WS/MS (`jobs/ws-ms-calculate-pi-histories`) — TDU `dynamic-field-wsms-snapshot`.
- Sync industry (Data Team) — TDU `dynamic-field-wsms-snapshot` §6.
- `jobs/update-brand-cate-to-ws` / `-ms`, `jobs/pim-clickhouse-sync` — không thuộc gói này.
- Đổi cách xử lý lỗi của consumer (giới hạn số lần thử lại, trạng thái `Failed`, bỏ qua tên field sai) — không làm. Chốt BA 30/11/2026: giữ hành vi cũ — xem [_code-vs-business-gaps.md](#dev-code-vs-business-gaps) mục C1.

---

## 2. Component map

| Component | Path | Vai trò trong FRD | Runtime |
|-----------|------|---------------------------|---------|
| `ReportSynchronizationConsumer` | `services/k8s-job-trigger/src/consumers/report-synchronization.consumer.ts` | Consume queue, copy `fields` từ PI sang PIW / PIM | Deployment (consumer RabbitMQ, không tạo pod k8s — `mapEnvs` trả rỗng) |
| `ReportSynchronizationConfig` | `services/k8s-job-trigger/src/configs/report-synchronization.config.ts` | `batchSize` 200 · `shardSize` 20 · `failedIdleTimeout` 10.000 ms (mặc định) | Config |
| `ProductItemWeeklyService` / `ProductItemMonthlyService` | `libs/database-service-client/src/solr/product-item-weekly.solr.ts` · `product-item-monthly.solr.ts` | `update()`: atomic update — mọi key trừ `id`, `shard` gửi dạng `{ set: val }`, commit ngay | Library |
| `ProductItemService` | `libs/database-service-client/src/solr/product-item.solr.ts` | `query()` đọc PI với `fields` cụ thể, cursor | Library |

### 2.1 Cấu trúc thư mục (phần chạm FRD)

```text
ynm-eca/
├── services/k8s-job-trigger/
│   ├── config.yml                                   # reportSynchronizationTrigger, applicationAPI.reportSynchronization
│   └── src/
│       ├── consumers/report-synchronization.consumer.ts
│       ├── configs/report-synchronization.config.ts
│       └── models/report-synchronization.message.ts
└── libs/database-service-client/src/solr/
    ├── product-item.solr.ts
    ├── product-item-weekly.solr.ts
    └── product-item-monthly.solr.ts
```

### 2.2 Entry & chạy local

| Component | Lệnh dev | Entry / env |
|-----------|----------|-------------|
| `k8s-job-trigger` | [TBD - cần Dev xác nhận] — theo script của package | `services/k8s-job-trigger/config.yml` — `reportSynchronizationTrigger.enable` đang `false` trong file mặc định; bật theo môi trường |

---

## 3. Cross-cutting concerns

### 3.1 Data access

| Component | Module / accessor | Store | Mục đích |
|-----------|-------------------|-------|----------|
| Consumer | `ProductItemService.query` | Solr `product_items` | Read — `id` + các field trong `fields` (phần `from` trước dấu `-`) |
| Consumer | `ProductItemWeeklyService.query` / `ProductItemMonthlyService.query` | Solr `product_item_weekly` / `product_item_monthly` | Read — `id`, `product_item_id`, `shard` của record đã có, áp `lookupFilters` |
| Consumer | `.update` | Solr PIW / PIM | Write — atomic `set` |

### 3.2 Messaging

| Field | Giá trị |
|-------|---------|
| Producer | `social-listening-api` (`send-synchronization.js`); `ynm-ecomheat` (`report-analyzer.worker.ts` — Analysis Report) |
| Consumer | `ReportSynchronizationConsumer` |
| Exchange / queue / topic | Queue `app.eci.trigger.report_synchronization` · exchange `eci.trigger_event` · routing key `app.eci.report_synchronization` · quorum · prefetch 1 |
| Payload | `ReportSynchronizationMessage` (`models/report-synchronization.message.ts`): `filters`, `fields`, `weekFrom/To`, `monthFrom/To`, `lookupFilters?`, `processId?`, `hash?`, `shards?` — **không đổi** |
| On failure | Lỗi trong vòng đọc / ghi → chờ `failedIdleTimeout` rồi chạy lại từ cursor đang dở, không giới hạn số lần. Exception ngoài vòng → `reject` message (requeue). **Giữ nguyên** (mục C1): một message lỗi vĩnh viễn (vd tên field sai) chặn queue vì prefetch 1 |

### 3.3 External side effects

| Loại | Component gọi | Ghi chú |
|------|---------------|---------|
| HTTP `PUT {host}/report-synchronizations/{processId}` body `{ status: 'synced', hash? }` | `release()` — chỉ message có `processId` | `ynm-ecomheat` `services/api`. Lỗi callback → không release message. Không đổi (D4) |

---

## 4. Work items

### 4.1 Verify copy dynamic field — BR-23, BR-27, EC-11, EC-13

| Thuộc tính | Giá trị |
|------------|---------|
| Component | `ReportSynchronizationConsumer` · `services/k8s-job-trigger/src/consumers/report-synchronization.consumer.ts` |
| Runtime | Deployment — consumer RabbitMQ |
| Trigger | Queue `app.eci.trigger.report_synchronization` |

#### Mục tiêu

Xác nhận consumer hiện tại đáp ứng BR-23, BR-27 khi `fields` chứa tên dynamic field. Không sửa code nếu 4 điều kiện dưới đúng.

#### Flow

```text
message → startSynchronizing: query PI (fields = ['id', ...from])
        → mỗi batch 200 PI: synchronize(week), synchronize(month)
           → dựng ID record {prefix}_{product_item_id} theo shard, 20 shard / lượt, + lookupFilters
           → query record đã có → buildSynchronizeDocs: doc[to] = PI[from] ?? null
           → update (atomic set)
        → hết cursor → release (callback nếu có processId)
```

#### Điều kiện "không sửa code"

| # | Điều kiện | Code hiện tại | Kết quả |
|---|---|---|---|
| 1 | Tên dynamic field không chứa `-` | `field.split('-')` tách `from-to` | Đạt nếu theo quy tắc tên ([overview.md](#dev-packages-dynamic-field-report-sync-overview) §6.2a) |
| 2 | Cùng tên trên PI và PIW / PIM | `toField` mặc định = `fromField` | Đạt nếu schema theo `dynamic-field-foundation` §7 |
| 3 | Value trống trên PI xóa value trên record | `item[fromField] ?? null` → `{ set: null }` | Solr atomic `set: null` xóa field — **cần chạy thử** (§6) |
| 4 | Không tạo record mới | Chỉ update record trả về từ query | Đạt (EC-11) |

EC-13: mode mới chỉ gửi dynamic field trong `fields`, nên không ghi mapping / `labels`. Hai lượt ghi cùng record: lượt commit sau thắng — hành vi hiện có.

#### Implementation

| Item | Giá trị |
|------|---------|
| Class / processor / handler | `ReportSynchronizationConsumer.buildSynchronizeDocs`, `.synchronize` |
| Entry | `messageHandler` |
| Idempotency | Ghi đè theo value PI lúc chạy — chạy lại cho cùng kết quả |

#### Inputs & outputs

| Nguồn | Đích | Intent |
|-------|------|--------|
| Solr `product_items` | Solr `product_item_weekly` / `product_item_monthly` | Copy field trong `fields`, gồm dynamic field |

#### Failure handling

| Lỗi | Hành vi |
|-----|---------|
| Transient (Solr / mạng) | Chờ 10 giây, chạy lại từ cursor — không đổi |
| Permanent | `reject` message — không đổi |

### 4.2 Phương án nếu điều kiện 1–3 không đạt

| Phương án | Khi nào | Thay đổi |
|---|---|---|
| A. Dùng dạng `from-to` | Tên trên PI và PIW / PIM khác nhau | SL-API gửi `piName-recordName`; consumer không đổi |
| B. Sửa `buildSynchronizeDocs` | Solr không xóa field với `set: null`, hoặc tên buộc phải có `-` | Sửa consumer: dùng `remove` / `set: []`, hoặc đổi ký tự tách |

**Khuyến nghị:** giữ quy tắc tên ở `dynamic-field-foundation` để không cần A hay B.

---

## 5. Deployment & config

| Work item | Component | Manifest | Config |
|-----------|-----------|----------|--------|
| 4.1 | `k8s-job-trigger` | [TBD - cần Dev xác nhận] — chart / pipeline deploy service | `services/k8s-job-trigger/config.yml` — không đổi key |

Ghi chú hạ tầng: không deploy lại nếu không sửa code. Kiểm thử chạy trên consumer staging đang bật `reportSynchronizationTrigger`.

---

## 6. Verification & ops

| Việc | Component | Cách |
|------|-----------|------|
| Value có → ghi xuống (US-06-AC-02, US-09-AC-01) | Consumer staging | PI có record PIW / PIM ở period mở, field `Pack Size` = 20. Tạo request mode mới → record `Pack Size` = 20; `industry_id`, `labels` record giữ nguyên |
| Value trống → xóa (BR-23) | Consumer staging | Gỡ value trên PI, sync lại → record không còn field. Kiểm bằng query Solr `id:{recordId}` |
| PI chưa có record (US-06-AC-04) | Consumer staging | Chọn PI **không có doc** PIW / PIM ở kỳ chọn — kiểm bằng query Solr `id:W{tuần}{năm}_{pi}`, **không** suy từ doanh số (weekly vẫn có record `sold = 0`) → không có record mới; request `synced` |
| Cổng lock (US-06-AC-05) | SL-API + consumer | Industry lock, period đã chốt → record giữ nguyên value cũ |
| Hai mode cùng record (US-06-AC-10) | Consumer staging | Gửi `Sync All Fields` rồi `Sync Only Segmentation` → mapping / `labels` theo lượt 1, dynamic field theo lượt 2 |
| Monitor lỗi | Consumer | Log `The process has failed at cursor …` và `The request update document has something wrong…`. Log lặp lại liên tục cùng cursor = message kẹt (mục C1) — xử lý tay |

---

## 7. Open questions

| # | Câu hỏi | Owner | Status |
|---|---------|-------|--------|
| 1 | Solr atomic `set: null` có xóa field dynamic (`<dynamicField>`) trên PIW / PIM không — cần chạy thử trên staging | Dev | Open |
| 2 | Luồng Analysis Report (`ynm-ecomheat`) có cần gửi dynamic field không ([overview.md](#dev-packages-dynamic-field-report-sync-overview) §7 câu 2) | Dev | Closed — **có** (Chốt BA 30/11/2026, mục C4): `ynm-ecomheat` gửi thêm dynamic field — [ynm-ecomheat.md](#dev-packages-dynamic-field-report-sync-ynm-ecomheat). Consumer không đổi |
| 3 | Lệnh chạy local và manifest deploy của `k8s-job-trigger` | Dev | Open |

---

<a id="dev-packages-dynamic-field-report-sync-ynm-ecomheat"></a>

# Phần 14 — TDU dynamic-field-report-sync — ynm-ecomheat

> Nguồn: [packages/dynamic-field-report-sync/ynm-ecomheat.md](https://git.portal.younetmedia.com/YNM/product-ai-docs/-/blob/feature/dynamic-field-dev/EcomHeat/specs/07-dynamic-field/technical-specs/packages/dynamic-field-report-sync/ynm-ecomheat.md)

# Technical Spec — ynm-ecomheat · 07-F01 Analysis Report chép value dynamic field

| Thuộc tính | Giá trị |
|-----------|--------|
| Repo | `ynm-ecomheat` |
| Initiative | `07-dynamic-field` |
| Feature ID | 07-F01 |
| FRD | Dynamic Field on Product Management & Sync |
| Technical spec folder | `packages/dynamic-field-report-sync` |
| Primary FRD / parent PRD | [07-F01](dynamic-field-ba-docs.md#frd-07-f01) · [PRD-07](dynamic-field-ba-docs.md#prd-07) |
| TDU | `dynamic-field-report-sync` · [overview.md](#dev-packages-dynamic-field-report-sync-overview) |
| Owner team | `application` |
| Child kind | `general` |
| Parent | [architecture.md](#dev-architecture) |
| Status | Draft |
| Date | 30/11/2026 |

> Stack: NestJS · RabbitMQ (`@ynm/nestjs-rabbitmq`) · MySQL (`@ynm/nestjs-database`, sequelize-typescript) · Lerna / Nx monorepo — package `workers/src` (`@ynm/ecomheat-worker`)

Khảo sát code: nhánh `development`, commit `ad3e789c` (20/10/2026).

**Chốt BA 30/11/2026:** dynamic field thuộc nhóm **field mapping** → đi theo luật của mapping ở mọi luồng sync. Analysis Report đã approve chép mapping xuống PIW / PIM → cũng chép value dynamic field. Thay chốt cũ "không chép" (mục C4, [_code-vs-business-gaps.md](#dev-code-vs-business-gaps)).

FRD chưa có BR cho luồng này — BR-27 chỉ nói sync request trên màn Report Synchronization. BA bổ sung câu chữ: [TBD - cần BA xác nhận].

**Phân ranh giới:**

| Own trong repo này | Nằm repo khác |
|---|---|
| `ReportAnalyzerWorker.synchronize()` — dựng message sync khi Analysis Report được approve | Consumer ghi PIW / PIM — `ynm-eca` ([ynm-eca.md](#dev-packages-dynamic-field-report-sync-ynm-eca)), không đổi |
| Đọc danh sách dynamic field đang mở (MySQL `eca_reports`) | Bảng định nghĩa field — `sl-api-migrates` (TDU `dynamic-field-foundation`) |
| | Quy tắc tên Solr field — [overview.md](#dev-packages-dynamic-field-report-sync-overview) §6.2a |

---

## 1. Scope (C1)

- **IN:** khi Analysis Report được approve, message sync gửi thêm tên Solr field của **mọi dynamic field đang mở**, cùng `MAPPING_FIELDS` — như `Sync All Fields` (BR-27).
- **OUT:**
  - Sheet impact (`PIW Changes` / `PIM Changes`) — **không** thêm cột dynamic field. Lý do: sheet hiện chỉ hiện industry, brand, model; `product_line_id` và standard category được sync nhưng cũng không hiện. Dynamic field đi theo cùng luật.
  - `labels` — danh sách `MAPPING_FIELDS` của luồng này không có `labels`; giữ nguyên.
  - Cổng lock Restricted Industries — luồng này hiện không áp; giữ nguyên.
  - Consumer `ynm-eca` — không đổi; điều kiện "không sửa" ở [ynm-eca.md](#dev-packages-dynamic-field-report-sync-ynm-eca) §4.1 áp y nguyên.

## 2. Component map

| Component | Path | Thay đổi |
|---|---|---|
| `ReportAnalyzerWorker` | `workers/src/src/processors/report-analyzer.worker.ts` — `synchronize()` | 3 chỗ dựng message dùng `fields: MAPPING_FIELDS` → `[...MAPPING_FIELDS, ...dynamicFieldNames]` |
| `MAPPING_FIELDS` | `workers/src/src/core/constant.ts` | Không đổi — danh sách dynamic field đọc lúc chạy, field mở sau không cần release |
| Đọc định nghĩa field | Service / entity MySQL `eca_reports` — dùng chung nguồn với `DynamicFieldBulkWorker` bước 2 ([product-management `ynm-ecomheat.md` §4.1](#dev-packages-dynamic-field-product-management-ynm-ecomheat)) | Mới hoặc dùng lại. Tên service / entity: [TBD - cần Dev xác nhận] |

## 3. Input / Output (C2)

| | Hiện tại | Sau 07-F01 |
|---|---|---|
| Trigger | Queue `REPORT_ANALYZER`, action `APPROVED_ANALYSIS_REPORT` | Không đổi |
| Message ra | Queue `APP_REPORT_SYNCHRONIZATION`: `{ processId, filters, fields: MAPPING_FIELDS, <kỳ tuần / tháng> }` | `fields` = `MAPPING_FIELDS` + tên dynamic field. Cấu trúc message không đổi |
| Số message | 1 message mỗi chunk `include_product_ids` / `exclude_product_ids`, hoặc 1 message theo bộ lọc | Không đổi |

## 4. Flow (C3)

```text
APPROVED_ANALYSIS_REPORT
  → đọc danh sách dynamic field đang mở → tên Solr field (1 lần / report)     ← mới, TRƯỚC startProcessing
  → startProcessing(reportId)          (insert tracker PROCESSING — như cũ)
  → synchronize(reportId, dynamicFieldNames):
      đọc report + tracker (như cũ)
      fields = [...MAPPING_FIELDS, ...dynamicFieldNames]                      ← mới
      dựng message theo filter_type (BY_SPECIFIC_PRODUCT_ID / BY_FILTER_CONDITIONS) — như cũ
      sendToQueue(APP_REPORT_SYNCHRONIZATION)
```

- Đọc danh sách field **trước** `startProcessing`: `startProcessing` insert tracker `SYNCING_ANALYSIS_REPORT` (`PROCESSING`). Đọc lỗi sau bước này → message giao lại thì insert thêm tracker (1 tracker kẹt `PROCESSING`), không giao lại thì report kẹt `PROCESSING` mà không sync. Đọc trước → lỗi xảy ra khi chưa có tracker, chưa gửi message.
- Không có dynamic field nào đang mở → `fields` = `MAPPING_FIELDS` — như hiện tại.
- Tên field theo quy tắc [overview.md](#dev-packages-dynamic-field-report-sync-overview) §6.2a: tên cụ thể, không chứa `-`, không wildcard. Field trống trên PI → consumer ghi `null` xuống record (như BR-23, BR-27).
- PI chưa có record PIW / PIM ở kỳ → consumer không tạo record — như mapping (EC-11).

## 5. Data (C4)

- Đọc: bảng định nghĩa dynamic field (MySQL `eca_reports`) — chỉ field đang mở.
- Ghi: không ghi trực tiếp. Consumer `ynm-eca` ghi PIW / PIM.

## 6. NFR · lỗi · test (C5)

| Hạng mục | Giá trị |
|---|---|
| Đọc định nghĩa field | 1 lần mỗi report, không đọc theo chunk |
| Kích thước message | Thêm N tên field (4 field go-live) — không đổi số message |
| Lỗi đọc MySQL | Xảy ra trước `startProcessing` → chưa có tracker, chưa gửi message. Throw → hành vi retry / ack hiện có của processor (`@ynm/nestjs-rabbitmq` — product-management `ynm-ecomheat.md` §7 #5): giao lại thì chạy lại sạch; không giao lại thì report chưa sync, chưa có tracker — log `error`, approve lại. Không gửi message thiếu dynamic field |

| Test | Kỳ vọng |
|---|---|
| Approve report có 1 PI mang value dynamic field | Record PIW / PIM của kỳ chọn mang value đó |
| PI có field trống | Record bị xóa value field đó (`null`) |
| Không có dynamic field nào đang mở | Message như hiện tại, sync chạy bình thường |
| Giả lỗi đọc bảng định nghĩa field | Không có tracker `SYNCING_ANALYSIS_REPORT` mới, không có message sync; sau khi hết lỗi, chạy lại → đúng 1 tracker |
| Sheet impact | Không có cột dynamic field — như trước |

## 7. FRD cover (C6)

| ID | Ghi chú |
|---|---|
| Chốt BA 30/11/2026 (mục C4) | Analysis Report approve chép value dynamic field như mapping. Chưa có BR trong FRD — BA bổ sung câu chữ (gợi ý: mở rộng BR-27) |

## 8. Open questions (C7)

| # | Câu hỏi | Owner | Status |
|---|---|---|---|
| 1 | Tên service / entity đọc bảng định nghĩa field trong `ynm-ecomheat` — dùng chung với `DynamicFieldBulkWorker` | Dev | [TBD - cần Dev xác nhận] |
| 2 | Câu chữ FRD cho luồng Analysis Report (mở rộng BR-27 hay BR mới) | BA | [TBD - cần BA xác nhận] |

---

<a id="dev-packages-dynamic-field-wsms-snapshot-overview"></a>

# Phần 15 — TDU dynamic-field-wsms-snapshot — overview

> Nguồn: [packages/dynamic-field-wsms-snapshot/overview.md](https://git.portal.younetmedia.com/YNM/product-ai-docs/-/blob/feature/dynamic-field-dev/EcomHeat/specs/07-dynamic-field/technical-specs/packages/dynamic-field-wsms-snapshot/overview.md)

# TDU overview — dynamic-field-wsms-snapshot

| Thuộc tính | Giá trị |
| ---------- | ------- |
| Product | EcomHeat |
| Initiative | `07-dynamic-field` |
| TDU | `dynamic-field-wsms-snapshot` |
| Layout | TDU |
| Owner team | `application` |
| Child kinds | `data_pipeline` |
| FRD cover | 07-F01: BR-28, BR-29 · US-09 (phần BR-28, BR-29) |
| Phụ thuộc TDU | `dynamic-field-foundation` |
| Root architecture | [architecture.md](#dev-architecture) |
| Document version | 0.1 |
| Date | 25/11/2026 |
| Status | Draft |

**Owner team** (một trong): `application` · `data_processing` · `data_crawler` · `rnd`  
**Child kinds** (checklist, có thể nhiều): `http_api` · `fe_ui` · `data_pipeline` · `crawler` · `ai_solution` · `general`

---

## 1. Phạm vi TDU

- **IN:**
  - Job tính WS/MS (`ynm-eca` `jobs/ws-ms-calculate-pi-histories`) chụp value mọi dynamic field đang mở của PI vào record PIW / PIM **kỳ mới tính**; field trống trên PI → record trống (BR-28).
  - BR-29 (Sync industry chiều 1): **không** có code App. Là **phụ thuộc ngoài** do Data Team sở hữu — §4 *Phụ thuộc ngoài*, §6 (Chốt đề xuất 27/11/2026 (Dev review)).
- **OUT:**
  - Cách tính số WS/MS. Tuần tính lại: đã xác minh code — chụp lại cả thông tin PI (lệch BR-28 dòng 332, chốt A2), xem [`ynm-eca.md`](#dev-packages-dynamic-field-wsms-snapshot-ynm-eca) C7 #1.
  - Sync industry chiều 2 — value dynamic field không đi chiều này.
  - Backfill value cho kỳ đã tính trước release — đi Report Synchronization hoặc Sync industry chiều 1.
  - Đẩy value dynamic field sang ClickHouse (`jobs/pim-clickhouse-sync`) — [`ynm-eca.md`](#dev-packages-dynamic-field-wsms-snapshot-ynm-eca) C7 #3.
  - Tùy chọn chưa chốt: chế độ chiều 1 chỉ chạy value dynamic field (§6).
- **Ship:** PR trên `ynm-eca` (job WS/MS) sau khi `solr-schemas` (TDU foundation) đã có field / pattern dynamic field trên PI và PIW / PIM.
- **Ready for Dev của TDU này chỉ gồm BR-28.** BR-29 không nằm trong tiêu chí Ready for Dev — theo dõi ở §4 *Phụ thuộc ngoài*.

---

## 2. FRD / BR / US cover

| FRD | BR / US in-scope | Ghi chú |
| --- | ---------------- | ------- |
| [07-F01](dynamic-field-ba-docs.md#frd-07-f01) | BR-28 · US-09-AC-04, US-09-AC-05 | [`ynm-eca.md`](#dev-packages-dynamic-field-wsms-snapshot-ynm-eca). AC-05: tuần tính lại **có** chụp lại thông tin PI (đã xác minh code, C7 #1) — **lệch FRD — BA đã chấp nhận**, BA sửa câu chữ (Chốt BA 30/11/2026: giữ hành vi cũ — xem [_code-vs-business-gaps.md](#dev-code-vs-business-gaps) mục A2) |
| [07-F01](dynamic-field-ba-docs.md#frd-07-f01) | BR-29 · US-09-AC-06 | Phụ thuộc ngoài — Data Team verify, không code App (§4, §6). Không thuộc Ready for Dev |

US-09-AC-01 → AC-03 (BR-27) thuộc TDU `dynamic-field-report-sync`.

Nghiệm thu nghiệp vụ vẫn theo FRD. Tech coverage qua ma trận trong
[`../../README.md`](#dev-readme).

---

## 3. Repo & child specs

| Repo | Child kind | File child | Vai trò |
| ---- | ---------- | ---------- | ------- |
| `ynm-eca` | `data_pipeline` | [ynm-eca.md](#dev-packages-dynamic-field-wsms-snapshot-ynm-eca) | Chụp value dynamic field vào kỳ mới tính (BR-28) |
| — (phụ thuộc ngoài, Data Team) | — | Không có child spec | BR-29 — Data Team chỉ định dynamic field trong danh sách field cập nhật chiều 1 + verify; xem §4 *Phụ thuộc ngoài* |

Mọi child phải đủ **Core sections** (C1–C7). Extension theo kind — xem
`ai-workflow/tech/write-tech-spec.md`.

---

## 4. Phụ thuộc & thứ tự

- Phụ thuộc TDU khác: `dynamic-field-foundation` — cần chốt cách lưu value trên Solr và tên field / pattern ([foundation §7](#dev-packages-dynamic-field-foundation-overview)) trước khi sửa job.
- Sync industry chiều 1 dùng chung danh sách tên field với report sync ([report-sync §6.2a](#dev-packages-dynamic-field-report-sync-overview)).
- Contract shared: tên Solr field dynamic field — một nguồn ở foundation §7; data model `_context/data-models/solr/product-item-weekly.md`, `product-item-monthly.md` cập nhật sau khi chốt.
- Thứ tự:
  1. `solr-schemas` thêm field / pattern trên `product_items` và schema PIW / PIM (`vn`, `th`).
  2. `ynm-eca` job WS/MS: đọc thêm value dynamic field + ghi vào doc.
  3. Verify trên staging (ynm-eca.md E5).

### Phụ thuộc ngoài — Chốt đề xuất 27/11/2026 (Dev review)

| # | Việc | Owner | Điều kiện | Status |
|---|---|---|---|---|
| E1 | Repo / job Sync industry | Data Team | — | **Đã xác minh code 27/11/2026:** `ynm-eca` `jobs/loader` → `services/load-data-by-message-queue` (§6). Còn mở: service đọc queue đầu ra (vd `cl.eca.product_item_weekly`) và ghi Solr — không có trong `ynm-eca` / `ynm-ecomheat` [TBD - cần Dev xác nhận] |
| E1b | Mapper file của lần chạy có dynamic field: thêm tên Solr field vào `fields` + `resultOptions.sqlBuilder.select`; thêm so sánh dynamic field vào `where` (mặc định chỉ so `industry_id`, `standard_category_id`); bật `isUpdate: true` để ghi `set` từng field | Data Team | Trước E2 | [TBD - cần Dev xác nhận] |
| E2 | Chạy kiểm US-09-AC-06 trên staging: chỉ định dynamic field trong danh sách field cập nhật chiều 1 → record mang value PI; không chỉ định → giữ nguyên; record bị cổng lock SKIP → giữ nguyên | Data Team | Sau khi foundation deploy Solr field (`solr-schemas`) | [TBD - cần Dev xác nhận] |

Cơ sở: PRD-07 S11 #26 — Data Team chọn được field cập nhật, không phải sửa code. Đã xác minh code 27/11/2026: danh sách field nằm trong mapper file mỗi lần chạy (§6) — chỉ sửa mapper (E1b).

---

## 5. NFR gói

| Hạng mục | Mục tiêu |
| -------- | -------- |
| Thời gian chạy job WS/MS | Tăng ≤ 5% so với baseline trước thay đổi — đề xuất, [TBD - cần Dev xác nhận] baseline |
| Số WS/MS | Không đổi: `sold`, `gmv`, giá kỳ staging trước / sau thay đổi chênh lệch = 0 |
| Data freshness | Record kỳ mới mang value PI tại lúc job đọc `product_items` (FRD S4) |
| Value trống | Field trống trên PI → record không có value (US-09-AC-04) |

---

## 6. Sync industry (BR-29) — hiện trạng & kết luận

Nghiệp vụ Sync industry: [02-F01](https://git.portal.younetmedia.com/YNM/product-ai-docs/-/blob/feature/dynamic-field-dev/EcomHeat/specs/02-lock-industry-sync/02-F01-exclude-locked-industries-sync.md) "Luồng 2", BR-19, US-01, US-03. Tóm tắt:

- ECI gửi ticket khi setup Industry mới hoặc kích hoạt lại Industry cũ → Data Team chạy nền (không UI), input = list `industry_id` + `period` quá khứ.
- Chạy **2 chiều**: chiều 1 PI → PIW / PIM; chiều 2 tự chạy sau chiều 1 — từ record PIW / PIM của industry, lookup PI rồi cập nhật record. PI không bị sửa.
- Cổng lock 02-F01 áp trên từng record ở cả 2 chiều.

BR-29 (07-F01) và PRD-07 S11 #26 giả định Data Team **chọn được danh sách field cập nhật**, nên "luồng không phải sửa". 02-F01 **không** nhắc tới danh sách field — input chỉ có industry + period.

**Luồng Sync industry trong code** — đã xác minh 27/11/2026 (`ynm-eca` `development`, commit `e61b9047f`):

| Bước | Thành phần | Làm gì |
|---|---|---|
| 1 | `jobs/loader` (chạy với `--MAPPER_PATH`) | Đọc record PIW / PIM theo filter industry (mapper `collection`, `filters`). Thêm cổng lock 02-F01: `-industry_id:(…)` của industry bật `lock_sync` (`getLockFilters`, commit `baa59a4e1`). Publish ID PI + record vào exchange `cl.eca.loader` |
| 2 | `services/load-data-by-message-queue` (chạy với `--MAPPER_PATH`) | Nhận message, đọc PI chỉ với field trong mapper `fields`, join record ↔ PI bằng `resultOptions.sqlBuilder` (`select`, `where`), chỉ giữ dòng lệch. `isUpdate: true` → mỗi field thành `{ set }`. Publish ra queue đầu ra (mặc định `cl.eca.product_item_weekly`) |
| 3 | Service đọc queue đầu ra và ghi Solr | **Không có** trong `ynm-eca` / `ynm-ecomheat` — [TBD - cần Dev xác nhận] |

- **Khớp BR-29:** danh sách field nằm trong **mapper file mỗi lần chạy** → chỉ định được dynamic field, không sửa code.
- **Điều kiện** (E1b): mapper mặc định chỉ so `industry_id` / `standard_category_id` trong `where` và không bật `isUpdate`. Thiếu so sánh dynamic field thì record không lệch mapping bị bỏ qua; thiếu `isUpdate` thì phụ thuộc cách bước 3 ghi.
- Value trống trên PI: `processWithSql` đổi `undefined` → `null` → ghi trống xuống record, như report sync.
- Code cũ `jobs/data-migration` (`setup-industry.ts`, danh sách field hardcode, không có `labels`) đã bị xóa khỏi `development` / `staging` / `master` từ 04/11/2024 (commit `1dd290474`) — không dùng.
- `jobs/update-brand-cate-to-ws` / `-ms`: field cố định, chỉ điền field trống — không phải đường của BR-29.

**Câu hỏi cho Data Team & trả lời (25/11/2026):**

| # | Câu hỏi | Trả lời |
|---|---|---|
| 1 | Sync industry chạy bằng job / tool nào cho chiều 1 và chiều 2? Chiều 1 có publish vào queue `app.eci.trigger.report_synchronization` không? | Value dynamic field đi qua **chiều 1**. Có thể chỉnh chiều 1 để chạy riêng value dynamic field (tương tự `Sync Only Segmentation`) — chưa chốt. Job chiều 1 (đã xác minh code 27/11/2026, bảng trên): `jobs/loader` → `services/load-data-by-message-queue`, publish `cl.eca.loader` → queue đầu ra (mặc định `cl.eca.product_item_weekly`) — **không** đi `app.eci.trigger.report_synchronization`. Còn mở: service ghi Solr từ queue đầu ra (E1) |
| 2 | Mỗi chiều chọn danh sách field cập nhật được không? | **Có** — khớp giả định BR-29 và PRD-07 S11 #26 |
| 3 | Chiều 2 có phải `update-brand-cate-to-ws` / `-ms` không? | Không còn chặn BR-29: value dynamic field không đi chiều 2. Chiều 2 có field cố định, không chứa dynamic field nên không ghi đè value chiều 1 vừa ghi |

**Kết luận BR-29:**

- Phạm vi: chỉ **chiều 1**. Chiều 2 không đổi.
- **Chốt đề xuất 27/11/2026 (Dev review):** BR-29 là phụ thuộc ngoài, owner Data Team. App không viết code, không viết child spec. Data Team chỉ định tên dynamic field trong danh sách field cập nhật khi chạy chiều 1, rồi verify US-09-AC-06 (§4 *Phụ thuộc ngoài* E1, E2).
- Đường thật là `jobs/loader` → `services/load-data-by-message-queue` (bảng trên), không phải consumer report sync. Tên Solr field theo quy tắc foundation (không `-`, cùng tên trên PI và PIW / PIM).
- Tùy chọn chưa chốt: thêm chế độ chiều 1 chỉ chạy value dynamic field — nếu làm thì là việc của Data Team, ngoài TDU này.

---

<a id="dev-packages-dynamic-field-wsms-snapshot-ynm-eca"></a>

# Phần 16 — TDU dynamic-field-wsms-snapshot — ynm-eca

> Nguồn: [packages/dynamic-field-wsms-snapshot/ynm-eca.md](https://git.portal.younetmedia.com/YNM/product-ai-docs/-/blob/feature/dynamic-field-dev/EcomHeat/specs/07-dynamic-field/technical-specs/packages/dynamic-field-wsms-snapshot/ynm-eca.md)

# Tech Spec — Data Pipeline · ynm-eca · TDU dynamic-field-wsms-snapshot

| Thuộc tính | Giá trị |
|-----------|--------|
| Repo | `ynm-eca` |
| Child kind | `data_pipeline` |
| Owner team | `application` (sửa job trong repo của team Data Pipeline — PRD-07 S11 #27) |
| Initiative | `07-dynamic-field` |
| TDU | `dynamic-field-wsms-snapshot` · [overview.md](#dev-packages-dynamic-field-wsms-snapshot-overview) |
| Technical spec folder | `packages/dynamic-field-wsms-snapshot` |
| Feature / FRD cover | 07-F01 Dynamic Field on Product Management & Sync — BR-28 |
| Primary FRD / parent PRD | [07-F01](dynamic-field-ba-docs.md#frd-07-f01) · [PRD-07](dynamic-field-ba-docs.md#prd-07) |
| Parent | [architecture.md](#dev-architecture) |
| Status | Draft |
| Date | 26/11/2026 |

> Stack: NestJS (`@ynm/common`) · ClickHouse (`@ynm/eca-database-service-client`) · Solr (`@ynm/solr`) · Lerna monorepo — job `jobs/ws-ms-calculate-pi-histories` (`@ynm/eca-ws-ms-calculate-pi-histories-job`, `1.0.0-a.55`), runtime job worker `@ynm/eca-job-service-core`.
>
> Khảo sát code 26/11/2026 trên `ynm-eca` nhánh `development` (commit `e61b9047f`).

---

## Core (bắt buộc)

### C1. Scope IN / OUT

- **IN:**
  - Job tính WS/MS chụp value **mọi** dynamic field đang mở của PI vào record PIW / PIM của **kỳ mới tính** (BR-28, US-09-AC-04).
  - Field trống trên PI → record không có value field đó (trống).
  - Áp cho cả `vn` và `th` (cùng job, khác domain config).
- **OUT:**
  - Cách tính số (`sold`, `gmv`, giá, abnormal, gift) — không đổi.
  - Backfill value dynamic field cho kỳ đã tính trước khi release — đi Report Synchronization (`Sync Only Segmentation` / `Sync All Fields`) hoặc Sync industry, không qua job này (E3).
  - Sync industry (BR-29) — xem [overview §6](#dev-packages-dynamic-field-wsms-snapshot-overview).
  - Đẩy value dynamic field sang ClickHouse qua `jobs/pim-clickhouse-sync` — ngoài scope (C7 #3).

### C2. Inputs / Outputs

| Direction | Contract (queue / GCS / DB / API) | Schema / path | Ghi chú |
|-----------|-----------------------------------|---------------|---------|
| In | ClickHouse `product_item_histories_distributed` (đổi bằng env `PRODUCT_ITEM_HISTORIES_TABLE`) | `src/services/product-item-history.service.ts` | Số theo ngày của PI trong kỳ — **không đổi** |
| In | Solr `product_items` (config `productItemCollection`) | `src/processors/calculate.puller.ts` → `getInfoPI`, field list `MERGED_FIELDS` (`src/models/const.ts`) | **Đổi:** lấy thêm value dynamic field (C4, E1 S2) |
| Out | Solr `product_item_weekly` / `product_item_monthly` (config `weeklyCollection` / `monthlyCollection`) | `src/processors/calculate.builder.ts` → `calculate.pusher.ts` | **Đổi:** doc có thêm value dynamic field |

Link data-model: [`product-items.md`](https://git.portal.younetmedia.com/YNM/product-ai-docs/-/blob/feature/dynamic-field-dev/_context/data-models/solr/product-items.md) · [`product-item-weekly.md`](https://git.portal.younetmedia.com/YNM/product-ai-docs/-/blob/feature/dynamic-field-dev/_context/data-models/solr/product-item-weekly.md) · [`product-item-monthly.md`](https://git.portal.younetmedia.com/YNM/product-ai-docs/-/blob/feature/dynamic-field-dev/_context/data-models/solr/product-item-monthly.md) — cập nhật bằng skill `yn-dev-data-models` sau khi chốt tên Solr field (foundation §7).

### C3. Flow chính

```mermaid
flowchart LR
  CH["ClickHouse<br/>product_item_histories"] --> CALC["Tính số kỳ<br/>(preload + cache)"]
  CALC --> PULL["getInfoPI<br/>Solr product_items<br/>MERGED_FIELDS + dynamic field"]
  PULL --> BUILD["buildDocsWeekly / Monthly<br/>+ copy dynamic field"]
  BUILD --> PUSH["pushPIToSolr<br/>PIW / PIM"]
```

1. `createNewJobs` tạo job tuần (tuần chứa `dateRun - 2 ngày`) và job tháng; tạo shard Solr nếu chưa có.
2. `process` preload số kỳ từ ClickHouse, cache theo key kỳ, xử lý từng lát `puller.batchSize` (1.000 PI), chia chunk 1.000.
3. `processChunk` gọi `getInfoPI` (query Solr theo `id`, chunk 500), `mappingData` gộp số với thông tin PI.
4. Builder dựng doc PIW / PIM: id `W{tuần}{năm}_{PI}` / `M{tháng}{năm}_{PI}`, gán từng field PI cố định. **Thêm bước copy value dynamic field** từ PI sang doc.
5. Pusher ghi doc vào Solr (`solrClientService.update(collection, docs)` — ghi **cả doc**, không dùng `{ set: }`).

### C4. Data / schema impact

| Store | Object | Change | Link |
|-------|--------|--------|------|
| Solr | `product_items`, `th_product_items` | read-only — đọc thêm value dynamic field theo pattern, không theo tên field cụ thể. Đợt 1 chỉ VN có value; job TH không thấy value nên không chép gì | foundation [§7](#dev-packages-dynamic-field-foundation-overview) |
| Solr | `product_item_weekly`, `product_item_monthly` (+ `th_`), schema `product_item_time_range` | ghi thêm value dynamic field — schema do `solr-schemas` (TDU foundation) thêm | foundation §7 |
| ClickHouse | `product_item_histories_*` | read-only — không đổi | — |
| ClickHouse | bảng PIM / PIW của `jobs/pim-clickhouse-sync` | không đổi (C7 #3) | `jobs/pim-clickhouse-sync/src/constants/clickhouse-ddl.ts` |

**Cách lấy danh sách dynamic field trong job:**

| Phương án | Cách làm | Ưu | Nhược |
|---|---|---|---|
| **O1 — khuyến nghị** | `getInfoPI` thêm pattern Solr vào `fields` (vd `dynamic_field_number_*`, `dynamic_field_text_*`). Builder copy mọi key khớp prefix từ PI sang doc | Không thêm phụ thuộc. Field mở sau tự có, không release (BR-04). An toàn với field trống: job ghi **cả doc**, field không có trên PI thì không có trên record = trống | Phụ thuộc foundation chọn phương án A (`<dynamicField>` có prefix cố định) |
| O2 | Đầu job đọc bảng định nghĩa field (MySQL, tạo ở `sl-api-migrates`) → danh sách tên cụ thể | Không phụ thuộc pattern tên | Job thêm kết nối DB chứa bảng định nghĩa (DB nào: [TBD - cần Dev xác nhận]); thêm điểm lỗi |
| O3 | Gọi API SL-API lấy danh sách field | Một nguồn với UI | Thêm phụ thuộc mạng + auth giữa job và API |
| O4 | Khai danh sách trong `config.yml` | Đơn giản | Mỗi field mới phải đổi config + deploy — lệch BR-04 |

Khác với consumer report sync (copy từng field bằng `{ set: }` nên **bắt buộc** tên cụ thể — xem [report-sync §6.2a](#dev-packages-dynamic-field-report-sync-overview)), job này ghi cả doc nên dùng pattern được.

**Điểm sửa code (theo O1):**

| File | Sửa |
|---|---|
| `src/models/const.ts` | Thêm hằng pattern dynamic field (vd `DYNAMIC_FIELD_PATTERNS`), giá trị theo foundation §7 |
| `src/processors/calculate.puller.ts` | `fields: [...MERGED_FIELDS, ...DYNAMIC_FIELD_PATTERNS]` |
| `src/processors/calculate.builder.ts` | `buildDocsWeekly`, `buildDocsMonthly`: thêm `...pickDynamicFields(i)` vào doc |
| `src/models/product-item-weekly.ts`, `product-item-monthly.ts` | Cho phép key dynamic field (index signature theo prefix) |

### C5. NFR + failure / retry

| Hạng mục | Mục tiêu | Hành vi khi lỗi |
|----------|----------|-----------------|
| Throughput / SLA | Thời gian chạy job tuần / tháng tăng ≤ 5% so với trước khi có dynamic field — đề xuất, [TBD - cần Dev xác nhận] baseline | — |
| Data freshness | Record kỳ mới mang value PI **tại lúc job đọc `product_items`** (FRD S4: snapshot chỉ đổi khi job ghi kỳ mới hoặc qua sync) | — |
| Retry / DLQ | Giữ cơ chế job hiện tại (`failedIdleTimeout` 15.000 ms, job repo) | Lỗi Solr / ClickHouse → job retry theo `eca-job-service-core`, không thêm DLQ |
| Idempotency | Doc id cố định `W{tuần}{năm}_{PI}` / `M{tháng}{năm}_{PI}`, ghi cả doc → chạy lại cùng lát cho cùng kết quả | — |

### C6. FRD / BR / US cover

| ID | File tech cover | Ghi chú |
|----|-----------------|--------|
| BR-28 | this file — C3, C4 | Chụp value dynamic field vào kỳ mới tính |
| US-09-AC-04 | this file — E5 | Value có / trống trên PI → record có / trống |
| US-09-AC-05 | this file — C7 #1 | **Lệch FRD — BA đã chấp nhận** A2 ([`_code-vs-business-gaps.md`](#dev-code-vs-business-gaps)): tuần tính lại **có** chụp lại thông tin PI (đã xác minh code 27/11/2026). BA sửa câu chữ BR-28 dòng 332 / AC-05 |
| BR-29, US-09-AC-06 | [overview §6](#dev-packages-dynamic-field-wsms-snapshot-overview) | Sync industry chiều 1 — repo khác |

### C7. Open questions

| # | Câu hỏi | Owner | Status |
|---|---------|-------|--------|
| 1 | **Tuần tính lại (US-09-AC-05)** | Dev | **Đóng — đã xác minh code 27/11/2026** (`ynm-eca` `development`, commit `e61b9047f`):<br>(1) Không có luồng tính lại riêng. Tính lại = chạy lại `jobs/ws-ms-calculate-pi-histories` với `dateRun` cũ (`calculate.job.worker.ts` `createNewJobs`).<br>(2) Mỗi lần chạy dựng **lại cả doc** từ PI hiện tại — mapping, `labels` (`processors/calculate.builder.ts` `buildDocsWeekly` / `buildDocsMonthly`).<br>(3) Ghi bằng `solrClientService.update(collection, docs)` không atomic (`processors/calculate.pusher.ts`) → **thay toàn bộ** doc.<br>→ Tuần tính lại **có** chụp lại thông tin PI. Theo luật cũ (A2), value dynamic field cũng được chụp lại. Trái BR-28 dòng 332 và US-09-AC-05 → BA sửa câu chữ; không cần Data Pipeline xác minh thêm.<br>Ghi chú phụ: weekly chỉ bỏ record khi `sold < 0` (vẫn ghi record `sold = 0`), monthly bỏ khi `sold <= 0` — đã sửa `ws-ms-calculation.md` §7 |
| 2 | Chọn O1 / O2 cách lấy danh sách dynamic field (C4) | Dev | **Chốt O1** — foundation đã chốt pattern `dynamic_field_number_*` · `dynamic_field_text_*` (26/11/2026) |
| 3 | `jobs/pim-clickhouse-sync` (PIW / PIM Solr → ClickHouse) có cột cố định (`PIM_SYNC_FIELDS`, `PRODUCT_ITEM_PIM_DDL_COLUMNS`); `labels` lấy từ PI hiện tại, không từ snapshot. Value dynamic field sẽ **không** sang ClickHouse.<br>Phương án: (a) ngoài scope 07-F01 — downstream đọc value trực tiếp trên PI (PRD-07 S11 #20); (b) thêm cột (vd `Map(String, String)`) khi có consumer ClickHouse cần. **Khuyến nghị:** (a) | Dev + Data Pipeline | Open — [TBD - cần Dev xác nhận] |
| 4 | Quan sát, ngoài scope: builder tuần bỏ record khi `sold < 0` (vẫn ghi PIW `sold = 0`), builder tháng bỏ khi `sold <= 0`. Đã sửa `ws-ms-calculation.md` §7 theo code (27/11/2026). Truy vấn ClickHouse không trả dòng cho kỳ không có ngày bán nên chỉ gặp khi kỳ có dòng bán mà tổng `sold` ≤ 0. Ảnh hưởng test EC-11 — xem report-sync `ynm-eca.md` §6 | Data Pipeline | Info — đã cập nhật context doc |

---

## Extension — Data Pipeline

### E1. Stages

| Stage ID | Tên | Input | Output | Owner module |
|----------|-----|-------|--------|--------------|
| S1 | Preload số kỳ | ClickHouse `product_item_histories` | Cache số theo PI (`CalculatedPiHistoryCache`) | `services/product-item-history.service.ts` — không đổi |
| S2 | Lấy thông tin PI | ID PI của lát | Doc `product_items` gồm `MERGED_FIELDS` + **value dynamic field** | `processors/calculate.puller.ts` — **đổi** |
| S3 | Dựng doc PIW / PIM | Số + thông tin PI | Doc PIW / PIM có **value dynamic field** | `processors/calculate.builder.ts` — **đổi** |
| S4 | Ghi Solr | Doc PIW / PIM | Collection tuần / tháng | `processors/calculate.pusher.ts` — không đổi (trừ C7 #1 phương án b) |

### E2. Checkpoint / resume

| Field | Giá trị |
|-------|---------|
| Checkpoint store | Job repo của `eca-job-service-core` (`job.data`) + cache in-memory số kỳ |
| Resume key | `piPreloadOffset`, `latestProductItemId` |
| Exactly-once / at-least-once | At-least-once; ghi lại an toàn vì doc id cố định (C5) |

### E3. Backfill & reprocess

- Trigger backfill: không backfill bằng job này. Kỳ đã tính trước release không có value dynamic field.
- Phạm vi reprocess: cần value ở kỳ cũ → ECI dùng `Sync Only Segmentation` / `Sync All Fields` (BR-23, BR-27), hoặc Data Team chạy Sync industry chiều 1 (BR-29). Label Migration 07-F02 chỉ ghi PI, không ghi PIW / PIM (PRD-07 S11 #19).
- Ảnh hưởng downstream: Report / extraction đọc value trên PI (PRD-07 S11 #20), không phụ thuộc snapshot PIW / PIM.

### E4. Component map

| Component | Path | Runtime |
|-----------|------|---------|
| Worker | `jobs/ws-ms-calculate-pi-histories/src/calculate.job.worker.ts` | Job worker (`JobWorker`), chạy theo `dateRun` |
| Puller | `jobs/ws-ms-calculate-pi-histories/src/processors/calculate.puller.ts` | trong worker |
| Builder | `jobs/ws-ms-calculate-pi-histories/src/processors/calculate.builder.ts` | trong worker |
| Pusher | `jobs/ws-ms-calculate-pi-histories/src/processors/calculate.pusher.ts` | trong worker |
| Field list | `jobs/ws-ms-calculate-pi-histories/src/models/const.ts` | hằng số |

### E5. Verification

| Việc | Cách |
|------|------|
| Chạy local / staging | Đặt `calculateReport.dateRun` về một ngày staging có doanh số; chạy job tuần và tháng cho `vn` và `th` |
| Kiểm tra output | Chọn PI có value ở 4 field go-live và PI không có value: doc PIW / PIM kỳ mới có đúng value / không có field (US-09-AC-04); Industry, Standard Category, Model, Brand, Label giữ đúng như trước |
| Không hồi quy số | So `sold`, `gmv`, giá của kỳ staging trước / sau thay đổi — chênh lệch = 0 |
| Monitor | Log `[Solr write]`, `[CH read]` sẵn có; so thời gian chạy với baseline (C5) |

---

<a id="dev-task-breakdown"></a>

# Phần 17 — Task breakdown

> Nguồn: [_task-breakdown.md](https://git.portal.younetmedia.com/YNM/product-ai-docs/-/blob/feature/dynamic-field-dev/EcomHeat/specs/07-dynamic-field/technical-specs/_task-breakdown.md)

# Task breakdown & estimate — 07 Dynamic Field (Segmentation)

| Thuộc tính | Giá trị |
|---|---|
| Initiative | `EcomHeat/specs/07-dynamic-field/` |
| Phạm vi | 07-F01 (Phase 0) — 4 TDU trong [README.md](#dev-readme) |
| Ngoài phạm vi | 07-F02 Label Migration & Downstream (Phase 1) — chưa có FRD |
| Nguồn | PRD-07 · FRD 07-F01 · [architecture.md](#dev-architecture) · `packages/*` |
| Ngày | 01/12/2026 |
| Status | Draft — estimate cần Dev Lead review |

**Quy ước:**

- 1 sub-task Jira = 1 TDU. TDU `dynamic-field-product-management` trải 3 repo (`social-listening-api`, `ynm-ecomheat`, `eca-tool`) nên tách 3 sub-task: Backend · Worker · Frontend.
- Đơn vị **giờ (h)**, 1 ngày = 8h. Estimate gồm code + unit test + tự test local. Giả định Dev đã quen repo, tech spec đã chốt thiết kế, code có AI hỗ trợ.
- **Không** gồm: benchmark NFR trên staging, QC, deploy production, cập nhật data-model docs — làm ở giai đoạn test / release.
- Checklist trong mỗi sub-task dùng làm mô tả ticket. Không tách thành sub-task riêng.

---

## 1. Tóm tắt tính năng

Dynamic field (UI gọi **Segmentation**) thay **nhóm label** cho thuộc tính đơn trị của Product Item (PI). Field có kiểu **Number** / **Text**. Mỗi PI giữ tối đa **1 value / field**. 4 field go-live: `Pack Size` · `Base Size` · `Bundle` (Number) · `Pack Type` (Text).

- **Product Management:** xem, lọc, gắn / sửa / gỡ value từng PI hoặc hàng loạt ≤ 50.000 PI. Từ 1.000 PI chạy job nền. Có lịch sử thao tác.
- **Report Synchronization:** Sync Mode mới `Sync Only Segmentation`. `Sync All Fields` và Analysis Report approve ghi thêm value dynamic field xuống PIW / PIM.
- **Job tính WS/MS:** chụp value dynamic field vào kỳ mới tính.
- **Vòng đời field:** đội vận hành mở / xóa field qua API nội bộ, không có UI, không cần release.

---

## 2. Sub-task

| # | Sub-task | TDU | Repo | Phụ thuộc | Vai trò | Estimate |
|---|---|---|---|---|---|---|
| 1 | [Foundation](#21-foundation) | `dynamic-field-foundation` | `solr-schemas`, `sl-api-migrates` | — | BE | 4h |
| 2 | [Product Management — Backend](#22-product-management--backend) | `dynamic-field-product-management` | `social-listening-api` | #1 | BE | 14h |
| 3 | [Product Management — Worker](#23-product-management--worker) | `dynamic-field-product-management` | `ynm-ecomheat` | #1, #2 (bulk API) | BE | 8h |
| 4 | [Product Management — Frontend](#24-product-management--frontend) | `dynamic-field-product-management` | `eca-tool` | #2 | FE | 19h |
| 5 | [Report Sync](#25-report-sync) | `dynamic-field-report-sync` | `social-listening-api`, `eca-tool`, `ynm-ecomheat`, `ynm-eca` | #1 | BE + FE | 5h |
| 6 | [WS/MS Snapshot](#26-wsms-snapshot) | `dynamic-field-wsms-snapshot` | `ynm-eca` | #1 | BE | 4h |
| | **Tổng Dev** | | | | | **54h (≈ 7 ngày)** |

**Thứ tự:** #1 → (#2 → #3 ∥ #4) ∥ #5 ∥ #6. FE (#4) bắt đầu song song được với phần panel `Filter By` và `rangeNumber` (không cần API).

### 2.1 Foundation

**Ref:** BR-04, BR-18, BR-21 · US-08 · [foundation overview](#dev-packages-dynamic-field-foundation-overview) · **Estimate: 4h**

- [ ] Solr: field type Text không phân biệt hoa / thường + `<dynamicField>` `dynamic_field_number_*` / `dynamic_field_text_*` trên 4 configset (`product_items`, `product_item_time_range` + `th_`). *(1.5h)*
- [ ] MySQL: DDL bảng Dynamic Field Definition (`code`, `solr_field` unique, soft delete) + seed 4 field go-live (chỉ VN, file riêng), idempotent. *(1.5h)*
- [ ] Bộ test case validation value dùng chung cho FE và migration 07-F02. *(1h)*

**Done khi:** schema API trả đúng `dynamicfields`; bảng có đủ 4 field.

### 2.2 Product Management — Backend

**Ref:** BR-01 → BR-21 (phần API) · US-01 → US-05, US-08 · [social-listening-api.md](#dev-packages-dynamic-field-product-management-social-listening-api) · **Estimate: 14h**

- [ ] Hằng số, appCode, hook quyền `authorize-dynamic-field-permission` cho 5 path mới: `eca/product-item` `read-any` / `update-any`; `GET eca/dynamic-fields` nhận thêm `eca/report-synchronization` · `create`. *(1h)*
- [ ] `GET eca/dynamic-fields` — danh sách field theo thứ tự tạo. *(0.5h)*
- [ ] Lọc danh sách PI theo dynamic field: khoảng số, chứa chuỗi, chưa gắn value. *(2h)*
- [ ] `PATCH dynamic-field-values` — ghi 1 PI: diff, atomic `set` + `_version_: 1` + `commitWithin=1000`, publish audit log. *(2h)*
- [ ] Chốt phạm vi PI (tick ID / bộ lọc, trần 50.000) + `POST dynamic-field-preview` đếm PI bị ghi đè / mất value. *(2h)*
- [ ] `POST dynamic-field-bulk`: < 1.000 PI ghi ngay; ≥ 1.000 PI tạo tracker `PROCESSING` (như mapping field), chia chunk 200, publish queue. *(3h)*
- [ ] `GET dynamic-field-detail/:id` — value hiện tại + ≤ 200 dòng lịch sử từ audit log Mongo. *(1.5h)*
- [ ] API nội bộ `eca/dynamic-field-definitions` tạo / xóa field: chặn trùng `code`; xóa chỉ khi không còn job nền trên field (`metadata.field_id(s)`) và 0 PI còn value; đếm lại sau soft commit. Quyền: migration tạo 2 quyền, gán role sau. *(2h)*

**Done khi:** đủ 7 endpoint; unit test `build-filter-query` / `resolve-scope` / hook quyền pass.

### 2.3 Product Management — Worker

**Ref:** BR-16 → BR-19 · US-07 · EC-01, EC-05, EC-09, EC-10 · [ynm-ecomheat.md](#dev-packages-dynamic-field-product-management-ynm-ecomheat) · **Estimate: 8h**

- [ ] Audit log: nhận value `null` / `0`, action `set_field` / `clear_field`, tách `AuditLogWriter`; index Mongo cho popup chi tiết. *(2h)*
- [ ] `DynamicFieldBulkWorker`: xử lý chunk, SKIP PI xóa / archive, field bị xóa → `FAILED`, ghi audit, cộng đếm tracker, `PROCESSING → DONE`; chunk mồ côi → log, ack. *(4.5h)*
- [ ] Retry lỗi hạ tầng như consumer Report Sync; `prefetchCount` 11; không đổi `TRACKER_STATUS`. *(1.5h)*

**Done khi:** job 1.000 PI chạy đúng trên local / dev; `[OK]` + `[FAIL]` + `[SKIP]` = tổng.

### 2.4 Product Management — Frontend

**Ref:** BR-01 → BR-20 (phần UI) · US-01 → US-05, US-07 · FRD S8 · [eca-tool.md](#dev-packages-dynamic-field-product-management-eca-tool) · **Estimate: 19h**

- [ ] Service + nạp danh sách field 1 lần; message key react-intl. *(1h)*
- [ ] Cột dynamic field + Column picker 2 nhóm `System columns` / `Segmentation`. *(2h)*
- [ ] Validator value + Jest theo bộ test case Foundation; ô value ở Edit Mode (`Enter` / blur / `Esc`, báo lỗi luật đầu). *(2.5h)*
- [ ] Bộ lọc nhóm `Segmentation`: `rangeNumber` thêm `allowDecimal`, ô Text, `Only items without a value`; xóa lựa chọn PI khi đổi bộ lọc. *(3h)*
- [ ] Chia lại panel `Filter By` 6 nhóm, ô tìm nhanh, gom 8 cờ thành `Special product flags`. *(3h)*
- [ ] Popup `Set Segmentation` / `Clear Segmentation value`: đếm xem trước, báo chạy nền, trần 50.000, kết quả `sync` / `async`. *(3h)*
- [ ] Ô `Progress`: 2 tracker type mới, poll `PROCESSING` như cũ, toast kết thúc theo công thức đếm. *(2h)*
- [ ] Popup `View segmentation detail`; chế độ chỉ xem (Edit Mode disable + alert), mất quyền giữa phiên. *(2.5h)*

**Done khi:** khớp prototype + 13 ảnh `_assets/`.

### 2.5 Report Sync

**Ref:** BR-22 → BR-27 · US-06, US-09 (BR-27) · [report-sync overview](#dev-packages-dynamic-field-report-sync-overview) · **Estimate: 5h** (BE 3.5h · FE 1.5h)

- [ ] SL-API: Sync Mode mới; mode mới gửi `fields` = dynamic field; `Sync All Fields` nối thêm dynamic field; cổng lock cho mode mới + log lý do skip = lock; nhánh lọc mode mới. *(1.5h)*
- [ ] `ynm-ecomheat`: Analysis Report approve gửi thêm dynamic field. *(1h)*
- [ ] `ynm-eca`: verify consumer không cần sửa (`set: null` xóa field, không tạo record mới, 2 mode cùng ghi 1 record). *(1h)*
- [ ] `eca-tool`: radio thứ 3 + ghi chú lock có tooltip `sync.modeNoteTip` + tooltip `ⓘ` từng mode (bỏ tooltip chung cạnh tiêu đề); cột `Sync Mode` sau `Title` có tag màu; bộ lọc 3 lựa chọn. *(1.5h)*

**Done khi:** tạo được sync request 3 mode; record PIW / PIM nhận đúng value dynamic field.

### 2.6 WS/MS Snapshot

**Ref:** BR-28 · US-09-AC-04, AC-05 · [wsms ynm-eca.md](#dev-packages-dynamic-field-wsms-snapshot-ynm-eca) · **Estimate: 4h**

- [ ] Job `ws-ms-calculate-pi-histories`: đọc thêm pattern dynamic field từ PI, copy vào doc tuần / tháng (theo pattern, không viết cứng tên field). *(3h)*
- [ ] Chạy thử: value có / trống → record có / trống; số WS/MS không đổi. *(1h)*

**Ngoài sub-task:** BR-29 Sync industry chiều 1 là việc của Data Team (sửa mapper file + verify US-09-AC-06). Theo dõi riêng, không tính vào tổng.

---

## 3. Tổng hợp

| Hạng mục | Giờ | Ngày |
|---|---|---|
| Tổng Dev | 54h | ≈ 7 |
| Buffer 20% (review, fix bug QC) | 11h | 1.5 |
| **Tổng Dev có buffer** | **65h** | **≈ 8** |

| Vai trò | Sub-task | Giờ | Ngày |
|---|---|---|---|
| Backend | #1, #2, #3, #5 (BE), #6 | 33.5h | ≈ 4 |
| Frontend | #4, #5 (FE) | 20.5h | ≈ 2.5 |

**Timeline:** 1 BE + 1 FE làm song song → **≈ 4 ngày** dev (Backend 33.5h là đường găng; ≈ 5 ngày khi cộng buffer 20%), chưa gồm QC và benchmark NFR.

**Việc làm ở giai đoạn test / release** (không nằm trong estimate trên):

- Benchmark NFR trên staging: lọc 1 triệu PI (P95 ≤ 3s), job 50.000 PI (P50 ≤ 5′ · P95 ≤ 15′), 11 job song song.
- Cập nhật `_context/data-models/` + FRD S9.
- Deploy **chỉ VN** (chốt 07/12/2026) theo thứ tự Solr → MySQL → API / worker / FE. Schema Solr áp luôn cho TH. Mở TH: theo điều kiện ở [architecture.md §2 *Quốc gia*](#dev-architecture).

---

## 4. Câu hỏi mở cần chốt trước khi tạo Jira

- ~~Role đội vận hành được gán quyền API nội bộ tạo / xóa field~~ — **Chốt 07/12/2026:** migration tạo 2 quyền `eca/dynamic-field-definitions` · `create` / `delete-any` trong MySQL (theo mẫu ToD — RnD); gán vào role có sẵn là việc sau, không tính trong đợt này (#2).
- Package đặt worker (khuyến nghị `workers/src`), hành vi ack của `@ynm/nestjs-rabbitmq` khi handler throw (#3).
- Cách upload configset Solr (ZooKeeper) — [TBD - cần Dev xác nhận] (#1).
- 07-F02 (Label Migration, downstream Nestle / Danone / Enfa) — estimate riêng khi có FRD.

---

<a id="dev-code-vs-business-gaps"></a>

# Phần 18 — Lệch code ↔ business specs

> Nguồn: [_code-vs-business-gaps.md](https://git.portal.younetmedia.com/YNM/product-ai-docs/-/blob/feature/dynamic-field-dev/EcomHeat/specs/07-dynamic-field/technical-specs/_code-vs-business-gaps.md)

# Lệch giữa code hiện tại và business specs — 07-dynamic-field

| Thuộc tính | Giá trị |
| ---------- | ------- |
| Product | EcomHeat |
| Initiative | `07-dynamic-field` |
| Người đọc | BA / PM (báo lệch, khoanh phạm vi) · Dev |
| FRD | [07-F01](dynamic-field-ba-docs.md#frd-07-f01) |
| PRD | [PRD-07](dynamic-field-ba-docs.md#prd-07) |
| Date | 30/11/2026 |
| Status | Draft |

Mục đích: liệt kê chỗ **business specs** và **code đang chạy** không khớp, để BA / PM chốt sửa câu chữ, nhận thêm việc, hoặc ghi ngoài phạm vi.

Nguồn code: khảo sát chỉ đọc 25–26/11/2026 trên nhánh `development` — `social-listening-api` (commit `302f4593d`), `ynm-eca` (commit `e61b9047f`), `eca-tool` (commit `8411b1a6c`), `ynm-ecomheat`.

Số dòng FRD tính trên bản 1.7; viết tắt **FRD** = 07-F01.

**Nhóm:**

- **A** — câu chữ spec khác hành vi hệ thống hiện tại → BA / PM sửa câu chữ hoặc chấp nhận hành vi đang có.
- **B** — FRD yêu cầu hành vi mà code / pattern hiện tại chưa có → việc thêm hoặc quyết định phạm vi.
- **C** — spec không nói, nhưng code tái dùng có rủi ro sẵn → feature mới thừa hưởng.

---

## Hành vi đã chốt (BA 30/11/2026) — theo luật field mapping

**Chốt BA 30/11/2026:** dynamic field là một **field mapping** (field gắn trên PI để lấy thông tin). Mọi mục lệch bên dưới đi theo **luật / hành vi hiện có của field mapping**, trừ 3 mục:

- **A3 + B4** — bộ lọc Number nhận số thập phân (làm thêm).
- **C4** — Analysis Report đã approve chép value dynamic field, như mapping (làm thêm).
- **B7** — mode mới áp lock plan như `Sync All Fields` (quyết định D3, 25/11/2026).

Tech spec các TDU đã viết theo bảng này. Cột *FRD bị ảnh hưởng* là phần BA sửa câu chữ FRD.

| Mục | Hành vi chốt | FRD bị ảnh hưởng |
|---|---|---|
| A1 | Giữ trần FE: **5.000** Product ID, super system admin **10.000**. SL-API không kiểm số lượng (câu 1) | BR-25, US-06-AC-07 — **đã sửa** ở FRD 1.4 (01/12/2026): trần 5.000. Trần 10.000 của super system admin là luật hiện có của codebase, giữ nguyên, FRD không cần nêu (chốt 07/12/2026) |
| A2 | Tuần tính lại đi y như mapping / label: **chụp lại** thông tin PI và value dynamic field (xác minh code 27/11/2026; câu 2) | BR-28 dòng 332, US-09-AC-05 — BA sửa câu chữ |
| A3 + B4 | **Làm thêm (câu 3):** bộ lọc Number **nhận số thập phân** — `1.5` giữ `1.5`, không làm tròn. `rangeNumber` thêm tùy chọn `allowDecimal` (mặc định tắt — `Sell Price`, `Total Sold` không đổi). Phần còn lại theo bộ lọc hiện có: ô text, hiển thị dấu phẩy ngăn hàng nghìn, kẹp 0 – 1.000.000 không báo lỗi. Ô nhập value vẫn không nhận dấu phẩy theo FRD (`err.comma`) | Bảng bộ lọc dòng 145: control là ô text như `Sell Price` (FRD ghi number input bước `any`); ghi hiển thị dấu phẩy ngăn hàng nghìn |
| B1 | Lượt < 1.000 PI ghi **một** update request Solr, **không** ghi bù — không all-or-nothing, như `Set Label` (câu 4) | EC-03 — lỗi giữa đường có thể để lại một phần PI đã đổi value; toast `bulk.updateFailed` nêu `0` PI có thể sai |
| B2 | Job nền thử lại như consumer Report Sync: lỗi hạ tầng → chờ `failedIdleTimeout` rồi chạy lại từ con trỏ trong chunk, **không giới hạn số lần**, **không** có trạng thái treo. Exception khác → reject + requeue → chạy lại cả chunk. Lỗi không phải hạ tầng (vd field đã bị xóa — EC-10) → tracker `FAILED`; job đã `DONE` sớm thì ack, không ghi, giữ `DONE` | EC-01 — không có treo, giãn cách 1 → 5 → 15 phút, trần treo 60 phút, toast `job.paused`. Job có thể kẹt không giới hạn thời gian, không báo |
| B2 | Message giao lại → chạy lại cả chunk, đếm như Sync Request (`loaded_count` cộng theo chunk), **không** ghi nhận `chunk_no` đã xong. Số chunk xong có thể chạm `chunk_total` sớm → `DONE` + toast kết quả hiện trước khi các chunk còn lại ghi xong (chunk tới sau vẫn ghi) | EC-01 "không ghi lại lô đã commit"; BR-16 — số OK / FAIL có thể đếm 2 lần khi chunk bị giao lại |
| B3 | **Không** có trần thời gian một lượt. Job chờ là `PROCESSING`, tiến độ 0 % (như mapping field) | EC-02; S4 dòng 379, 387 |
| B5 | Kiểm value **chỉ ở FE** (`eca-tool`), như các field đang có. SL-API không kiểm | Bảng *Kiểu field & quy tắc nhận value* — gọi API trực tiếp / migration 07-F02 có thể ghi value sai luật |
| B6 | Giữ nhánh `all_fields` của `filter-parser.js` ("`sync_mode` khác `only_labels`"). Chỉ thêm **một nhánh** cho mode mới — code hiện trả `{}` (không lọc) với giá trị lạ, nên không thêm thì lọc `Sync Only Segmentation` trả mọi request | BR-26 — lọc `Sync All Fields` trả cả request `Sync Only Segmentation` |
| B7 | **Ngoại lệ — không giữ hành vi cũ:** mode mới áp lock plan như `Sync All Fields` (quyết định D3, 25/11/2026). Giữ code cũ thì mode mới vượt cổng lock 02-F01 | — |
| C1 – C3 | Giữ nguyên: không có `Failed` cho sync request, không chặn tên field sai, `Synced` theo message cuối, không kiểm `sync_mode` | EC-11, EC-12 · 02-F01 EC-07, BR-06 |
| C4 | **Làm thêm (câu 9):** Analysis Report đã approve **chép** value dynamic field như mapping — `ynm-ecomheat` gửi thêm danh sách dynamic field cùng `MAPPING_FIELDS`. `labels`, cổng lock, sheet impact giữ nguyên ([report-sync `ynm-ecomheat.md`](#dev-packages-dynamic-field-report-sync-ynm-ecomheat)) | Chưa có BR — BA bổ sung câu chữ (gợi ý: mở rộng BR-27) |
| EC-11 | PI chưa có record PIW / PIM ở period → SKIP, không tạo record — **giống hệt** mapping ở `Sync All Fields` (cùng consumer, chỉ update record đã có). Có record hay không do job WS/MS quyết: tuần ghi record khi có dòng bán (kể cả `sold = 0`), tháng bỏ khi `sold <= 0`. Không đổi tech spec (câu 10) | EC-11 — sửa câu trong ngoặc thành "PI chưa có record PIW / PIM ở period đã chọn" |

---

## A. Câu chữ spec khác hành vi hiện tại

| # | Vị trí spec | Spec ghi | Hành vi hiện tại | Đề nghị BA / PM |
|---|---|---|---|---|
| A1 | FRD BR-25 (dòng 305) · [report-sync §7 #3](#dev-packages-dynamic-field-report-sync-overview) | Chọn Product ID "như 2 mode đang chạy", trần **5.000** ID (FRD 1.4; trước đó ghi 1.000) | `eca-tool` cho **5.000** ID (`DEFAULT_MAX_CHARACTERS * 5`), super system admin **10.000** (`MAX_CHARACTER_SPECIFIC_PI`). SL-API không kiểm số lượng | **Chốt BA 30/11/2026 (câu 1):** theo UI hiện tại. **Đã sửa** ở FRD 1.4 — khớp trần 5.000. Trần 10.000 của super system admin: luật hiện có của codebase, giữ nguyên (chốt 07/12/2026) |
| A2 | FRD BR-28 (dòng 332) · [`ws-ms-calculation.md`](https://git.portal.younetmedia.com/YNM/product-ai-docs/-/blob/feature/dynamic-field-dev/_context/products/ecomheat/ws-ms-calculation.md) §7 | Tuần tính lại chỉ cập nhật số, không chụp lại thông tin PI và value dynamic field | Job WS/MS (`ynm-eca` `jobs/ws-ms-calculate-pi-histories`) ghi **nguyên doc**; không thấy đường tính lại riêng trong job | **Chốt BA 30/11/2026 (câu 2):** như mapping. Đã xác minh code 27/11/2026: tuần tính lại **có** chụp lại thông tin PI (job dựng lại cả doc, ghi không atomic). BA sửa câu chữ BR-28 dòng 332 và US-09-AC-05 |
| A3 | PRD-07 S11 #14 · FRD bảng *Kiểu field & quy tắc nhận value* (dòng 87) · `err.comma` (dòng 454) | Field Number không nhận dấu phẩy | Cùng panel `Filter By`: `Sell Price`, `Total Sold` hiện và nhận dấu phẩy ngăn hàng nghìn (`1,000,000`) | **Chốt 30/11/2026 (theo luật field mapping):** bộ lọc giữ dấu phẩy như `Sell Price`; ô nhập value không nhận dấu phẩy theo FRD |

---

## B. FRD cần hành vi code / pattern hiện tại chưa có

| # | Vị trí spec | Spec ghi | Hành vi hiện tại | Ảnh hưởng / đề nghị |
|---|---|---|---|---|
| B1 | FRD EC-03 (dòng 348) | Lượt ghi < 1.000 PI chạy trong **một transaction** → lỗi thì không PI nào đổi value | Value lưu trên Solr — Solr không có transaction nhiều document. Thao tác hàng loạt đang có (`Set Label`) chia chunk 1.000, không rollback | Theo *Hành vi đã chốt* mục B1: ghi **một** update request Solr, không ghi bù. Lỗi giữa đường có thể để lại một phần PI đã đổi value — BA chấp nhận (câu 4, 30/11/2026) |
| B2 | FRD EC-01 (dòng 346) · S4 (dòng 379–387) | Job nền **treo** khi lỗi hạ tầng; thử lại 1 → 5 → 15 phút; trần 60 phút mỗi lần treo; resume từ con trỏ, **không ghi lại** lô đã commit; đếm OK / FAIL / SKIP | Pattern Sync Request (`trackers`) không có trạng thái treo. Consumer Report Sync thử lại mỗi **10 giây, không giới hạn**. Message giao lại thì **chạy lại cả chunk** | Theo *Hành vi đã chốt* mục B2: thử lại như consumer Report Sync, không treo, không trần; chunk giao lại chạy lại cả chunk. Lịch sử: chunk giao lại không ghi lại dòng (PI đã đúng value); có thể thiếu dòng khi chết giữa bước ghi value và ghi lịch sử, có thể trùng dòng khi thử lại sau lỗi Mongo — BA đã chấp nhận (*Đã chốt*, 30/11/2026). BA chấp nhận (câu 5, 30/11/2026) |
| B3 | FRD EC-02 (dòng 347) · EC-09 (dòng 354) | Trần 60 phút chỉ tính thời gian **ghi**; job chờ hiện như đang chạy, tiến độ 0 % | `trackers` chỉ dùng `PROCESSING` (như mapping field), không có mốc bắt đầu ghi | Theo *Hành vi đã chốt* mục B3: không có trần thời gian một lượt, không lưu mốc bắt đầu ghi — BA chấp nhận (câu 5, 30/11/2026) |
| B4 | FRD bảng bộ lọc (dòng 145) | Bộ lọc Number nhận số thập phân (number input, bước `any` từ FRD 1.3), kẹp về 0 – 1.000.000 | `rangeNumber` (`YnmCrudSearch`) **xóa dấu chấm** → chỉ số nguyên; `1.5` thành `15`, không báo lỗi | **Chốt BA 30/11/2026 (câu 3):** nhận số thập phân — `rangeNumber` + `allowDecimal` ([product-management `eca-tool.md` §E2](#dev-packages-dynamic-field-product-management-eca-tool)) |
| B5 | FRD bảng *Kiểu field & quy tắc nhận value* (dòng 87–98) | Luật value và thứ tự lỗi cố định, dùng chung cho ô bảng, popup, migration 07-F02 | Chưa có value PI nào được kiểm ở server; chưa có validator dùng chung | Theo *Hành vi đã chốt* mục B5: validator **chỉ ở FE** + bộ test case dùng chung; SL-API không kiểm. Chi tiết: [foundation §6.4](#dev-packages-dynamic-field-foundation-overview). BA chấp nhận (câu 6, 30/11/2026) |
| B6 | FRD BR-26 (dòng 318) | Lọc `Sync All Fields` chỉ trả request của mode đó | `filter-parser.js` coi mọi giá trị khác `only_labels` là all fields | Theo *Hành vi đã chốt* mục B6: giữ nhánh `all_fields`, chỉ thêm nhánh cho mode mới. Lọc `Sync All Fields` trả cả request mode mới — BA chấp nhận (câu 7, 30/11/2026) |
| B7 | FRD BR-24 (dòng 301) | Mode mới đi qua cổng lock Restricted Industries | `appliesIndustryLock` chỉ xét `all_fields` | Sửa 1 điều kiện: `appliesIndustryLock` xét `LOCKED_SYNC_MODES` = `ALL_FIELDS` + `ONLY_DYNAMIC_FIELDS` (quyết định D3), đã ghi trong [report-sync §6.2a](#dev-packages-dynamic-field-report-sync-overview) |

---

## C. Spec không nói — rủi ro sẵn có trong code tái dùng

| # | Spec liên quan | Rủi ro trong code hiện tại | Đề xuất |
|---|---|---|---|
| C1 | FRD EC-11, EC-12 (dòng 356–357) — giả định request luôn kết thúc `Synced` | Report Sync **không có trạng thái `Failed`**. Lỗi Solr / mạng → thử lại mỗi 10 giây, không giới hạn; prefetch 1 nên **chặn mọi request phía sau**. Lỗi vĩnh viễn (vd tên field sai) không bao giờ kết thúc. Mode mới gửi tên field lấy từ data → tăng khả năng gặp tên sai | Theo *Hành vi đã chốt*: giữ nguyên, không thêm chặn tên field. BA chấp nhận là rủi ro sẵn có (câu 8, 30/11/2026) |
| C2 | [02-F01 EC-07](https://git.portal.younetmedia.com/YNM/product-ai-docs/-/blob/feature/dynamic-field-dev/EcomHeat/specs/02-lock-industry-sync/02-F01-exclude-locked-industries-sync.md) · FRD EC-11 (`Status = Synced`) | Không có Redis tracking thì `Synced` đặt khi **message cuối** xong. Chunk trước bị giao lại sau đó → hiện `Synced` khi chưa ghi xong | Thừa hưởng, ngoài phạm vi. Thông báo BA |
| C3 | FRD BR-24 · [02-F01 BR-06](https://git.portal.younetmedia.com/YNM/product-ai-docs/-/blob/feature/dynamic-field-dev/EcomHeat/specs/02-lock-industry-sync/02-F01-exclude-locked-industries-sync.md) | SL-API không kiểm `sync_mode`. Giá trị sai / thiếu → gửi all fields nhưng **bỏ qua cổng lock** | Theo *Hành vi đã chốt*: giữ nguyên, không kiểm `sync_mode` ([report-sync §7 #4](#dev-packages-dynamic-field-report-sync-overview)). BA chấp nhận: hôm nay cổng lock có thể bị vượt (câu 8, 30/11/2026) |
| C4 | FRD BR-27 (dòng 326) | Có nguồn gửi thứ 2 vào cùng queue sync: Analysis Report đã approve (`ynm-ecomheat` `report-analyzer.worker.ts`), dùng `MAPPING_FIELDS` riêng, không có `labels` | **Chốt BA 30/11/2026 (câu 9):** có chép, như mapping — [report-sync `ynm-ecomheat.md`](#dev-packages-dynamic-field-report-sync-ynm-ecomheat) |

---

## Đã chốt — không cần nêu lại

| Spec | Lệch ban đầu | Kết quả |
|---|---|---|
| FRD BR-29 (dòng 333) · 02-F01 | 02-F01 chỉ có input industry + period, không nhắc danh sách field cập nhật | Xác nhận 25/11/2026: Sync industry chiều 1 chọn được field. Chốt đề xuất 27/11/2026 (Dev review): BR-29 là phụ thuộc ngoài, owner Data Team, không code App. BA có thể bổ sung câu chữ 02-F01. Chi tiết: [wsms-snapshot §4, §6](#dev-packages-dynamic-field-wsms-snapshot-overview) |
| FRD BR-19, BR-20 · US-03-AC-06 | Nơi lưu lịch sử thao tác chưa chốt; Dev đề xuất bảng MySQL ghi 2 pha | **Chốt BA 30/11/2026:** lưu ở audit log Mongo sẵn có của PI (`audit_log_headers` + `audit_log_values`), như luồng sửa PI hiện tại. Hệ quả BA chấp nhận theo hành vi audit log hiện có:<br>(1) lỗi giữa bước ghi value và ghi lịch sử → value đã đổi nhưng **thiếu dòng lịch sử**;<br>(2) lượt ghi ngay qua API: lịch sử hiện **trễ** trong popup chi tiết (audit log ghi bất đồng bộ qua `ecomheat.audit_log_event`; độ trễ [TBD - cần Dev xác nhận]);<br>(3) không chống trùng — event giao lại / thử lại sau lỗi Mongo có thể sinh **dòng lịch sử trùng**. Chống trùng, nếu cần, làm ở feature khác (ngoài scope).<br>Chi tiết: [social-listening-api.md §3.6](#dev-packages-dynamic-field-product-management-social-listening-api) |
| FRD bảng *Kiểu field & quy tắc nhận value* (dòng 87) | FRD không nêu độ chính xác lưu của value Number (dòng "15 chữ số có nghĩa" ở FRD 1.4-draft nhánh dev bị mất khi merge `fbc4825b`) | **Chốt 07/12/2026:** độ chính xác là ràng buộc kỹ thuật, **giữ ở tech spec**, FRD không cần ghi. Value Number lưu `double` — 15 chữ số có nghĩa (tính cả phần nguyên); value dài hơn vẫn nhận, chữ số vượt bị làm tròn khi lưu, không báo lỗi (`0.1234567890123456789` → `0.123456789012346`). Chi tiết: [foundation overview §6.5](#dev-packages-dynamic-field-foundation-overview) · [solr-schemas.md](#dev-packages-dynamic-field-foundation-solr-schemas) |
| FRD BR-21 (dòng 274), US-08 · PRD-07 S6 | FRD ghi "Dev / Data" mở / xóa field ở database | **Chốt 07/12/2026:** cung cấp API nội bộ `eca/dynamic-field-definitions` (`POST` tạo, `DELETE` xóa) để team khác tự tạo / xóa field, không qua Dev sửa DB. Luật BR-21 (chỉ xóa khi 0 PI giữ value) nằm trong API. QC nghiệm thu US-08 bằng cách gọi API. Chi tiết: [social-listening-api.md §4.8](#dev-packages-dynamic-field-product-management-social-listening-api) |
| FRD BR-25 · US-06-AC-07 | FRD không nêu trần 10.000 Product ID của super system admin | **Chốt 07/12/2026:** luật hiện có của codebase (`MAX_CHARACTER_SPECIFIC_PI`), giữ nguyên, FRD không cần nêu (mục A1) |
| FRD BR-21 (dòng 274), EC-10 (dòng 355) · US-07-AC-11 | FRD cho xóa field 0 value khi job nền đã chốt tập nhưng chưa ghi lô nào. API xóa trả `409 DYNAMIC_FIELD_JOB_RUNNING` khi field còn job chưa kết thúc | **Chốt 07/12/2026: chấp nhận** chặn xóa. EC-10 không xảy ra qua API; worker vẫn giữ nhánh `FAILED` cho race. QC dựng US-07-AC-11 bằng cách set `deleted_at` của field trong MySQL staging. Chi tiết: [social-listening-api.md §4.8](#dev-packages-dynamic-field-product-management-social-listening-api) |
| FRD EC-05 (dòng 350) · US-03-AC-11 | PI archive phải bị bỏ qua. PI bị archive đúng khe giữa bước đọc và bước ghi Solr vẫn nhận value và có dòng lịch sử (`_version_: 1` chỉ chặn PI đã xóa) | **Chốt 07/12/2026: chấp nhận.** PI archive trước bước đọc vẫn bị bỏ qua đúng EC-05. Chi tiết: [social-listening-api.md §3.6](#dev-packages-dynamic-field-product-management-social-listening-api) |
| FRD BR-20 · S4.2 | BR-20 không nêu trần số dòng lịch sử; S4.2 dùng 200 dòng làm điều kiện đo P95 | **Chốt 07/12/2026: chấp nhận** — `Action history` hiện tối đa 200 dòng mới nhất. Chi tiết: [social-listening-api.md §4.6](#dev-packages-dynamic-field-product-management-social-listening-api) |
| FRD BR-02, BR-17 | FRD không nêu ô `Progress` với user chỉ có quyền xem; code đang ẩn | **Chốt 07/12/2026: giữ ẩn** ô `Progress` khi thiếu `Can edit product item`. `Edit Mode` vẫn theo BR-02: disable + alert `perm.viewOnly`. Chi tiết: [eca-tool.md §E5](#dev-packages-dynamic-field-product-management-eca-tool) |
| PRD-07 · FRD 07-F01 — phạm vi quốc gia | PRD / FRD không nhắc tới quốc gia. VN và TH là 2 tool riêng, dữ liệu riêng | **Chốt 07/12/2026:** đợt 1 **chỉ release VN**. Danh sách dynamic field **có thể khác nhau giữa các quốc gia**: 4 field go-live là của VN, TH có thể dùng field khác. TH có trong phạm vi không: câu 11. Chi tiết: [architecture.md §2 *Quốc gia*](#dev-architecture) |

---

## Câu hỏi cần BA / PM trả lời

**BA đã trả lời câu 1 – 10 (30/11/2026); câu 11 còn mở, không chặn đợt 1.** Câu không nêu riêng (5, 6, 7, 8): chốt theo luật hiện có của field mapping.

| # | Câu hỏi | Mục | Status |
|---|---|---|---|
| 1 | Sửa BR-25 theo trần UI hiện tại (5.000 / 10.000 Product ID)? | A1 | Chốt 30/11/2026: **Chấp nhận** — theo code (5.000 / 10.000). BR-25 đã sửa 5.000 ở FRD 1.4 |
| 2 | Code xác minh: tuần tính lại chụp lại thông tin PI (và value dynamic field). Sửa câu chữ BR-28 dòng 332 và US-09-AC-05 theo hành vi này? | A2 | Chốt 30/11/2026: **Chấp nhận** — dynamic field thuộc field mapping, đi như mapping. BA sửa BR-28 dòng 332, US-09-AC-05 |
| 3 | Bộ lọc Number của dynamic field chỉ nhận số nguyên, có dấu phẩy ngăn hàng nghìn như `Sell Price` (gõ `1.5` thành `15`)? | A3 + B4 | Chốt 30/11/2026: **Không** — bộ lọc nhận số thập phân (`1.5` giữ nguyên). Thành việc thêm: `rangeNumber` + `allowDecimal` |
| 4 | EC-03: lượt < 1.000 PI không all-or-nothing — lỗi giữa đường có thể đổi một phần PI? | B1 | Chốt 30/11/2026: **Chấp nhận** — giữ hành vi hiện tại. BA sửa EC-03 |
| 5 | EC-01, EC-02: bỏ trạng thái treo, giãn cách 1 → 5 → 15 phút, 2 trần 60 phút; số OK / FAIL có thể đếm 2 lần khi chunk bị giao lại; job có thể `DONE` sớm → toast kết quả hiện trước khi ghi xong (US-07-AC-03)? | B2, B3 | Chốt 30/11/2026: **Chấp nhận** — theo luật hiện có. BA sửa EC-01, EC-02, US-07-AC-03 |
| 6 | Value chỉ kiểm ở FE, server không kiểm? | B5 | Chốt 30/11/2026: **Chấp nhận** — như field mapping hiện có, kiểm ở FE |
| 7 | BR-26: lọc `Sync All Fields` trả cả request `Sync Only Segmentation`? | B6 | Chốt 30/11/2026: **Chấp nhận** — giữ `filter-parser.js` hiện có. BA sửa BR-26 |
| 8 | Ghi nhận C1 – C3 là rủi ro sẵn có, ngoài phạm vi 07-F01? | C1 – C3 | Chốt 30/11/2026: **Chấp nhận** — rủi ro sẵn có, ngoài phạm vi |
| 9 | Analysis Report đã approve không chép value dynamic field? | C4 | Chốt 30/11/2026: **Không** — Analysis Report **chép** value dynamic field như mapping. Thành việc thêm ở `ynm-ecomheat`. BA bổ sung BR |
| 10 | EC-11: câu trong ngoặc "period đó PI không có doanh số" không đúng với PIW — weekly vẫn ghi record `sold = 0`. Sửa thành "PI chưa có record PIW / PIM ở period đã chọn" (bỏ phần giải thích doanh số)? Hành vi SKIP theo BR-23 không đổi | — | Chốt 30/11/2026: **Đã kiểm code** — SKIP giống hệt mapping, không đổi tech spec. BA sửa câu trong ngoặc EC-11 |
| 11 | 07-F01 có áp dụng cho EcomHeat Thái Lan không? Nếu có: (1) TH dùng những dynamic field nào; (2) TH chưa có lock industry (02-F01) thì `Sync Only Segmentation` xử lý thế nào? | — | [TBD - cần BA xác nhận] — không chặn đợt 1 (chỉ VN) |

**Còn lại: BA sửa câu chữ FRD** theo cột *FRD bị ảnh hưởng* ở bảng *Hành vi đã chốt* — không chặn implement. Tới khi sửa xong, các AC sau không pass được theo câu chữ FRD hiện tại: US-04-AC-08, US-05-AC-05, US-06-AC-08, US-07-AC-03, US-07-AC-06, US-07-AC-07, US-07-AC-08, US-07-AC-14, US-09-AC-05.

---

## Change Log

| Version | Date | Author | Mô tả |
|---|---|---|---|
| 1.1 | 07/12/2026 | tanhtt + Claude (AI) | A1: FRD 1.4 (01/12/2026) đã sửa BR-25 / US-06-AC-07 thành trần 5.000 Product ID → bỏ US-06-AC-07 khỏi danh sách AC chưa pass.<br>*Đã chốt — không cần nêu lại* thêm 8 mục (07/12/2026): (1) trần 10.000 của super system admin là luật codebase, giữ nguyên; (2) độ chính xác value Number 15 chữ số có nghĩa giữ ở tech spec, FRD không ghi; (3) team khác tạo / xóa field qua API nội bộ `eca/dynamic-field-definitions`, thay "Dev / Data" sửa DB; (4) chặn xóa field khi còn job nền; (5) chấp nhận race archive giữa bước đọc và ghi; (6) lịch sử tối đa 200 dòng; (7) giữ ẩn ô `Progress` với user chỉ xem; (8) đợt 1 chỉ release VN, danh sách field có thể khác nhau giữa các quốc gia. Thêm câu hỏi 11 (phạm vi TH). |
| 1.0 | 30/11/2026 | tanhtt + Claude (AI) | Danh sách lệch code ↔ business specs 07-F01 (khảo sát code 25–27/11/2026): 3 mục A, 7 mục B, 4 mục C, 10 câu hỏi BA / PM.<br>(1) *Hành vi đã chốt* (BA 30/11/2026): dynamic field là field mapping → theo luật / hành vi hiện có của mapping. Làm thêm: bộ lọc Number nhận số thập phân, kẹp số âm về `0` (A3 + B4); Analysis Report đã approve chép value dynamic field (C4); lock plan cho mode mới (B7).<br>(2) Xác minh code: tuần tính lại chụp lại thông tin PI (A2); EC-11 SKIP giống mapping; Sync industry = `jobs/loader` → `services/load-data-by-message-queue` (BR-29, phụ thuộc Data Team).<br>(3) *Đã chốt*: lịch sử BR-19 lưu audit log Mongo sẵn có, không chống trùng — chấp nhận thiếu dòng, trễ vài giây (đường API), trùng dòng khi giao lại.<br>(4) BA đã trả lời đủ 10 câu; còn lại BA sửa câu chữ FRD theo cột *FRD bị ảnh hưởng*. Tên UI theo FRD 1.3: `Sync Only Segmentation`. |

---

<a id="dev-tech-review"></a>

# Phần 19 — Tech review

> Nguồn: [_tech_review.md](https://git.portal.younetmedia.com/YNM/product-ai-docs/-/blob/feature/dynamic-field-dev/EcomHeat/specs/07-dynamic-field/technical-specs/_tech_review.md)

# Tech Spec Detail Review — 07-dynamic-field

| Thuộc tính | Giá trị |
|-----------|---------|
| Path | `EcomHeat/specs/07-dynamic-field` |
| Tech root | `technical-specs/` |
| Layout | `TDU` |
| Ngày | `07/12/2026` |
| Phạm vi FRD | `07-F01` — Dynamic Field on Product Management & Sync (FRD 1.7, PRD-07 1.11). 07-F02 chưa có FRD — ngoài phạm vi |
| TDU (TDU) | `packages/dynamic-field-foundation` · `packages/dynamic-field-product-management` · `packages/dynamic-field-report-sync` · `packages/dynamic-field-wsms-snapshot` |
| Reviewer | Claude (AI) — skill `yn-dev-tech-spec-review-detail` |

> Sinh bởi skill `yn-dev-tech-spec-review-detail`. Không thay technical spec review PASS/FAIL (`yn-tech-spec-review`).

---

## 0. Run Manifest (bắt buộc)

**Mode:** `full`

**Inventory:** US: 9 · AC: 77 · BR: 29 · EC: 16 (tổng 131 ID) · Nguồn: PRD 1 · FRD 1 · architecture 1 · child 10 (+ 4 `overview.md`, `README.md`, `_code-vs-business-gaps.md`)

| Step | Trạng thái | Evidence |
|------|------------|----------|
| 0 Resolve target | DONE | `spec_path=EcomHeat/specs/07-dynamic-field`, `tech_root=technical-specs/`, `Layout=TDU` |
| 0b Chọn mode | DONE | `full` — user yêu cầu |
| 1a Inventory nguồn + ID | DONE | FRD 1.7: US-01 → US-09 · AC 9 + 5 + 11 + 10 + 8 + 11 + 14 + 3 + 6 = 77 · BR-01 → BR-29 · EC-01 → EC-16. Tech: 4 package, ma trận README đủ, không TDU orphan. Chưa gán status ở bước này |
| 1b Gate (đọc full-run-gates) | DONE | đã đọc `references/full-run-gates.md` |
| 2a §1–§3 | DONE | nguồn luồng: `architecture.md` root |
| 2b §4 Coverage (= inventory) | DONE | 131 hàng = 131 ID |
| 2c §5 Performance (7/7) | DONE | 7 hàng, 0 GAP |
| 2d §6 blockers + §6b Candidate | DONE | §6: 2 mục · §6b: 5 mục |
| 3 AskQuestion | N/A | Chạy không tương tác: mục chưa chắc lấy status thận trọng, liệt kê ở cuối §6 |
| 4 Ghi file + script structure | DONE | `technical-specs/_tech_review.md`; `check-tech-review-structure.sh` exit 0 |

**Invalid nếu:** xem `references/full-run-gates.md`.

---

## 1. Vấn đề

ECI Data (~11 người) dùng nhóm label cho thuộc tính đơn trị của Product Item (nhóm Pack Size ~900 label). Hệ thống không chặn một PI gắn > 1 label cùng nhóm. QC mất ~nửa ngày / nhóm, vẫn sót. Label không ép kiểu nên không lọc được theo khoảng giá trị.

Product xuất report phải convert label thành cột đơn trị: khoảng 200 PI lỗi / category / đợt, truy lỗi mất 1–2 giờ / đợt.

---

## 2. Giải pháp

Thêm **dynamic field** (UI: Segmentation) kiểu Number / Text; mỗi PI giữ tối đa 1 value / field. ECI xem, lọc, gắn, gỡ value từng PI hoặc hàng loạt ≤ 50.000 PI; lượt ≥ 1.000 PI chạy nền. Value xuống PIW / PIM qua Sync Mode mới và các luồng đang chạy.

Định nghĩa field ở MySQL, value ở Solr theo pattern `<dynamicField>` nên mở field không cần release. Dynamic field đi theo luật field mapping (chốt BA 30/11/2026); chỗ lệch FRD ghi ở `_code-vs-business-gaps.md`.

---

## 3. Tổng quan luồng chạy

Nguồn chính: `technical-specs/architecture.md`.

**1. Foundation** (trigger: deploy, ship trước)
- Solr: 2 pattern `<dynamicField>` trên 4 configset PI và PIW / PIM.
- MySQL: bảng định nghĩa field, seed 4 field, 2 quyền `eca/dynamic-field-definitions` (`create` / `delete-any`), gán role sau.

**2. Vòng đời field** (trigger: team khác gọi API nội bộ)
- Tạo: chặn trùng `code` → insert → field hiện ở 5 chỗ BR-04 từ lần nạp kế tiếp.
- Xóa: còn job trên field → `409`; còn PI giữ value → `409` (VN và TH mỗi deployment tự kiểm); 0 PI → xóa mềm, soft commit, đếm lại, có value chen giữa thì hoàn tác. Không re-index.

**3. Product Management** (trigger: user trên `eca-tool`)
- 5 path mới qua hook `authorize-dynamic-field-permission`.
- Ghi 1 PI / < 1.000 PI: đọc Solr → diff → atomic update (`_version_: 1`, `commitWithin=1000`) → event audit log Mongo.
- ≥ 1.000 PI: tracker `PROCESSING` + chunk 200 ID vào queue → worker `ynm-ecomheat` ghi Solr, audit log, cộng đếm → `DONE` / `FAILED`. FE poll 30 giây rồi hiện toast.

**4. Report Synchronization** (trigger: user tạo request, hoặc Analysis Report được approve)
- `Sync Only Segmentation` gửi danh sách dynamic field; `Sync All Fields` gửi mapping + `labels` + dynamic field. Cả hai qua cổng lock.
- Consumer `ynm-eca` chỉ ghi record PIW / PIM đã có → callback `synced`.
- Analysis Report gửi thêm dynamic field, không `labels`, không cổng lock.

**5. WS/MS snapshot** (trigger: job theo lịch)
- Job đọc thêm value từ PI, ghi nguyên doc PIW / PIM. Sync industry: Data Team tự chỉ định field.

Khi bất thường: job nền và consumer sync thử lại không giới hạn (chốt B2, C1); theo dõi qua log.

---

## 4. Coverage theo FRD & User Story

Quy ước **full:** mỗi ID inventory đúng một hàng.

**Viết tắt evidence** (từ `technical-specs/`):
- `arch` = `architecture.md` · `gaps` = `_code-vs-business-gaps.md`
- `fd/ov`, `fd/mig`, `fd/solr` = `packages/dynamic-field-foundation/` `overview.md`, `sl-api-migrates.md`, `solr-schemas.md`
- `pm/ov`, `pm/api`, `pm/fe`, `pm/wk` = `packages/dynamic-field-product-management/` `overview.md`, `social-listening-api.md`, `eca-tool.md`, `ynm-ecomheat.md`
- `rs/ov`, `rs/api`, `rs/fe`, `rs/eca`, `rs/ynm` = `packages/dynamic-field-report-sync/` `overview.md`, `social-listening-api.md`, `eca-tool.md`, `ynm-eca.md`, `ynm-ecomheat.md`
- `ws/ov`, `ws/eca` = `packages/dynamic-field-wsms-snapshot/` `overview.md`, `ynm-eca.md`

**Lệch FRD, BA đã chấp nhận:** chấm theo độ rõ của hành vi đã chốt trong `gaps`, không tính là gap.

### 07-F01 — Dynamic Field on Product Management & Sync

Tech spec folder: `technical-specs/packages/` (4 TDU theo ma trận README) · `architecture.md` riêng FRD: không — optional · Child: 10 file ở danh sách viết tắt

#### User Stories

| ID | Kỳ vọng (rút từ FRD) | Tech spec cover | Evidence (file §) | TDU | Ghi chú |
|----|----|----|----|----|----|
| US-01 | Xem cột segmentation + chi tiết PI | COVERED | `pm/fe` §E1–§E5 · `pm/api` §3.1, §4.1, §4.6 | product-management · report-sync |  |
| US-02 | Lọc PI theo segmentation | COVERED | `pm/api` §4.2 · `pm/fe` §E2 Filter · `fd/solr` §3.3, §4.2 | product-management · foundation |  |
| US-03 | Gắn / sửa / gỡ value từng PI | COVERED | `pm/api` §3.1, §3.5, §3.6, §4.3 · `pm/fe` §E2 Ô value | product-management |  |
| US-04 | Gắn value hàng loạt | COVERED | `pm/api` §3.6, §4.4, §4.5 · `pm/wk` §4.1, §4.4 · `pm/fe` §E2 Popup | product-management |  |
| US-05 | Gỡ value hàng loạt | COVERED | như US-04 | product-management |  |
| US-06 | Sync Mode `Sync Only Segmentation` | COVERED | `rs/ov` §6 · `rs/api` §4.1–§4.3 · `rs/fe` §E2–§E6 · `rs/eca` §4.1 · `pm/api` §3.1, §4.1 | report-sync | Log lý do skip = lock: `rs/api` §4.2 (thêm 07/12/2026, §6 #2) |
| US-07 | Job nền từ 1.000 PI | COVERED | `pm/wk` §4.1–§4.4 · `pm/api` §4.5, §4.7 · `pm/fe` §E2 Ô `Progress` | product-management | Điều kiện `DONE` đã thống nhất `chunk_done ≥ chunk_total` (sửa 07/12/2026, §6 #1) |
| US-08 | Vòng đời field ở tầng dữ liệu | COVERED | `fd/mig` §4.1 · `fd/solr` §4.1 · `pm/api` §4.8 · `pm/fe` §C4 | foundation · product-management | Team khác tạo / xóa field qua API nội bộ (`gaps` *Đã chốt*) |
| US-09 | Value dynamic field qua luồng PIW / PIM đang chạy | COVERED | `rs/api` §4.1 · `rs/ynm` · `ws/eca` C3–C4, C6, C7 #1 · `ws/ov` §4, §6 | report-sync · wsms-snapshot |  |

#### Acceptance Criteria

| ID | Kỳ vọng (rút từ FRD) | Tech spec cover | Evidence (file §) | TDU | Ghi chú |
|----|----|----|----|----|----|
| US-01-AC-01 | Cột segmentation mặc định ẩn | COVERED | `pm/fe` §C4 (merge `checked: false`), §E2 | product-management |  |
| US-01-AC-02 | Apply / Cancel Column picker, lưu qua nạp lại | COVERED | `pm/fe` §E2 Cột + Column picker | product-management |  |
| US-01-AC-03 | Thứ tự cột sau `Label`, trước `AI Standard Category`, theo thứ tự tạo | COVERED | `pm/fe` §E2 · `fd/mig` §4.1 (`id` = thứ tự tạo) | product-management · foundation |  |
| US-01-AC-04 | Ô value hiện đúng như lưu | COVERED | `pm/fe` §E2 · `fd/solr` §3.3 · `fd/ov` §6.5 | product-management |  |
| US-01-AC-05 | Popup `Segmentation detail`: `Current values` + `Action history` | COVERED | `pm/api` §4.6 · `pm/fe` §E2 Popup chi tiết · `pm/wk` §4.4 *Index Mongo* | product-management | API trả ≤ 200 dòng — §6b #5 (đã chấp nhận) |
| US-01-AC-06 | PI chưa có lịch sử → `detail.noHistory` | COVERED | `pm/fe` §E2 Popup chi tiết | product-management |  |
| US-01-AC-07 | Chế độ chỉ xem | COVERED | `pm/fe` §E5 | product-management |  |
| US-01-AC-08 | Lỗi nạp danh sách PI / field (EC-08) | COVERED | `pm/fe` §C5 · `rs/fe` §C5, §E6 *Lỗi nạp field* | product-management · report-sync | 5 dòng Product Management + 1 dòng popup sync |
| US-01-AC-09 | Lỗi mở chi tiết (EC-16) | COVERED | `pm/fe` §C5 · `pm/api` §4.6 | product-management |  |
| US-02-AC-01 | Scenario Outline điều kiện lọc 1 field | COVERED | `pm/api` §4.2 · `pm/fe` §E2 Filter · `fd/solr` §4.2, §6 | product-management · foundation | Lệch FRD, BA đã chấp nhận (`gaps` A3 + B4): ô text có dấu phẩy ngăn hàng nghìn; kết quả lọc khớp FRD |
| US-02-AC-02 | `Only items without a value` khóa ô của chính field | COVERED | `pm/fe` §E2 Filter | product-management |  |
| US-02-AC-03 | AND giữa các điều kiện | COVERED | `pm/api` §4.2 (`setFqParams`) | product-management |  |
| US-02-AC-04 | Chip + `Remove All` + chấm cam | COVERED | `pm/fe` §E2 Filter | product-management |  |
| US-02-AC-05 | Đổi bộ lọc hủy lựa chọn PI | COVERED | `pm/fe` §E2 Filter (BR-08), §E3 | product-management |  |
| US-03-AC-01 | Kiểm value theo kiểu field khi lưu | COVERED | `pm/fe` §E2 Validator · `fd/ov` §6.4 | product-management · foundation | Lệch FRD, BA đã chấp nhận (`gaps` B5): chỉ FE kiểm value |
| US-03-AC-02 | Lưu (`Enter` / blur) và hủy (`Esc`) | COVERED | `pm/fe` §E2 Ô value | product-management |  |
| US-03-AC-03 | Để trống rồi lưu = gỡ value | COVERED | `pm/api` §4.3 (`set: null`) · `pm/wk` §4.4 (bỏ `required`) | product-management |  |
| US-03-AC-04 | Ô đang lỗi kiểm lại sau mỗi lần sửa | COVERED | `pm/fe` §E2 Ô value | product-management |  |
| US-03-AC-05 | Value không đổi thì không ghi | COVERED | `pm/fe` §E2 · `pm/api` §4.3 bước 4 | product-management |  |
| US-03-AC-06 | Mỗi lần value đổi ghi 1 dòng lịch sử | COVERED | `pm/api` §3.6, §4.3 bước 5–6 · `pm/wk` §4.4 | product-management | Lệch FRD, BA đã chấp nhận (`gaps` *Đã chốt*): thiếu / trễ / trùng dòng khi lỗi |
| US-03-AC-07 | Hai người cùng sửa một ô — last-write-wins | COVERED | `pm/wk` §4.1 · `pm/api` §4.3 | product-management |  |
| US-03-AC-08 | Quyền sửa bị gỡ giữa phiên | COVERED | `pm/fe` §E5 | product-management | `eca-tool` nạp lại `permissions` khi tải layout (`DashboardLayout/store/saga.js` dòng 88) → nhánh nạp lại trang đạt |
| US-03-AC-09 | Server từ chối request ghi khi thiếu quyền | COVERED | `pm/api` §3.1, §5 (403) · `fd/mig` §4.4 | product-management · foundation |  |
| US-03-AC-10 | Lưu 1 PI lỗi → giữ ô sửa (EC-14) | COVERED | `pm/fe` §C5 · `pm/api` §4.3 | product-management |  |
| US-03-AC-11 | Lưu trên PI vừa xóa / archive (EC-05) | COVERED | `pm/api` §4.3 bước 3, bước 5 (`409`), §5 · `fd/solr` §3.2 | product-management | Race archive giữa đọc và ghi: §6b #4 (đã chấp nhận) |
| US-04-AC-01 | Kiểm field + value popup `Set Segmentation` | COVERED | `pm/fe` §E2 Popup | product-management | Lệch FRD, BA đã chấp nhận (`gaps` B5) |
| US-04-AC-02 | Nút hàng loạt disable khi chưa chọn PI | COVERED | `pm/fe` §E2 Popup | product-management |  |
| US-04-AC-03 | Chọn toàn bộ PI khớp bộ lọc trong trần 50.000 | COVERED | `pm/fe` §E2 (`MASSIVE_UPDATE_LIMIT`) · `pm/api` §4.5 | product-management |  |
| US-04-AC-04 | Xem trước số PI bị ghi đè | COVERED | `pm/api` §4.4 · `pm/fe` §C5 | product-management |  |
| US-04-AC-05 | Lượt < 1.000 PI ghi ngay, ghi đè | COVERED | `pm/api` §4.5 bước 2 | product-management |  |
| US-04-AC-06 | Lịch sử chỉ cho PI có value đổi | COVERED | `pm/api` §3.6, §4.5 bước 2.1–2.3 · `pm/wk` §4.1 bước 4–6, §6 *Lượt thường* | product-management |  |
| US-04-AC-07 | Số PI khớp bộ lọc đổi khi popup mở (EC-06) | COVERED | `pm/api` §4.4, §4.5 bước 1 | product-management |  |
| US-04-AC-08 | Lượt < 1.000 PI lỗi giữa đường (EC-03) | COVERED | `pm/api` §4.5 bước 2 | product-management | Lệch FRD, BA đã chấp nhận (`gaps` B1) |
| US-04-AC-09 | Đếm số PI bị ghi đè lỗi (EC-15) | COVERED | `pm/fe` §C5 | product-management |  |
| US-04-AC-10 | Lượt ghi ngay có PI xóa / archive | COVERED | `pm/api` §4.5 bước 2 (`skipped`), bước 2.2 · §3.6 | product-management |  |
| US-05-AC-01 | Kiểm field popup `Clear Segmentation value` | COVERED | `pm/fe` §E2 Popup | product-management |  |
| US-05-AC-02 | Đếm số PI thật sự mất value | COVERED | `pm/api` §4.4 (`OR` nhiều field) | product-management |  |
| US-05-AC-03 | 0 PI mất value → `clear.nothing`, disable | COVERED | `pm/api` §4.4 · `pm/fe` §E2 Popup | product-management |  |
| US-05-AC-04 | Gỡ xong field về trống, mỗi field 1 dòng lịch sử | COVERED | `pm/api` §3.6 (1 message / PI × field), §4.5 · `pm/wk` §4.1 bước 6 | product-management |  |
| US-05-AC-05 | Lượt gỡ < 1.000 PI lỗi giữa đường (EC-03) | COVERED | `pm/api` §4.5 bước 2 | product-management | Lệch FRD, BA đã chấp nhận (`gaps` B1) |
| US-05-AC-06 | Số PI khớp bộ lọc đổi khi popup mở | COVERED | `pm/api` §4.4, §4.5 | product-management |  |
| US-05-AC-07 | Đếm số PI mất value lỗi | COVERED | `pm/fe` §C5 | product-management |  |
| US-05-AC-08 | Lượt gỡ ghi ngay có PI xóa / archive | COVERED | `pm/api` §4.5 bước 2 | product-management |  |
| US-06-AC-01 | Radio `Sync Mode` 3 lựa chọn, `sync.modeNote` + tooltip `sync.modeNoteTip`, `ⓘ` cạnh từng mode, không còn `ⓘ` chung | COVERED | `rs/fe` §E2 (tooltip từng mode, tooltip ghi chú lock), §E6 *Smoke popup* | report-sync |  |
| US-06-AC-02 | Chỉ cập nhật value segmentation | COVERED | `rs/api` §4.1 · `rs/eca` §4.1 | report-sync |  |
| US-06-AC-03 | Ghi value tại lúc lượt sync chạy | COVERED | `rs/eca` §4.1 · `rs/ov` §5 | report-sync |  |
| US-06-AC-04 | PI chưa có record → SKIP (EC-11) | COVERED | `rs/eca` §4.1 điều kiện 4, §6 | report-sync |  |
| US-06-AC-05 | Cổng lock Restricted Industries | COVERED | `rs/api` §4.2 (`LOCKED_SYNC_MODES`) · `rs/ov` §6, §6.2 | report-sync |  |
| US-06-AC-06 | Toàn bộ record bị lock SKIP (EC-12) | COVERED | `rs/api` §4.2 Map BR | report-sync | Log lý do skip = lock: `rs/api` §4.2 (thêm 07/12/2026, §6 #2) |
| US-06-AC-07 | Cách chọn PI không đổi, trần Product ID | COVERED | `rs/fe` §C1, §C6 · `rs/ov` §7 #3 | report-sync | Trần 5.000 khớp FRD; 10.000 của super system admin theo `gaps` A1 |
| US-06-AC-08 | Lọc danh sách theo `Sync Mode` | COVERED | `rs/api` §4.3 · `rs/fe` §E2 | report-sync | Lệch FRD, BA đã chấp nhận (`gaps` B6) |
| US-06-AC-09 | Cột `Sync Mode` sau `Title`, request cũ đúng mode | COVERED | `rs/fe` §E2, §E3 | report-sync |  |
| US-06-AC-10 | Hai mode cùng ghi một record (EC-13) | COVERED | `rs/eca` §4.1, §6 | report-sync |  |
| US-06-AC-11 | Tooltip `ⓘ` từng mode nêu field được cập nhật; `Sync Only Segmentation` liệt kê mọi segmentation đang mở theo BR-04 | COVERED | `rs/fe` §C2, §E2 *Tooltip `ⓘ` cạnh từng mode*, §E3, §E4, §E6 *Tooltip từng mode* · `pm/api` §4.1 | report-sync |  |
| US-07-AC-01 | Ngưỡng 1.000 PI | COVERED | `pm/api` §3.4 (`SYNC_THRESHOLD`), §4.5 | product-management |  |
| US-07-AC-02 | Job bắt đầu: toast, ô `Progress` tăng | COVERED | `pm/fe` §E2 Popup, Ô `Progress` | product-management |  |
| US-07-AC-03 | Job xong: toast `job.done*`, gỡ khỏi `Progress` | COVERED | `pm/wk` §4.1 bước 8 · `pm/fe` §E2 Ô `Progress` | product-management | Lệch FRD, BA đã chấp nhận (`gaps` B2).  |
| US-07-AC-04 | Job chạy tới hết bất kể màn hình | COVERED | `pm/wk` §3.2 | product-management |  |
| US-07-AC-05 | Không có thao tác hủy job | COVERED | `pm/wk` §1.2 | product-management |  |
| US-07-AC-06 | Lỗi hạ tầng: treo rồi chạy tiếp (EC-01) | COVERED | `pm/wk` §4.2 | product-management | Lệch FRD, BA đã chấp nhận (`gaps` B2) |
| US-07-AC-07 | Treo quá trần treo → `Failed` | COVERED | `pm/wk` §4.2 | product-management | Lệch FRD, BA đã chấp nhận (`gaps` B2) |
| US-07-AC-08 | Quá trần một lượt (EC-02) | COVERED | `pm/wk` §4.2 · `pm/ov` §5 | product-management | Lệch FRD, BA đã chấp nhận (`gaps` B3) |
| US-07-AC-09 | PI xóa / archive khi job ghi tới (EC-05) | COVERED | `pm/wk` §4.1 bước 3, bước 5 (`409`), *Failure handling* | product-management | Điều kiện `DONE` đã thống nhất `chunk_done ≥ chunk_total` (sửa 07/12/2026, §6 #1) |
| US-07-AC-10 | Chạm trần job song song (EC-09) | COVERED | `pm/wk` §4.3, §6 · `pm/ov` §5 · `arch` §6 | product-management | Job chờ là `PROCESSING` 0 %, như mapping field; không trần một lượt (B3) |
| US-07-AC-11 | Field bị xóa trước lô đầu (EC-10) | COVERED | `pm/wk` §4.1 bước 1–2 + *Đếm cho toast* · `pm/fe` §E2 | product-management | Có nhánh worker; qua API xóa thì bị chặn `409` trước — §6b #2 (đã chấp nhận) |
| US-07-AC-12 | Quyền sửa bị gỡ sau khi chốt (EC-07) | COVERED | `pm/api` §3.1 · `pm/fe` §E5 | product-management |  |
| US-07-AC-13 | Job ghi đè value sửa tay (EC-04) | COVERED | `pm/wk` §4.1 Last-write-wins | product-management |  |
| US-07-AC-14 | Job treo lại sau khi resume (EC-01) | COVERED | `pm/wk` §4.2 | product-management | Lệch FRD, BA đã chấp nhận (`gaps` B2) |
| US-08-AC-01 | Field mới mở hiện ở cả 4 chỗ + tooltip Sync Mode | COVERED | `fd/mig` §4.1 · `fd/solr` §4.1 · `pm/api` §4.1, §4.8 *Tạo field* · `pm/fe` §C4 · `rs/fe` §E3, §E6 *Vòng đời field* | foundation · product-management |  |
| US-08-AC-02 | Field còn value thì không xóa được | COVERED | `fd/mig` §4.1 *Xóa field* · `pm/api` §4.8 *Xóa field* bước 2–7, §5 (`409 DYNAMIC_FIELD_HAS_VALUES`, `409 DYNAMIC_FIELD_JOB_RUNNING`) | foundation · product-management |  |
| US-08-AC-03 | Xóa field 0 value, giữ snapshot + lịch sử | COVERED | `pm/api` §4.6 bước 4, §4.8 *Xóa field* bước 5 · `fd/mig` §4.1 · `pm/fe` §C4 · `rs/fe` §E3, §E6 | foundation · product-management · report-sync |  |
| US-09-AC-01 | `Sync All Fields` ghi value cùng mapping, labels | COVERED | `rs/api` §4.1 · `rs/eca` §6 | report-sync |  |
| US-09-AC-02 | `Sync All Fields` bị lock SKIP giữ cả value | COVERED | `rs/api` §4.2 | report-sync |  |
| US-09-AC-03 | `Sync Only Labels` không chạm dynamic field | COVERED | `rs/api` §4.1 (`['labels']`) | report-sync |  |
| US-09-AC-04 | Job WS/MS chụp value vào kỳ mới | COVERED | `ws/eca` C3, C4 (O1), E5 | wsms-snapshot |  |
| US-09-AC-05 | Tuần tính lại không chụp lại value | COVERED | `ws/eca` C6, C7 #1 · `gaps` A2, câu 2 | wsms-snapshot | Lệch FRD, BA đã chấp nhận (`gaps` A2) |
| US-09-AC-06 | Sync industry chép value khi được chỉ định | COVERED | `ws/ov` §4 *Phụ thuộc ngoài* E1, E1b, E2 · §6 | wsms-snapshot | Phụ thuộc ngoài Data Team — điều kiện QC |

#### Business Rules

| ID | Kỳ vọng (rút từ FRD) | Tech spec cover | Evidence (file §) | TDU | Ghi chú |
|----|----|----|----|----|----|
| BR-01 | Quyền xem `Can view product item management` | COVERED | `pm/api` §3.1 · `pm/fe` §E5 · `fd/mig` §4.4 | product-management · foundation | Hook `authorize-dynamic-field-permission` — `read-any` |
| BR-02 | Quyền sửa; server từ chối; mất quyền giữa phiên | COVERED | `pm/api` §3.1, §5 · `pm/fe` §E5 · `fd/mig` §4.4 | product-management · foundation | Hook `authorize-dynamic-field-permission` — `update-any` |
| BR-03 | Bật / tắt cột, 2 nhóm (`System columns` / `Segmentation`), lưu, thứ tự cố định | COVERED | `pm/fe` §C4, §E2 | product-management |  |
| BR-04 | Một nguồn danh sách field cho **5 chỗ** (gồm tooltip `Sync Only Segmentation`), sort thứ tự tạo, không cần release | COVERED | `fd/mig` §4.1 · `fd/solr` §4.1 · `pm/api` §3.1, §4.1, §4.8 · `rs/fe` §E3 · `rs/ov` §2, §6.2a · `rs/ynm` §2 | foundation · product-management · report-sync | 5 chỗ; hook nhận thêm quyền tạo sync request |
| BR-05 | Hiển thị `field.notSet` / đúng như lưu | COVERED | `pm/fe` §E2 · `fd/ov` §6.5 | product-management |  |
| BR-06 | Điều kiện lọc: khoảng (thập phân, không làm tròn), chứa chuỗi, chưa có value | COVERED | `pm/api` §4.2 · `pm/fe` §E2 Filter · `fd/solr` §3.3, §4.2 · `fd/ov` §6.3 | product-management · foundation | Lệch FRD, BA đã chấp nhận (`gaps` A3 + B4) |
| BR-07 | AND giữa điều kiện; PI trống bị loại; chip | COVERED | `pm/api` §4.2 · `pm/fe` §E2 | product-management |  |
| BR-08 | Đổi bộ lọc hủy lựa chọn PI | COVERED | `pm/fe` §E2 Filter | product-management |  |
| BR-09 | Lưu ô value (`Enter` / blur / `Esc`), `toast.updated` | COVERED | `pm/fe` §E2 · `pm/api` §4.3 | product-management |  |
| BR-10 | Chặn value sai; kiểm lại khi sửa; không đổi thì không ghi | COVERED | `pm/fe` §E2 · `pm/api` §3.6 *So value*, §4.3 bước 4, §4.5 bước 2.1 · `pm/wk` §4.1 bước 4 · `fd/ov` §6 | product-management · foundation | Lệch FRD, BA đã chấp nhận (`gaps` B5) |
| BR-11 | Hai cách chọn PI, trần 50.000 | COVERED | `pm/fe` §E2 Popup · `pm/api` §4.5 | product-management |  |
| BR-12 | Chốt tập PI lúc xác nhận; xóa lựa chọn | COVERED | `pm/api` §4.5 bước 1 · `fd/mig` §4.3 | product-management |  |
| BR-13 | Một lượt = một field, một value, ghi đè | COVERED | `pm/api` §4.5 · `pm/wk` §4.1 | product-management |  |
| BR-14 | Xem trước số PI bị ghi đè; disable khi đang đếm | COVERED | `pm/api` §4.4 · `pm/fe` §C5 | product-management |  |
| BR-15 | Gỡ nhiều field; đếm PI mất value; `clear.nothing` | COVERED | `pm/api` §4.4, §4.5 · `pm/fe` §E2 | product-management |  |
| BR-16 | Ngưỡng 1.000; định nghĩa `[OK]` / `[FAIL]` / `[SKIP]`; toast | COVERED | `pm/api` §4.5 · `pm/wk` §4.1 *Đếm cho toast* · `pm/fe` §E2 Ô `Progress` | product-management | Điều kiện `DONE` đã thống nhất `chunk_done ≥ chunk_total` (sửa 07/12/2026, §6 #1). Phần ngưỡng, công thức đếm, toast đã đủ; đếm 2 lần: chốt B2 |
| BR-17 | Job độc lập màn hình, không hủy, ô `Progress` chỉ job chưa kết thúc | COVERED | `pm/wk` §1.2, §3.2 · `pm/fe` §E2 | product-management |  |
| BR-18 | 1 PI tối đa 1 value / field; last-write-wins | COVERED | `fd/solr` §4.1 (`multiValued="false"`) · `pm/wk` §4.1 | foundation · product-management |  |
| BR-19 | 1 dòng lịch sử mỗi lần value thật sự đổi, mọi đường ghi; hiện nhãn `Set` / `Cleared`, gỡ hiện `—` | COVERED | `pm/api` §3.6, §4.3, §4.5 · `pm/wk` §4.1 bước 5–6, §4.4 · `pm/fe` §E2 Popup chi tiết | product-management | Lệch FRD, BA đã chấp nhận (`gaps` *Đã chốt*): thiếu / trễ / trùng dòng khi lỗi |
| BR-20 | Popup chi tiết: `Current values` + `Action history` | COVERED | `pm/api` §3.2, §4.6 · `pm/wk` §4.4 *Index Mongo* · `pm/fe` §E2 Popup chi tiết | product-management | API trả ≤ 200 dòng — §6b #5 (đã chấp nhận) |
| BR-21 | Chỉ xóa field khi 0 PI giữ value; giữ snapshot + lịch sử | COVERED | `pm/api` §4.8 *Xóa field* bước 1–7 · `fd/mig` §4.1 | foundation · product-management | Kiểm job, đếm PI, soft commit rồi đếm lại — VN và TH mỗi deployment tự kiểm; không re-index |
| BR-22 | Thêm Sync Mode thứ 3 `Sync Only Segmentation`, mặc định `Sync All Fields`; `ⓘ` từng mode, tooltip mode mới liệt kê field theo BR-04 | COVERED | `rs/api` §4.1 · `rs/fe` §E2, §E5, §E6 · `rs/ov` §6.2a D1 · `pm/api` §3.1 | report-sync |  |
| BR-23 | Mode mới chỉ cập nhật dynamic field; trống ghi trống; không tạo record | COVERED | `rs/api` §4.1 · `rs/eca` §4.1, §4.2 | report-sync |  |
| BR-24 | Cổng lock 02-F01 cho mode mới; tooltip `sync.modeNoteTip` trên ghi chú | COVERED | `rs/api` §4.2 · `rs/ov` §6, §6.2 · `rs/fe` §E2 *Tooltip ghi chú lock* | report-sync |  |
| BR-25 | Cách chọn PI không đổi; trần 5.000 Product ID | COVERED | `rs/ov` §7 #3 · `rs/fe` §C1 | report-sync | `gaps` A1 |
| BR-26 | Lọc + cột `Sync Mode` | COVERED | `rs/api` §4.3 · `rs/fe` §E2 | report-sync | Lệch FRD, BA đã chấp nhận (`gaps` B6) |
| BR-27 | `Sync All Fields` ghi thêm value dynamic field | COVERED | `rs/api` §4.1 · `rs/ov` §6.2a, §6.4 · `rs/ynm` §1–§7 · `README.md` | report-sync | Gồm Analysis Report (`gaps` C4) — BA chưa bổ sung BR |
| BR-28 | Job WS/MS chụp value vào kỳ mới; tuần tính lại không chụp lại | COVERED | `ws/eca` C3, C4, C7 #1, E5 · `arch` §6 | wsms-snapshot | Lệch FRD, BA đã chấp nhận (`gaps` A2) ở vế tuần tính lại |
| BR-29 | Sync industry chỉ định được dynamic field | COVERED | `ws/ov` §1, §3, §4 *Phụ thuộc ngoài* (E1, E1b, E2), §6 · `README.md` · `gaps` *Đã chốt* | wsms-snapshot | Phụ thuộc ngoài Data Team, ngoài Ready for Dev (`gaps` *Đã chốt*) |

#### Edge Cases

| ID | Kỳ vọng (rút từ FRD) | Tech spec cover | Evidence (file §) | TDU | Ghi chú |
|----|----|----|----|----|----|
| EC-01 | Lỗi hạ tầng job nền: treo, giãn cách, trần treo, resume | COVERED | `pm/wk` §4.2 · `arch` §6 | product-management | Lệch FRD, BA đã chấp nhận (`gaps` B2) |
| EC-02 | Trần 60 phút thời gian ghi | COVERED | `pm/wk` §4.2 · `pm/ov` §5 | product-management | Lệch FRD, BA đã chấp nhận (`gaps` B3) |
| EC-03 | Lượt < 1.000 PI all-or-nothing | COVERED | `pm/api` §4.5 bước 2 | product-management | Lệch FRD, BA đã chấp nhận (`gaps` B1) |
| EC-04 | Ghi đụng nhau: ai sau thắng, mỗi lần 1 dòng lịch sử | COVERED | `pm/wk` §4.1 Last-write-wins · `pm/api` §3.6, §4.3 · `fd/solr` §3.2 | product-management |  |
| EC-05 | PI xóa / archive: bỏ qua, đếm SKIP | COVERED | `pm/api` §3.6, §4.3, §4.5 · `pm/wk` §4.1 · `fd/solr` §3.2 · `fd/mig` §4.2 | product-management | Điều kiện `DONE` đã thống nhất `chunk_done ≥ chunk_total` (sửa 07/12/2026, §6 #1). Nhánh 1 PI và ghi ngay đã đủ; race archive: §6b #4 (đã chấp nhận) |
| EC-06 | Số PI đổi khi popup mở | COVERED | `pm/api` §4.4, §4.5 | product-management |  |
| EC-07 | Mất quyền sau khi chốt: job chạy tiếp | COVERED | `pm/api` §3.1 · `pm/fe` §E5 | product-management |  |
| EC-08 | Lỗi nạp danh sách PI / field — gồm nhánh `[Sync]` | COVERED | `pm/fe` §C5 · `rs/fe` §C5, §E2, §E6 *Lỗi nạp field* | product-management · report-sync |  |
| EC-09 | Chạm trần job song song: nằm chờ, hiện 0 % | COVERED | `pm/wk` §4.3 · `pm/api` §4.7 · `pm/fe` §E2 | product-management | Job chờ là `PROCESSING` 0 %, như mapping field |
| EC-10 | Field bị xóa trước lô đầu → `Failed` | COVERED | `pm/wk` §4.1, §4.2 · `pm/api` §5 | product-management | Như US-07-AC-11 — §6b #2 (đã chấp nhận) |
| EC-11 | PI chưa có record PIW / PIM → SKIP, `Synced` | COVERED | `rs/eca` §4.1 điều kiện 4, §6 · `gaps` mục EC-11 | report-sync | `gaps` mục EC-11 |
| EC-12 | Toàn bộ record bị lock SKIP → kết thúc bình thường | COVERED | `rs/api` §4.2 | report-sync | Log lý do skip = lock: `rs/api` §4.2 (thêm 07/12/2026, §6 #2) |
| EC-13 | Hai mode cùng ghi một record | COVERED | `rs/eca` §4.1 | report-sync |  |
| EC-14 | Lưu 1 PI lỗi / timeout | COVERED | `pm/fe` §C5 · `pm/api` §4.3 | product-management |  |
| EC-15 | Đếm xem trước lỗi | COVERED | `pm/fe` §C5 · `pm/api` §4.4 | product-management |  |
| EC-16 | Mở chi tiết PI lỗi | COVERED | `pm/fe` §C5 | product-management |  |

**Tóm FRD:** COVERED: 131 · PARTIAL: 0 · MISSING: 0

(COVERED / PARTIAL / MISSING — US: 9 / 0 / 0 · AC: 77 / 0 / 0 · BR: 29 / 0 / 0 · EC: 16 / 0 / 0)

---

## 5. Performance

| Hạng mục | NFR / giả định (nguồn) | Evidence trong tech spec | Kết luận |
|----------|------------------------|--------------------------|----------|
| Volume / throughput | Job 50.000 PI: P50 ≤ 5 phút, P95 ≤ 15 phút; 11 job song song (FRD S4.1) | 250 chunk × 200 PI, `prefetchCount` 11 (`pm/wk` §4.1, §4.3); có kịch bản benchmark (`pm/wk` §6), chưa có số đo | TBD |
| Latency / SLA | 1 PI ≤ 2s · 999 PI ≤ 5s · xem trước ≤ 3s · danh sách ≤ 3s · chi tiết ≤ 2s, đều P95 (FRD S4) | Thiết kế cho từng mốc + k6 (`pm/ov` §5, `pm/api` §6); chưa đo. Độ trễ lịch sử khi 999 message: `[TBD - cần Dev xác nhận]` | TBD |
| Batch / chunk size | Ghi theo lô (FRD S4.1) | Job nền 200 ID / chunk; < 1.000 PI = 1 update request; sync 200 PI; WS/MS 1.000 / 500 | OK |
| Index / query path | Lọc 4 field trên ≥ 1 triệu PI, P95 ≤ 3s | Number `double` + docValues; Text wildcard, dự phòng n-gram (`fd/solr` §3.3, §7 #6); index Mongo production `[TBD - cần Dev xác nhận]` (`pm/wk` §7 #7) | TBD |
| Sync vs async / queue | Ngưỡng 1.000 PI (BR-16) | Server chọn ghi ngay / job; audit log đường API bất đồng bộ (`pm/api` §3.6, §4.5) | OK |
| Hot path (N+1, full scan, fan-out) | Không có số riêng | Đọc ≤ 50.000 ID bằng `cursorMark` và publish 250 message trong request, chưa có ngân sách thời gian. Đếm dùng `rows=0`; sync đọc định nghĩa field 1 lần / request | TBD |
| Retry / backpressure / rate limit | EC-01, EC-02, EC-09 | Không giới hạn retry, không trần thời gian (chốt B2, B3); trần chunk 11. `consumer_timeout`, hành vi ack `[TBD - cần Dev xác nhận]` (`pm/wk` §4.2, §7 #5) | TBD |

Không có `GAP`. Hàng `TBD` chờ benchmark staging hoặc Dev xác nhận.

---

## 6. Thiếu sót & Open Questions

### Blocker

1. **[ĐÃ SỬA 07/12/2026] Job nền có PI bị bỏ qua có thể không bao giờ `DONE`** — US-07, US-07-AC-09, BR-16, EC-05.
   - Lỗi: `pm/wk` §4.2 và `pm/api` §4.7 ghi `processed_count ≥ loaded_count`, trái `pm/wk` §4.1 bước 8 (`chunk_done ≥ chunk_total`). `processed_count` không gồm PI SKIP.
   - Đã sửa 2 chỗ theo `chunk_done ≥ chunk_total`; ghi rõ không dùng lại `increaseProcessCount`.
2. **[ĐÃ SỬA 07/12/2026] Thiếu log lý do skip = lock** — US-06, US-06-AC-06, EC-12.
   - User chốt thêm log. `rs/api` §4.2 có điểm ghi, điều kiện, nội dung; §6 có test.

Không còn blocker mở.

### Điều kiện QC (không chặn implement)

- Data Team hoàn tất E1 / E1b / E2 (`ws/ov` §4) trước khi nghiệm thu US-09-AC-06.
- BA sửa câu chữ FRD theo `gaps`; tới lúc đó 9 AC liệt kê ở `gaps` không pass theo câu chữ FRD 1.7.

### User đã quyết định (07/12/2026)

- §6 #2: thêm log.
- §6b #2, #4, #5: chấp nhận — ghi ở `gaps` *Đã chốt*.
- Ô `Progress` với user chỉ xem: giữ ẩn (`pm/fe` §E5).

---

## 6b. Candidate (không blocker)

1. **[ĐÃ SỬA 07/12/2026] Chunk mồ côi:** không có tracker → log, ack, không ghi (`pm/wk` §4.1 bước 1, *Failure handling*, §6 · `pm/api` §4.5 bước 3.5).
2. **[Đã chấp nhận 07/12/2026] EC-10 và API xóa field:** API trả `409` khi còn job chưa kết thúc, nên không dựng được US-07-AC-11 qua API; test "Field bị xóa" ở `pm/wk` §6 cũng vậy. BR-21 không có điều kiện này; `gaps` đã ghi. Nhánh worker chỉ còn cho race; test bằng sửa MySQL.
3. **[ĐÃ SỬA 07/12/2026] Worker ghi collection TH:** VN / TH là 2 deployment riêng, worker TH đã trỏ `th_product_items` qua env (`arch` §2, `pm/wk` §3.1). Không cần repository mới; thêm queue riêng cho TH (`pm/wk` §5). `pm/api` §7 #5 đã đóng.
4. **[Đã chấp nhận 07/12/2026] Race archive:** PI bị archive giữa bước đọc và bước ghi vẫn bị ghi value (`pm/api` §3.6). Trái EC-05 / US-03-AC-11 trong khe này; `gaps` đã ghi.
5. **[Đã chấp nhận 07/12/2026] Lịch sử cắt ở 200 dòng:** `pm/api` §4.6 `limit 200`. FRD S4.2 dùng 200 dòng làm điều kiện đo P95, không phải trần hiển thị; BR-20 không nêu trần.

---

## Kết luận

Chỉ dựa blocker §6 + `GAP` performance — không dựa Candidate §6b.

**Self-check Manifest:** PASS

**Sẵn sàng implement:** Có, kèm điều kiện. Hai mục §6 đã sửa ngay sau lượt review này; coverage 131 / 0 / 0. §6b không còn mục mở. Còn điều kiện QC. Đợt 1 chỉ release VN; điều kiện mở TH ở `arch` §2 *Quốc gia*, không chặn đợt 1.

**Điều kiện:**
- Giữ 2 điều kiện QC ở §6.

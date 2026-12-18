# Review thiết kế kiểm thử

## Đạt kèm góp ý nhỏ

9513 · thiết kế offline US-06-AC-07, 1 TP, 5 TC

**Nguồn**  
acceptance/sources.md, 01-test-plan.md, 02-test-cases.md

**Giới hạn**  
Chỉ đánh giá thiết kế. ID synthetic chưa được xác minh trên ứng dụng.

**Bước tiếp theo**  
Dùng TP và TC v2. Chốt định dạng ID trước khi chạy UI.

## Phạm vi bao phủ

Đếm theo từng cặp AC và biến thể.

COVERED 5 · PARTIAL 0 · MISSING 0 · UNKNOWN 0 · OUT 0

## Phát hiện

### F1 · MINOR · TC 001–005

Thiếu nhãn ưu tiên và loại case.

**Tác động**  
Khó lọc case biên.

**Đề xuất · QC**  
Đã bổ sung trong v2.

**Căn cứ**  
test-case-standard.md

### F2 · MINOR · TP §6

Dẫn nhầm ID hai ca vượt trần.

**Tác động**  
Kiểm nhầm ca tại trần.

**Đề xuất · QC**  
Đã sửa tham chiếu trong v2.

**Căn cứ**  
TC 003 và 005


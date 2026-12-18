# Review yêu cầu · YNMPECA-9513

## Đủ căn cứ thiết kế trong phạm vi đã rà

US-06-AC-07 · Chọn PI và giới hạn FE theo vai trò

**Giới hạn**  
Chỉ nghiệm thu bàn giao offline, không có build để chạy.

Đã rà phạm vi khai báo

**0 câu hỏi** · HIGH 0 · MEDIUM 0 · LOW 0

## Có thể đưa vào test plan

### R1 · US-06-AC-07 · CONFIRMED

Sync Only Segmentation chỉ có By Specific Product Id.

Nguồn BA

**Hướng xử lý**  
Mở danh sách và kiểm đủ lựa chọn.

### R2 · BR-25 · CONFIRMED

Trần FE 5.000 ID cho người dùng thường có quyền sync, 10.000 cho super system admin. Không áp trần này cho SL-API.

Nguồn BA, Dev

**Hướng xử lý**  
Mỗi vai trò kiểm tại trần và vượt một ID.

## Need Confirm theo rủi ro

Không có mục nào được ghi nhận.

## Ngoài phạm vi

Không có mục nào được ghi nhận.

## Nguồn đã đọc

- BA · acceptance/sources.md · US-06-AC-07
- Dev · acceptance/sources.md · A1, chốt 07/12

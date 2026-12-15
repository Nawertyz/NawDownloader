# Test cases và truy vết · Naw Downloader

Các mục là tiêu chí kỹ thuật suy ra từ mã và phạm vi kiểm tra. Mã yêu cầu chỉ dùng trong hồ sơ này. Minh chứng tại [Test Report](TEST_REPORT.md).

| ID | Chức năng | Nguồn | Ca | Thao tác | Kỳ vọng | Thực tế | Trạng thái | Lỗi |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R3-1 | API | tests | T3-1 | node --test | Tất cả đạt | 112 đạt, có mock | PASS | — |
| R3-2 | Shortcut | ios | T3-2 | unittest discover -s ios | Luồng hợp lệ | 17 đạt, chưa ký | PASS | — |
| R3-3 | HTTP | src/server.mjs | T3-3 | GET /health và /preview | HTTP 200 | 200 và 200 | PASS | — |
| R3-4 | Thiết bị | ios | T3-4 | Nhận link và lưu album | Đúng số tệp | Thiếu iPhone thử nghiệm | BLOCKED | — |

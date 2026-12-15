# Nghiệm thu kỹ thuật · Naw Downloader

**REJECTED — chưa đủ điều kiện phát hành.** Không có release SHA hoặc phê duyệt chuyển production.

**Naw Downloader · 15/12/2026 · qa/cloudflare-readiness**

[Nguồn main](https://github.com/Nawertyz/NawDownloader/commit/c9d9ec651d32ca7a4b034c3f94d437702e5f6daf) `c9d9ec651d32ca7a4b034c3f94d437702e5f6daf`
[Mã được kiểm tra](https://github.com/Nawertyz/NawDownloader/commit/8fae31aea27ed4a9e4f73a36b7115d1a2779357c) `8fae31aea27ed4a9e4f73a36b7115d1a2779357c`

Chưa xác minh CI cho bản này.

## Hiện trạng và thay đổi

Node HTTP trong src/server.mjs, web preview và Shortcuts dùng chung API. Tách âm thanh qua chương trình hệ điều hành.

Khóa dependency và dùng npm ci --ignore-scripts trong CI. Giữ bước ký tệp tách biệt. npm audit --omit=dev không báo mục nào tại thời điểm chạy.

[Danh sách diff theo tệp](https://github.com/Nawertyz/NawDownloader/compare/c9d9ec651d32ca7a4b034c3f94d437702e5f6daf...8fae31aea27ed4a9e4f73a36b7115d1a2779357c)

- `package-lock.json`
- `.github/workflows/test.yml`

## Kiểm tra và dữ liệu

4 nhóm kiểm tra có mã, 3 PASS, 0 FAIL, 1 BLOCKED. Tỷ lệ đạt trong nhóm đã chạy 100.0%. Tỷ lệ thực thi nhóm 75.0%. Không dùng các tỷ lệ này để suy ra độ bao phủ hệ thống.

| Phạm vi | Kết quả | Trạng thái |
| --- | --- | --- |
| API | 112 đạt, có mock | PASS |
| Shortcut | 17 đạt, chưa ký | PASS |
| HTTP | 200 và 200 | PASS |
| Thiết bị | Thiếu iPhone thử nghiệm | BLOCKED |

Hai gateway còn cần Render. Thay backend trước khi xác minh xử lý media có thể làm gián đoạn phím tắt.

Đo tải âm thanh, ảnh, nhiều video với upstream thật. Kiểm tra chữ ký, Share Sheet và album trên iPhone. Chưa có bằng chứng để dừng Render.

Không có kết luận an toàn toàn hệ thống hoặc hiệu năng production. Không ngừng dịch vụ cũ.

[Kiểm thử](TEST_REPORT.md) · [Truy vết](TRACEABILITY_MATRIX.md) · [Lỗi](DEFECT_REPORT.md) · [Migration](MIGRATION_REPORT.md) · [Đối soát](DATA_RECONCILIATION.md) · [Rollback](ROLLBACK_GUIDE.md)

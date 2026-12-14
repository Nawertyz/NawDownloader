# Cloudflare Workers – Naw Downloader

Gateway cố định chuyển tiếp tới backend Render hiện hành. Không dùng proxy URL tùy ý, không thay đổi điều kiện cho phép tải nội dung. Chỉ lưu nội dung mà người dùng có quyền tải. Gateway không chạy yt-dlp hoặc FFmpeg; yêu cầu xử lý vẫn phụ thuộc vào Render và có thể chịu cold start.

## Triển khai gói Free

Trong Cloudflare Dashboard → Workers & Pages → Create application → kết nối GitHub.
- Repository: Nawertyz1405/NawDownloader
- Branch: cloudflare-workers
- Worker name: nawdownloader (phải khớp wrangler.jsonc)
- Root directory: cloudflare
- Build command: để trống
- Deploy command: npx wrangler deploy
- Không thêm dịch vụ trả phí, không cần biến môi trường hay token trong repository.
- Sau deploy, lấy URL workers.dev thật từ dashboard. Không đổi URL phím tắt trước khi kiểm tra.

Kiểm tra `GET /health` (chỉ gateway), `GET /health/origin` (backend thực) và các endpoint POST bằng nội dung được phép tải. Nếu gateway chưa hoạt động, giữ URL Render.

## Phím tắt iOS – nhận và phân tích

1. Nhận văn bản hoặc URL từ bảng chia sẻ, lấy liên kết HTTPS từ nội dung. Nếu không có, dùng clipboard.
2. Get Contents of URL: POST `<URL_WORKER>/api/shortcut/inspect`, Request Body JSON, `url` = liên kết đã nhận.
3. Get Dictionary from Input trên phản hồi. Lấy `items` và đếm số lượng. Nếu không có mục, đọc `message` và kết thúc. Không chuyển Boolean thành text rồi so sánh. Không hiển thị toàn bộ JSON.
4. Lấy `detectedType` (đúng chính tả) và `snapshotId` từ dictionary; giữ lại cùng URL gốc.
5. Nếu ảnh: hiển thị menu Tải tất cả / Chọn ảnh. Tải tất cả không cần tải thumbnail trước. Khi chọn ảnh, hiển thị mục theo `index` và `title`; nếu cần preview, tải thumbnail chỉ cho luồng chọn.
6. Với ảnh đã chọn, sử dụng `index` thật của từng item (Number), không dùng số thứ tự của vòng lặp mới. POST `/api/download/image` với JSON `url`, `index`, `snapshotId`; lưu nội dung ảnh thành công vào Photos. Không lưu phản hồi JSON lỗi như ảnh. Báo số ảnh đã lưu thực tế.
7. Nếu tải nhóm nhỏ, có thể dùng POST `/api/download/images`, JSON `url`, `indices` (mảng số), `snapshotId`. Nếu trả ZIP, dùng Extract Archive → Get Images from Input → Save to Photo Album; nếu trả một ảnh, lưu trực tiếp. Backend hiện giới hạn ảnh 8 MiB và tổng nhóm 28 MiB; nếu quá giới hạn, chia nhóm nhỏ hơn hoặc tải từng ảnh. Không coi lỗi hoặc tệp ZIP là ảnh.
8. Video/âm thanh được phép tải: POST `/api/download/video` hoặc `/api/download/audio` với `url`; lưu đúng loại tệp. Nếu API trả lỗi, hiển thị lỗi.

## Kiểm thử

`node --test tests/cloudflare-worker.test.mjs`

Các ca kiểm thử dùng upstream mô phỏng, không xác nhận tốc độ tải thực tế. Khi triển khai, so sánh cold/warm request với Render và kiểm tra ảnh đơn, album, video, lỗi nguồn, quyền lưu Photos. Gateway có header Server-Timing để đo thời gian phản hồi header của backend; không đo toàn bộ thời gian tải.

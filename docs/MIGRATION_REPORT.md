# Đánh giá chuyển đổi · Naw Downloader

**Naw Downloader · 15/12/2026 · qa/cloudflare-readiness**

[Nguồn main](https://github.com/Nawertyz/NawDownloader/commit/c9d9ec651d32ca7a4b034c3f94d437702e5f6daf) `c9d9ec651d32ca7a4b034c3f94d437702e5f6daf`
[Mã được kiểm tra](https://github.com/Nawertyz/NawDownloader/commit/8fae31aea27ed4a9e4f73a36b7115d1a2779357c) `8fae31aea27ed4a9e4f73a36b7115d1a2779357c`

Chưa xác minh CI cho bản này.

## Kiến trúc

Node HTTP trong src/server.mjs, web preview và Shortcuts dùng chung API. Tách âm thanh qua chương trình hệ điều hành.

## Phạm vi thử nghiệm

Cả cloudflare-worker và cloudflare-workers đều gọi Render. Hai nhánh lần lượt có 106 và 110 test đạt, có trùng với main. Không gộp số test. Chưa chuyển yt-dlp, ffmpeg hoặc iOS sang kiến trúc mới.

Kiểm thử offline bằng `npm ci --ignore-scripts`, `node --test --experimental-test-coverage`, `python3 ios/build.py` và `python3 -m unittest discover -s ios`. Bản tạo local chưa ký. Chế độ bỏ qua install scripts chỉ phù hợp test dùng bộ trích xuất giả lập.

## Điều kiện còn thiếu

Đo tải âm thanh, ảnh, nhiều video với upstream thật. Kiểm tra chữ ký, Share Sheet và album trên iPhone. Chưa có bằng chứng để dừng Render.

Chưa chuyển production. Xem [đối soát](DATA_RECONCILIATION.md) và [phục hồi](ROLLBACK_GUIDE.md).

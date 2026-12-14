# Naw Downloader

Công cụ xem trước và tải nội dung công khai mà người dùng có quyền lưu. Website và phím tắt iOS sử dụng chung API Render.

- [Mở Naw Downloader](https://naw-downloader-api.onrender.com/preview)
- [Kiểm tra máy chủ](https://naw-downloader-api.onrender.com/health)

## Chạy trên máy

Cần Node.js 22 trở lên. Chạy:

```bash
npm install
npm test
npm start
```

Mở http://localhost:3000/preview. Khi triển khai Render, dùng build command `npm install`, start command `npm start` và cổng do Render cấp.

## Phím tắt trên iPhone

[Tải NawDownloader-signed.shortcut • Beta 4](https://github.com/Nawertyz1405/NawDownloader/releases/download/ios-v0.1.0-beta.4/NawDownloader-signed.shortcut)

Mở tệp bằng Phím tắt, kiểm tra tác vụ rồi nhấn **Thêm phím tắt**. Có thể đổi tên thành **Naw Downloader** nếu iOS dùng tên tệp. Bản thử đã ký qua Shortcuty và đối chiếu đủ 419 tác vụ. Chưa xác minh trên iPhone thật.

Trong TikTok, chọn **Chia sẻ → Thêm → NawDownloader-signed** (hoặc tên đã đổi), hoặc sao chép liên kết rồi chạy phím tắt. URL bài đăng được gửi tới Render. iOS có thể yêu cầu cấp quyền đọc bảng nhớ tạm, kết nối mạng, lưu vào Ảnh hoặc Tệp. Chỉ lưu nội dung công khai bạn được phép tải.

- Ảnh Douyin tải trực tiếp từ URL gốc HTTPS thuộc douyinpic.com do API trả về. iOS có thể hỏi quyền kết nối từng máy chủ ảnh. Nếu lần phân tích Douyin đầu tiên báo thiếu dữ liệu công khai và chưa có phiên, phím tắt thử lại một lần.
- Ảnh TikTok dùng chỉ số trong bài. Chọn **Tải tất cả** hoặc **Chọn ảnh**. Mỗi nhóm tối đa ba ảnh, không giới hạn tổng số nhóm. Bài một ảnh bỏ qua menu.
- Video TikTok và Douyin có lựa chọn lưu video vào Ảnh hoặc M4A vào Tệp. Khả năng tải phụ thuộc vào nguồn ở thời điểm yêu cầu.
- Nếu bị gián đoạn sau một số nhóm, kiểm tra Ảnh trước khi chọn lại phần còn thiếu.

### Kiểm tra và ký cho người bảo trì

Chạy `python3 ios/build.py` để tạo bản chưa ký, `python3 -m unittest discover -s ios` để kiểm tra cấu trúc và `node --test` để kiểm tra backend. Trên máy Mac tin cậy có Python 3, Shortcuts và iCloud đã đăng nhập, chạy `bash ios/sign.sh`. Tệp đầu ra chỉ được chuyển từ thư mục tạm khi lệnh Apple thành công, tệp có dữ liệu và có đầu AEA1. Không đưa thông tin đăng nhập lên GitHub.

[Quy trình ký](.github/workflows/naw-ios.yml) thử ký trên macOS khi chạy thủ công. Chỉ khi bước ký thành công mới tạo GitHub prerelease. [Báo cáo và giới hạn](QA_IOS.md).

## API

| Phương thức | Đường dẫn | Công dụng |
| --- | --- | --- |
| GET | /health | Trạng thái dịch vụ |
| GET | /preview | Giao diện |
| GET | /api/capabilities | Khả năng xử lý |
| POST | /api/inspect | Phân tích liên kết, trả thông tin media |
| POST | /api/download/image | Tải một ảnh theo index và snapshotId |
| POST | /api/download/images | Tải các ảnh được chọn |
| POST | /api/download/video | Tải video nếu nguồn phù hợp |
| POST | /api/download/audio | Tách âm thanh M4A |
| POST | /api/resolve | Endpoint cũ, chưa hỗ trợ tải trực tiếp |

Các POST nhận JSON có trường `url`. Ảnh phải có nguồn gốc được kiểm tra; không thay bằng ảnh đại diện. Khả năng lấy nội dung phụ thuộc vào nền tảng và quyền truy cập. Không gửi mật khẩu, cookie hoặc token mạng xã hội tới máy chủ. Không hỗ trợ truy cập nội dung riêng tư hoặc vượt cơ chế bảo vệ.

## Kiểm thử

`npm test` chạy các kiểm thử Node.js trong `tests/`. Các bộ kiểm thử giả lập upstream không chứng minh rằng mọi liên kết thật đều tải được. Kiểm tra thêm trên Safari/iOS với nội dung được phép tải; iOS có thể yêu cầu xác nhận lưu ảnh trong bảng chia sẻ.

## Giới hạn

Render Free có thể khởi động chậm sau thời gian không hoạt động. Một số nền tảng giới hạn truy cập từ máy chủ. Không đảm bảo tất cả URL, định dạng hoặc chất lượng đều khả dụng.

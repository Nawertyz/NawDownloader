# Naw Downloader

Công cụ xem trước và tải nội dung công khai mà người dùng có quyền lưu. Giao diện web dùng được trên điện thoại; phím tắt iOS chuyển liên kết sang trang xem trước.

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

Tạo phím tắt nhận URL hoặc văn bản từ bảng chia sẻ; khi không có đầu vào, lấy nội dung clipboard. Mã hóa URL bằng tác vụ URL Encode, ghép vào `https://naw-downloader-api.onrender.com/preview?url=` rồi dùng Open URLs. Trang web tự phân tích bằng POST. Nếu không có liên kết, hiển thị thông báo thay vì gửi yêu cầu.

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

## Tải nhiều video

`POST /api/download/videos` nhận JSON với trường `urls` là chuỗi một hoặc hai URL TikTok/Douyin công khai, phân cách bằng ký tự xuống dòng. Ứng dụng chia danh sách dài thành từng cặp. Máy chủ xử lý tối đa hai video đồng thời và trả ZIP gồm các MP4 hợp lệ, kèm số tệp trong `X-Video-Count`. Nếu cả nhóm lỗi hoặc dịch vụ đang bận, phản hồi là JSON với `ok=false`. Chỉ tải nội dung bạn có quyền lưu.

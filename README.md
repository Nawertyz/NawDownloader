# Naw Downloader

Lưu ảnh, video hoặc âm thanh từ bài đăng công khai mà bạn có quyền tải. Có thể dùng trình duyệt hoặc cài phím tắt trên iPhone.

## Dùng ngay trên trình duyệt

1. Mở [Naw Downloader](https://naw-downloader-api.onrender.com/preview).
2. Sao chép liên kết bài đăng, dán vào ô liên kết và chờ bản xem trước. Nếu Safari hỏi quyền dán, bạn có thể nhấn giữ ô nhập rồi chọn **Dán**.
3. Với album ảnh, chọn các ảnh muốn lưu rồi nhấn **Tải ảnh đã chọn**. Với video, chọn video hoặc âm thanh nếu bài có hỗ trợ.
4. Kiểm tra mục tải xuống của trình duyệt. Trên iPhone, nếu muốn lưu trực tiếp vào Ảnh, dùng phím tắt bên dưới.

## Cài phím tắt trên iPhone

1. Mở [tệp NawDownloader-signed.shortcut](https://raw.githubusercontent.com/Nawertyz/NawDownloader/main/dist/NawDownloader-signed.shortcut) bằng Safari. Nếu Safari tải về, mở **Tệp → Tải về** rồi chạm vào tệp.
2. Chọn **Thêm phím tắt**. Nếu đã cài bản cũ, kiểm tra tên trước khi chọn thay thế.
3. Mở bài đăng, chọn **Chia sẻ** rồi tìm **NawDownloader-signed**. Nếu không thấy, sao chép liên kết và chạy phím tắt từ ứng dụng **Phím tắt**.
4. Khi iOS yêu cầu, cho phép phím tắt kết nối với máy chủ và lưu nội dung. Video và ảnh được lưu vào **Ảnh**. Với âm thanh M4A, chọn vị trí trong **Tệp**.

## Tải một bài

- Ảnh Douyin tải trực tiếp từ URL gốc HTTPS thuộc douyinpic.com do API trả về. iOS có thể hỏi quyền kết nối từng máy chủ ảnh. Nếu lần phân tích Douyin đầu tiên báo thiếu dữ liệu công khai và chưa có phiên, phím tắt thử lại một lần.
- Ảnh TikTok dùng chỉ số trong bài. Chọn **Tải tất cả** hoặc **Chọn ảnh**. Mỗi nhóm tối đa ba ảnh, không giới hạn tổng số nhóm. Bài một ảnh bỏ qua menu.
- Video TikTok và Douyin có lựa chọn lưu video vào Ảnh hoặc M4A vào Tệp. Khả năng tải phụ thuộc vào nguồn ở thời điểm yêu cầu.
- Nếu bị gián đoạn sau một số nhóm, kiểm tra Ảnh trước khi chọn lại phần còn thiếu.

## Tải nhiều video trên iPhone

- **Có sẵn danh sách** — Sao chép cả danh sách TikTok hoặc Douyin trong một lần, mỗi dòng một link. Chạy Naw Downloader trực tiếp. Cũng có thể chia sẻ đoạn văn bản chứa nhiều link cho phím tắt.
- **Gom từng video** — Trong TikTok hoặc Douyin, chọn **Chia sẻ → Thêm → NawDownloader-signed → Gom video vào bảng nhớ tạm**. Lặp lại với video khác. Khi đã gom từ hai link khác nhau, mở Phím tắt và chạy Naw Downloader để tải cả danh sách.
- **Một link** — Vẫn có lựa chọn tải video hoặc âm thanh và luồng tải ảnh. Nếu đầu vào chứa nhiều liên kết, phím tắt chạy chế độ video, bỏ qua bài ảnh.

## Cách phím tắt hoạt động

Hàng đợi dùng bảng nhớ tạm cục bộ trên iPhone. Thao tác gom đầu tiên thay nội dung đã sao chép. Sao chép nội dung khác sẽ thay hàng đợi. Danh sách còn trên bảng nhớ tạm sau khi tải. Hãy sao chép nội dung mới trước khi gom đợt khác để tránh tải lại. Quyền đọc bảng nhớ tạm và lưu vào Ảnh do iOS quản lý.

Mỗi lần gửi tối đa hai URL đến Render. Hai video trong nhóm được xử lý đồng thời, các nhóm chạy lần lượt. Một link lỗi không chặn video còn lại. Phím tắt chỉ đếm sau tác vụ lưu, không đọc lại thư viện Ảnh. Mất kết nối, từ chối quyền hoặc iOS ngừng chạy nền có thể làm gián đoạn lượt tải. Nên giữ Phím tắt mở trong khi tải danh sách dài.

## Chạy máy chủ riêng

Trên GitHub, mở thư mục gốc của dự án ở nhánh đang xem, chọn **Code → Download ZIP** rồi giải nén. Nếu đã có mã nguồn, bạn có thể bỏ qua bước này.

Cài Node.js 22 hoặc 24, npm và FFmpeg. Mở terminal trong thư mục có `package.json` rồi chạy hai lệnh sau.

```bash
npm ci
npm start
```

Mở [giao diện cục bộ](http://localhost:3000/preview). Nếu đã đặt biến `PORT`, thay 3000 bằng cổng đó. Kiểm tra [trạng thái máy chủ](http://localhost:3000/health) nếu trang chưa mở được. Để xử lý media, máy chủ cần truy cập được nguồn và có yt-dlp cùng FFmpeg hoạt động.

Bản phím tắt cài sẵn gọi API đã cấu hình khi tạo tệp. Chạy máy chủ trên máy tính không tự đổi địa chỉ API của phím tắt. Xem [mã tạo phím tắt](ios/build.py) và [hướng dẫn ký](ios/sign.sh) khi tự triển khai.

## Khi không tải được

- Nếu máy chủ vừa khởi động lại, chờ phản hồi trước khi gửi lại cùng liên kết.
- Nếu bài đăng yêu cầu đăng nhập hoặc đã bị gỡ, hãy chọn bài công khai khác. Không cung cấp cookie, mật khẩu hay token mạng xã hội.
- Nếu chỉ lưu được một phần album, kiểm tra ảnh đã có trước khi tải lại.

## API cho người tích hợp

| Phương thức | Đường dẫn | Công dụng |
| --- | --- | --- |
| GET | /health | Trạng thái dịch vụ |
| GET | /preview | Giao diện |
| GET | /api/capabilities | Khả năng xử lý |
| POST | /api/inspect | Phân tích liên kết, trả thông tin media |
| POST | /api/download/image | Tải một ảnh theo index và snapshotId |
| POST | /api/download/images | Tải các ảnh được chọn |
| POST | /api/download/video | Tải video nếu nguồn phù hợp |
| POST | /api/download/videos | Tải tối đa hai video mỗi nhóm, trả về ZIP |
| POST | /api/download/audio | Tách âm thanh M4A |
| POST | /api/resolve | Endpoint cũ, chưa hỗ trợ tải trực tiếp |

`POST /api/download/videos` nhận JSON với trường `urls` là chuỗi một hoặc hai URL TikTok/Douyin công khai, phân cách bằng ký tự xuống dòng. Ứng dụng chia danh sách dài thành từng cặp. Máy chủ xử lý tối đa hai video đồng thời và trả ZIP gồm các MP4 hợp lệ, kèm số tệp trong `X-Video-Count`. Nếu cả nhóm lỗi hoặc dịch vụ đang bận, phản hồi là JSON với `ok=false`. Chỉ tải nội dung bạn có quyền lưu.

Các yêu cầu POST còn lại nhận JSON có trường `url`. Chỉ dùng ảnh gốc đã được kiểm tra. Khả năng lấy nội dung phụ thuộc vào nền tảng và quyền truy cập. Không gửi mật khẩu, cookie hoặc token mạng xã hội tới máy chủ. Không hỗ trợ truy cập nội dung riêng tư hoặc vượt cơ chế bảo vệ.

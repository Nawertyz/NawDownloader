# Phục hồi · Naw Downloader

Không chuyển production trong đợt này. Giữ [mốc gốc](https://github.com/Nawertyz/NawDownloader/commit/c9d9ec651d32ca7a4b034c3f94d437702e5f6daf) để dựng lại bản so sánh ở môi trường biệt lập. Nếu cần rút bản QA, ngừng phát hành và tạo revert theo từng commit trên nhánh riêng. Không ghi đè nhánh gốc hoặc khôi phục secret đã lộ.

Đo tải âm thanh, ảnh, nhiều video với upstream thật. Kiểm tra chữ ký, Share Sheet và album trên iPhone. Chưa có bằng chứng để dừng Render.

Trước khi đổi hệ thống, lưu cấu hình riêng, bản dữ liệu, tài nguyên và phiên bản ứng dụng. Thử phục hồi ở môi trường cách ly rồi chạy [các ca đối chiếu](TRACEABILITY_MATRIX.md). Nếu có ghi mới sau chuyển đổi, tạm khóa ghi có phê duyệt, xuất chênh lệch, đối chiếu khóa và lịch sử, nhập có kiểm soát rồi xác nhận kết quả trước khi chuyển lưu lượng về. Chưa diễn tập rollback production.

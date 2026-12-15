# Kết quả kiểm tra · Naw Downloader

**Naw Downloader · 15/12/2026 · qa/cloudflare-readiness**

[Nguồn main](https://github.com/Nawertyz/NawDownloader/commit/c9d9ec651d32ca7a4b034c3f94d437702e5f6daf) `c9d9ec651d32ca7a4b034c3f94d437702e5f6daf`
[Mã được kiểm tra](https://github.com/Nawertyz/NawDownloader/commit/8fae31aea27ed4a9e4f73a36b7115d1a2779357c) `8fae31aea27ed4a9e4f73a36b7115d1a2779357c`

Chưa xác minh CI cho bản này.

Linux x64. Công cụ áp dụng theo dự án gồm Node 24.24.0, Python 3.12.16, .NET 8, PostgreSQL 17.12 và Miniflare 5.20261208.1. Mẫu riêng, không truy cập dữ liệu production.

4 nhóm kiểm tra có mã, 3 PASS, 0 FAIL, 1 BLOCKED. Tỷ lệ đạt trong nhóm đã chạy 100.0%. Tỷ lệ thực thi nhóm 75.0%. Không dùng các tỷ lệ này để suy ra độ bao phủ hệ thống.

## Chiến lược

Kiểm thử offline bằng `npm ci --ignore-scripts`, `node --test --experimental-test-coverage`, `python3 ios/build.py` và `python3 -m unittest discover -s ios`. Bản tạo local chưa ký. Chế độ bỏ qua install scripts chỉ phù hợp test dùng bộ trích xuất giả lập.

Ưu tiên các ca trong [ma trận](TRACEABILITY_MATRIX.md). Chặn phát hành nếu còn ca bắt buộc chưa đạt hoặc thiếu bằng chứng thực tế. Chưa có mutation score hay phép đo p95 production. Coverage chỉ áp dụng khi log có ghi.

## Trích log đã lọc

```text
✔ M4A audio endpoint creates bounded file with controlled filename (30.014905ms)
✔ audio never allows unconfigured platforms (1.207534ms)
✔ photo albums cannot be misclassified as audio videos (0.322557ms)
✔ upstream failure yields controlled error instead of leaking stdout (2.346068ms)
✔ audio rejects output larger than 25MB (103.101495ms)
✔ Douyin audio uses first-party playback MP4 and ffmpeg converter before yt-dlp (2.140967ms)
✔ Douyin audio source retries twice and never runs blocked yt-dlp (9.625467ms)
✔ allow Douyin CDN URLs and reject third-party hosts (1.843735ms)
✔ read Douyin play_addr from share page and exclude watermarked download_addr (3.003686ms)
✔ download real source-shaped MP4 from Douyin share page (1.228506ms)
✔ never accept cover thumbnail as playback video (1.148885ms)
✔ video downloader uses Douyin direct source before blocked yt-dlp (0.496703ms)
✔ one photo repeated across three hydration locations counts as one (5.599577ms)
✔ do not merge distinct post images with images from unrelated hydration data (2.686651ms)
✔ deduplicate URL variants sharing one photo identity inside canonical array (4.021281ms)
✔ preserve real 15 photo album without artificial count cap (4.911601ms)
✔ same Douyin CDN media path with different hosts, transforms and tokens appears once (1.705831ms)
✔ Douyin post source is downloadable while display-only image is not (1.002254ms)
[Douyin photo sources] slides {"hasRouter":true,"hasImages":false,"hasVideoInfo":false,"htmlBytes":163}
[Douyin photo sources] note {"hasRouter":true,"hasImages":false,"hasVideoInfo":false,"htmlBytes":163}
✔ parse embedded router data with nested braces (9.085836ms)
✔ Douyin slideshow recognizes note image list in router data (2.132985ms)
✔ invalid data cannot create fake media (0.24061ms)
✔ slideshow fallback tries slides first and returns all images (3.141219ms)
✔ photo route never reports video cover as a photo album (2.787254ms)
✔ Douyin playback sources exclude download_addr and avoid cover URLs (7.296619ms)
✔ Douyin preview-only cannot become a playable video (4.067493ms)
✔ rank highest resolution then FPS and bitrate (3.419393ms)
✔ metadata alone never verifies watermark-free video (0.271935ms)
✔ reject implausible input shapes and ignore audio (0.23812ms)
✔ Douyin 34-photo preview session preserves all 34 sources across download requests (12.598002ms)
✔ session cannot be reused for another link or platform (0.202753ms)
✔ refuse arbitrary user identifiers and unsuccessful inspections (0.172334ms)
[Instagram public graphql] [{"path":"/graphql/query","reason":"QUERY_REJECTED"},{"path":"/api/graphql","reason":"QUERY_REJECTED"}]
[Instagram public graphql] [{"path":"/graphql/query","status":401},{"path":"/api/graphql","reason":"NON_JSON"}]
✔ public GraphQL returns each carousel image in order at best resolution (4.88318ms)
✔ reject incomplete album instead of showing only a cover (0.806803ms)
✔ GraphQL fetch passes shortcode and respects canonical fixed endpoint (2.903201ms)
✔ reject GraphQL server errors without pretending media is available (6.477552ms)
✔ reject photo URL from mismatched shortcode (0.338857ms)
✔ fallback to /api/graphql when legacy endpoint returns HTML (1.206108ms)
✔ anonymous GraphQL HTTP 401 yields actionable upstream restriction (2.174271ms)
[Instagram public graphql] [{"path":"/graphql/query","reason":"NON_JSON"},{"path":"/api/graphql","reason":"NON_JSON"}]
[Instagram public graphql] [{"path":"/graphql/query","reason":"NON_JSON"},{"path":"/api/graphql","reason":"NON_JSON"}]
[Instagram photo diagnostic] [{"source":"graphql","error":"INSTAGRAM_GRAPHQL_NO_USABLE_METADATA"},{"source":"post","bytes":13,"hasMediaKeys":false,"images":0},{"source":"embed","bytes":13,"hasMediaKeys":false,"images":0}]
[Instagram public graphql] [{"path":"/graphql/query","status":403},{"path":"/api/graphql","status":403}]
[Instagram photo diagnostic] [{"source":"graphql","error":"INSTAGRAM_PUBLIC_SESSION_REQUIRED"},{"source":"post","http":403},{"source":"embed","http":403}]
✔ parse real album item URLs from nested sidecar and not cover alone (5.009522ms)
✔ return preview-only image selection without download URL (3.989397ms)
✔ empty public data must not invent image (1.825127ms)
✔ read Instagram JSON wrapped inside additionalDataLoaded script (0.512966ms)
✔ report restricted Instagram response rather than missing photo metadata (0.555093ms)
✔ recover post images from a mixed Instagram bootstrap script (0.358606ms)
✔ recover sidecar JSON when wrapped by other bootstrap fields (0.506433ms)
✔ read Instagram carousel_media with image_versions2 candidates and select largest available (0.627751ms)
✔ decode media stored as JSON string inside Instagram hydration (0.340057ms)
✔ HTTP, mocked CDN, preserve 1 selected indices (81.481931ms)
✔ HTTP, mocked CDN, preserve 4 selected indices (11.622992ms)
✔ HTTP, mocked CDN, preserve 15 selected indices (15.267955ms)
✔ HTTP, mocked CDN, preserve 34 selected indices (29.376437ms)
✔ invalid snapshot, URL mismatch and duplicate indices (42.217181ms)
✔ reject JSON masquerading as JPEG (1.962251ms)
✔ map upstream TimeoutError and release busy lock (2.739774ms)
✔ map upstream TypeError and release busy lock (2.558774ms)
✔ video/audio reject stale or wrong-kind snapshots before contacting an upstream (4.723971ms)
✔ reject private endpoints, unknown hosts, and similar deceptive hostnames (2.625392ms)
✔ no verification means selected images never trigger a fetch (1.70389ms)
✔ download one independently verified image with strict JPEG signature (2.5525ms)
✔ bundle two verified images into a readable ZIP (2.002705ms)
✔ no selection and duplicate selection rejected (0.357064ms)
✔ more than 12 selected photos is allowed when files are small and verified (8.987196ms)
✔ allow first-party TikTok imagePost original without watermark flag (0.696126ms)
✔ reject thumbnail-only and spoofed original source kinds (1.065765ms)
✔ Douyin first-party image-post original downloads without reinspection (0.761649ms)
✔ Douyin cover-only preview remains unavailable for photo download (0.260135ms)
✔ preview JS parses and has one-tap Paste workflow (10.342191ms)
✔ iPhone gallery share includes every checked photo and has no six-image cap (2.810409ms)
✔ select 15 photos yields exactly 15 files in one share payload (8.308949ms)
✔ missing image must not open a partial share payload (6.126516ms)
✔ shortcut link opens preview and submits once with decoded URL (2.371046ms)
✔ supported platforms (2.102385ms)
✔ reject private or dangerous URLs (0.544881ms)
✔ no automatic watermark fallback (0.165538ms)
✔ four fixture links accepted and classified (2.441921ms)
✔ resolve Douyin short links to video and note (0.968576ms)
✔ reject Douyin redirects to unsafe hosts (0.673717ms)
✔ Chinese Douyin copy-share text extracts URL (0.407543ms)
✔ platform detection never claims known type for bare short link (1.259524ms)
[social inspection] instagram RESTRICTED Login required
✔ recognize video / multi-media post routes and reject hostile domains (1.833584ms)
✔ normalize an Instagram carousel and leave downloading disabled (1.051776ms)
✔ rank highest quality Facebook metadata without exposing media URL (1.079734ms)
✔ fail closed for Instagram login wall (2.029816ms)
✔ Threads public URL is accepted but not presented as verified download (1.480124ms)
✔ Threads share link resolves to a post without fetching unrelated sites (0.859758ms)
✔ Threads redirects to other domains are blocked (0.363837ms)
✔ Threads OG video marks a candidate but never exposes video download URL (0.531953ms)
✔ extract every photo in an imagePost from TikTok hydration JSON (3.377391ms)
✔ reject invalid and duplicated source image links (2.136628ms)
✔ missing JSON does not invent album photos (1.297634ms)
✔ displayImage-only photo never pretends to be a source image (0.310473ms)
✔ resolve short URL into video path and strip tracking query (2.52988ms)
✔ allow photo redirect (0.294985ms)
✔ reject redirect to untrusted host or HTTP (0.267055ms)
✔ preserve normal video URL (0.122416ms)
✔ two parallel calls, ordered MP4 zip (8.618484ms)
✔ isolates exceptions, false MP4 and invalid host (2.881778ms)
✔ duplicate address, identical data and odd tail (0.891273ms)
✔ reserve slots before resolution and release on failure (2.885814ms)
✔ HTTP invalid or unavailable groups return no archive (43.32222ms)
✔ rank highest clean format, ignoring watermarked 4K and audio (1.718486ms)
✔ metadata without explicit no-watermark evidence must be rejected (0.806608ms)
✔ clean video download selects 1080p mp4 and fixed file name (8.61964ms)
✔ do not download when metadata is watermarked only (0.258175ms)
✔ photo links are never passed to yt-dlp (0.21006ms)
✔ explicit no-watermark metadata flag is sufficient without format name (0.12012ms)
✔ an explicit watermark flag cannot be overridden by a format name (0.06893ms)
✔ TikTok play_addr sources are eligible without explicit watermark labels (0.071872ms)
✔ Never select known-watermarked TikTok download address (0.071379ms)
✔ Do not mistake download_addr for playback even if called clean (0.046372ms)
✔ real TikTok 720p bytevc1 bitrateInfo formats without notes are eligible (0.161493ms)
✔ watermarked bitrateInfo variants stay excluded (0.08856ms)
ℹ tests 112
ℹ suites 0
ℹ pass 112
ℹ fail 0
ℹ cancelled 0
ℹ skipped 0
ℹ todo 0
ℹ duration_ms 793.777815
ℹ start of coverage report
ℹ ------------------------------------------------------------------------------------------------------------------------------------------
ℹ file                      | line % | branch % | funcs % | uncovered lines
ℹ ------------------------------------------------------------------------------------------------------------------------------------------
ℹ src                       |        |          |         |
ℹ  audio-download.mjs       |  86.46 |    73.17 |   60.00 | 18-29 68
ℹ  douyin-original.mjs      |  78.72 |    39.29 |   85.71 | 49-53 58-60 76-81 88-93
ℹ  douyin-photos.mjs        |  83.48 |    77.42 |   90.91 | 97-115
ℹ  douyin-share.mjs         |  86.43 |    59.78 |   64.29 | 16 23-24 35 43-44 60 69-70 120-129
ℹ  formats.mjs              |  95.83 |    66.67 |  100.00 | 22
ℹ  inspect.mjs              |  11.58 |   100.00 |    0.00 | 11-13 15-95
ℹ  inspection-snapshots.mjs | 100.00 |    88.89 |  100.00 |
ℹ  instagram-graphql.mjs    |  95.24 |    62.67 |   80.00 | 7-11
ℹ  instagram-photos.mjs     |  99.35 |    74.62 |   94.12 | 74
ℹ  photo-download.mjs       |  94.96 |    76.54 |  100.00 | 83-87 110
ℹ  samples.mjs              | 100.00 |   100.00 |  100.00 |
ℹ  server.mjs               |  38.44 |    49.32 |   66.67 | 53-56 59-64 66-68 70-75 77-79 81-83 85-87 89-91 171-181 196-206 209-223 226-410
ℹ  share-links.mjs          |  83.33 |    56.52 |  100.00 | 14-16 43-47
ℹ  social-inspect.mjs       |  87.92 |    62.50 |  100.00 | 20-21 26 38-45 63 72-73 103 108 114 141
ℹ  tiktok-photos.mjs        |  36.44 |    78.05 |   80.00 | 44-118
ℹ  tiktok-redirect.mjs      |  80.65 |    61.11 |  100.00 | 25-30
ℹ  video-batch.mjs          | 100.00 |    96.67 |   75.00 |
ℹ  video-download.mjs       |  97.00 |    72.88 |   85.71 | 67 73-74
ℹ ------------------------------------------------------------------------------------------------------------------------------------------
ℹ all files                 |  71.53 |    68.40 |   83.46 |
ℹ ------------------------------------------------------------------------------------------------------------------------------------------
ℹ end of coverage report
.................
----------------------------------------------------------------------
Ran 17 tests in 0.682s

OK
/health 200
/preview 200
```

Đo tải âm thanh, ảnh, nhiều video với upstream thật. Kiểm tra chữ ký, Share Sheet và album trên iPhone. Chưa có bằng chứng để dừng Render.

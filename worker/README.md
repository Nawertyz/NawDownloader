# Cloudflare Workers gateway

The Worker is a fixed-origin gateway for public content the user is authorized to save. Existing extraction, verification, Python/yt-dlp and media processing remain on Render. The Worker alone does not remove Render cold starts; benchmark real requests before changing the production shortcut. No content credentials, account cookies or arbitrary proxy destinations are accepted.

## Deploy

In Cloudflare Dashboard → Workers & Pages → Create application → import a Git repository, connect Nawertyz1405/NawDownloader and configure:

- Worker name: nawdownloader
- Production branch: cloudflare-worker
- Root directory: worker
- Build command: leave empty
- Deploy command: npx wrangler deploy

Or run from the repository checkout: `cd worker && npx wrangler deploy` with a logged-in Cloudflare account. No paid bindings are needed. Check the account is on Workers Free. The actual workers.dev URL is assigned by Cloudflare. Do not replace the working URL until health and real download tests pass.

## iOS Shortcuts

Use the actual deployed URL as base URL. Receive URL or text from Share Sheet, extract the first HTTPS URL, store it in post_url. If there is no URL, stop with a concise message.

1. POST /api/shortcut/inspect with JSON url = post_url.
2. Get Dictionary from the result. Read numeric success (1 means success) and items. Do not compare text "true", or display the entire response.
3. Read detectedType, snapshotId, and mediaCount. If success is not 1, display only message, then stop.
4. For images, choose image items with downloadable=true; retain the original index from each item. Avoid downloading preview images when the user selects all.
5. POST /api/download/image with url, numeric index, snapshotId. Save only actual returned image files to Photos. Handle JSON errors separately. For albums, /api/download/images supports indices as a JSON array and may return ZIP; unzip before saving. The origin has an album byte limit, so use sequential batches or individual files if needed.
6. Video and audio use the existing endpoints /api/download/video and /api/download/audio. Save authorized media only; retain actual error messages if unavailable.

## Smoke test

GET /health checks the Worker only. GET /origin-health checks Render. POST /api/shortcut/inspect and existing download endpoints require real permitted sample URLs. Check selection count, index, actual MIME type, photo album count, errors and elapsed time on iPhone. Keep the existing Render URL as fallback.

Run `node --test tests/worker.test.mjs` or `npm test`. Tests use mocked origin responses, not real social platform downloads.

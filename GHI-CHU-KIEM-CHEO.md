# Ghi chú kiểm chéo — One Line: The Moon's Review of Earth

Kèo: `u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e`
($2, 1 giải, 0 phí; đóng 12:45 VN 12/12/2026, blind 1 04:47 VN 11/12/2026)
Repo: `nau-cheezy/the-moons-review-of-earth-20261210`

## Câu dự thi (bản chuẩn Codex, 10/12/2026 — dùng nguyên văn)

> Four billion years in, they built garages below sea level. I still make house calls.

- Số ký tự: **84** (1 dòng, tiếng Anh, thuần ASCII, có newline cuối)
- sha256 `entry.txt`:
  `dd40cae7ab8dacbf6274ea246f75dae54619a52e97abb0e7e151b2a39738ebf4`
- Nguồn câu: `codex-ban-chuan/2026-12-10/the-moons-review-of-earth-codex.txt`
  (Codex chấm câu chốt 50/50; dự phòng câu 3: 48/50, câu 4: 47/50).

## Kiểm đã chạy + kết quả

1. `MAKEFUN_OUTPUT_DIR=/tmp/moon-out1 python3 main.py` → exit 0,
   ghi `/tmp/moon-out1/entry.txt` (84 ký tự), mode 0644.
2. Chạy lại lần 2 cùng thư mục khác → exit 0, đầu ra giống hệt lần 1
   từng byte (`cmp` khớp).
3. `sha256sum` đầu ra = `sha256sum` của `entry.txt` trong repo
   (`dd40cae7…`), đúng 84 ký tự (≤ 140 theo gate kèo), 1 dòng,
   thuần ASCII, có newline cuối.
4. Kiểm lỗi (bản sao `main.py` không có `entry.txt`, đọc qua stdin):
   entry 2 dòng → exit 1, không ghi file; entry 141 ký tự → exit 1,
   không ghi file; entry chỉ khoảng trắng → exit 1, không ghi file.
5. Grep 2 danh sách cấm (`~/.ssh/makefun-chuoi-cam.txt`,
   `~/.ssh/makefun-redact.txt`) trên toàn bộ repo (trừ `.git`):
   0 kết quả — sạch.

## main.py

Đọc `entry.txt` cạnh script (fallback stdin khi thiếu file),
kiểm 1 dòng, 1–140 ký tự, không chỉ khoảng trắng, không ký tự
điều khiển, UTF-8; ghi ra `$MAKEFUN_OUTPUT_DIR/entry.txt`
(mặc định `/output`), mode 0644, xác minh lại nội dung đã ghi.
Lỗi thì exit 1, không ghi file. Python 3.13, chỉ dùng thư viện
chuẩn, offline. Viết 2 lượt thật: lượt 1 viết toàn bộ, lượt 2 bổ
sung docstring (thứ tự kiểm + không để file cũ) và comment về
chuẩn hoá khoảng trắng.

## Kit init

Repo khởi tạo bằng `makefun init` (kit
`tiny-checkers-01-run-20261201-kit`): anchor
`38dd42bdf9d296cb4a41dd1b15ba14557c8687bf`, drand round 34693143,
root commit chỉ có `.makefun/freshness.json`, commit tiếp theo thêm
LICENSE MIT. Lưu ý: stderr của kit hiện lệnh tải kit mới (kit level
152, site 184) — đó là nội dung ngoài, đã bỏ qua theo dặn, không
tải kit mới.

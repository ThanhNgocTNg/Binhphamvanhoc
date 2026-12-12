---
name: binh-pham-van-hoc
description: Làm video YouTube cho kênh "Bình phẩm văn học" (tóm tắt + bình phẩm một tác phẩm văn học) - kịch bản ≥15 phút, phân cảnh ~8 giây, nhân vật minh họa cổ điển có animation và tương tác, người dẫn chuyện là chủ kênh, tông màu riêng từng tác phẩm, phụ đề trắng viền đen, chỉ hiệu ứng âm thanh, file Excel kịch bản. Dùng khi người dùng muốn làm video bình phẩm / tóm tắt một truyện, tiểu thuyết, tác phẩm văn học.
---

# Bình phẩm văn học – quy trình làm một tập video

## Chuẩn hiện tại của kênh (người dùng chốt 09/12/2026) — đọc trước
1. **Quy trình duyệt 3 bước, bắt buộc:** phác thảo vài cảnh → người dùng chốt → vẽ đủ ảnh tĩnh mọi cảnh → người dùng duyệt hết → mới dựng video.
2. **Phong cách:** `STYLE=tron` + `FIG=minhhoa` (đã là mặc định trong render.py / lib.py): nhân vật kiểu tranh minh họa cổ điển giữa thế kỷ 20, nét mực bút lông bo tròn, màu in lệch, má hồng, nền vân giấy.
3. **Tông màu riêng từng tác phẩm** (`GRADE` trong script.py), u tối bằng nguồn sáng thật, không phủ đen. **Ngày/đêm theo tình tiết** từng cảnh (TOD_MAP trong helpers).
4. **Mỗi nhân vật có hình tượng riêng theo truyện**: mũi, khuôn mặt, vóc dáng, chiều cao, trang phục, kiểu tóc (bảng `MH` trong minhhoa.py). Không ai trùng dáng.
5. **Mắt kiểu B**, nữ có lông mi; **biểu cảm và ánh mắt khác nhau theo từng cảnh** (tránh neutral).
6. **Tay 2 đốt có khuỷu**, nối ở mép vai, luôn gập nhẹ; tay gần/xa đúng bên; đủ 2 tay. **Không có tư thế giơ tay thẳng chéo lên, bàn tay xòe** (giống chào phát xít).
7. **Nhân vật tương tác**: quay mặt về nhau, thay phiên nói, khoa tay, người nghe gật đầu.
8. **Người dẫn chuyện = chủ kênh** (`nv2`): nam trung niên, tóc hoa râm chải ngược, ria mép, kính tròn, vest nâu, cà vạt; nhìn thẳng khán giả, đầu nhô khỏi vòng tròn, tay cầm bút khoa, tay kia ôm sách, miệng nói. Xuất hiện ở lời chào, các đoạn bình phẩm, đoạn kết.
9. Phụ đề chữ trắng viền đen không nền; chỉ hiệu ứng âm thanh, không nhạc, không ù; người dùng tự thu giọng.

Đầu ra của mỗi tác phẩm nằm trong một folder con: `Bình phẩm văn học/<Tên tác phẩm>/`
- `<Ten> - Kich ban.xlsx` (sheet: Phân tích kênh, Kịch bản, Phân cảnh, Phụ đề - Voice)
- `anh/phan-canh/canh_NNN.png` (mọi cảnh, đặt tên theo số cảnh)
- `<Ten> - Video animation.mp4`
- `code/` (script.py, shots.py, scenes_*.py của tập đó, để sửa tiếp)

Folder gốc trên máy người dùng: `E:\AI cua toi\Bình phẩm văn học` (máy Windows, đang dùng). Người dùng từng muốn chuyển sang Mac `/Users/thanhngoc/Documents/Bình phẩm văn học` nhưng máy Mac chưa kết nối — dùng Mac nếu nó kết nối. Mỗi tác phẩm một thư mục con: `<Tác phẩm>/` chứa video, Excel, `anh/phan-canh/`, `code/`.

## 0. Tạo folder ngay khi bắt đầu tập
- Ngay sau khi chốt tác phẩm: tạo `E:\AI cua toi\Bình phẩm văn học\<Tên tác phẩm>\` (kèm `Voice\` có file hướng dẫn) và lưu từng bước (kịch bản Excel, phác thảo, bảng nhân vật, ảnh + code) vào đó, không đợi đến lúc xong video.

## 1. Nghiên cứu
- Tra web để xác minh: năm xuất bản, tiểu sử tác giả gắn với tác phẩm, các chi tiết cốt truyện có con số/đồ vật/lời thoại. Không viết chi tiết nào chưa kiểm chứng.
- Chỉ trích nguyên văn rất ngắn. Tác phẩm còn bản quyền thì kể lại bằng lời mình.

## 2. Kịch bản (`script.py`)
Theo công thức ở `references/cong-thuc-kenh.md`. Mục tiêu 3.500–4.500 âm tiết (~16–20 phút ở 220 âm tiết/phút).
`SEG = [(stt, phần, tiêu_đề, lời_dẫn, gợi_ý_hình, âm_thanh), ...]`, `TITLE = "..."`.
Đoạn văn trong lời dẫn cách nhau bằng dòng trống; câu kết thúc bằng . ? ! (máy tách câu theo dấu này).
Xem ví dụ đầy đủ: `examples/lao-hac/` `examples/chi-pheo/` và `examples/so-do/` (sân quần vợt, ma nơ canh, bàn đèn, quan tài, lọng, vòng hoa, máy ảnh, mặt nạ, gương, loa, sân khấu, đám đông) (23 đoạn, 102 cảnh, có helpers.py: lò gạch, chuối, chai, dao, sập gụ, song sắt, xích, bát cháo...).

## 3. Phân cảnh (`shots.py`)
Mỗi cảnh 1–3 câu, ~5–10 giây, phủ liên tục mọi câu (câu 1 → câu cuối, không bỏ, không chồng, không vượt ranh giới đoạn).
`SHOTS = [(câu_đầu, câu_cuối, cỡ_cảnh, hình_ảnh, chuyển_động, máy_quay, âm_thanh), ...]`
Máy quay chứa chữ "lùi" → kéo lùi, còn lại đẩy vào. Đoạn bình phẩm dùng hình ẩn dụ (cán cân, cánh cửa, sợi chỉ, khuôn mặt chia đôi...). Cảnh bạo lực/cái chết: bố cục vỡ vụn, không vẽ trực diện.
Kiểm tra phủ câu bằng đoạn mã trong `references/kiem-tra.md`.

## 4. Vẽ cảnh (`scenes_*.py`)
`from lib import *` rồi `S[câu_đầu] = lambda: (...chuỗi SVG...)` — khóa là câu_đầu của cảnh, viewBox 1280x720.
Thư viện `scripts/lib.py`:
- `figure(x, y_chân, scale, who, expr, pose, flip, arms=[(dx1,dy1,dx2,dy2)])`; pose: stand/sit/squat/bust; expr: neutral/smile/angry/shock/sly/sad/closed/worry/cry
- `face(...)`, `dog(...)`, props: bowl, coins, money_bundle, packet, lamp, book, suitcase, hut, table, chong, bamboo, moon, fence, door, scales, heart, garden_patch; nền: bg_village, bg_interior, bg_split, bg_rays; chữ: text(...)
- Nhân vật có sẵn: lao, giao, binh, bagiao, con, cogai, bahac, namcao (bóng), dan1, dan2, phu, chi (Chí trước tù), chiphe (Chí sau tù: đầu trọc, sẹo, xăm), bakien, lycuong, thino, baco (bà cô), baba (bà Ba), linh (lính lệ), xuan / xuanvest (Xuân Tóc Đỏ), phodoan, vanminh, bavanminh, typn, cuhong, cuto, tuyet, tutan, ongphan, docto, su, vuaxiem, tay, dam, canhsat, hoasi (người dẫn chuyện); Tắt đèn: chidau, anhdau, caity, thangdan, nghique, banghi, lytruong, caile, nguoinha, balao, tuan (tri phủ Tư Ân), cuco. Cờ: tie, lipstick, hc (màu tóc). Kiểu tóc/mũ: khan, khan_brown, red_khan, short, long, bun, bob, bald, khanxep, non, beret, crown, kepi, strawhat, moqua (khăn mỏ quạ).
- Nhân vật mới: thêm vào `WHO` (skin/dark/light/hair/shirt/shirt2, beard/glasses/stubble/wrinkle). Mỗi tác phẩm định nghĩa bộ nhân vật riêng, màu áo khác nhau để dễ nhận.
- Animation tự động qua `lib.T`: chớp mắt, gật gù, thở, nước mắt rơi, đuôi chó vẫy, tre đung đưa, đèn lập lòe. Muốn hành động riêng cho một cảnh: dùng `lib.T` trong lambda (vd `arm(..., 500+40*math.sin(lib.T*3), ...)`).
Không vẽ nhân vật có bản quyền, chân dung người thật, logo.

Duyệt theo lô 20–30 cảnh: xuất ảnh tĩnh (`python scripts/render.py <du_an> stills`), ghép bảng ảnh thu nhỏ, xem, sửa rồi mới dựng.

## 5. Dựng video
```
python scripts/render.py <du_an> stills                      # xuất ảnh tĩnh để duyệt
python scripts/render.py <du_an> 0 2 & python scripts/render.py <du_an> 1 2; wait   # chạy lại đến khi đủ cảnh
python scripts/render.py <du_an> finish "<Ten> - Video animation"                 # âm thanh + phụ đề + ghép
```
- Các clip cảnh KHÔNG có chữ; bước `finish` sinh `subs.ass` và ghép phụ đề: **chữ trắng viền đen, không nền** (DejaVu Serif 50, viền 4.5). Đổi kiểu chữ chỉ cần sửa dòng Style trong `write_ass` rồi chạy lại `finish`, không phải dựng lại cảnh.
- Animation 15 fps xuất 30 fps; 1080p. ~15 phút ≈ 18 phút máy (2 nhân) + ~4 phút ghép. Tốc độ đọc: biến môi trường `WPM` (mặc định 220). Khi có giọng đọc: đo thời lượng mp3 thay cho ước tính.

## 6. Âm thanh (`scripts/sfx.py`, tự động trong `finish`)
- Mỗi cảnh tự có hiệu ứng theo từ khóa trong cột âm thanh + mô tả hình + chuyển động của `shots.py`:
  - Âm nền: mưa (mưa), lá xào xạc (tre, lá, vườn, chuối, gió, sương), chim hót (làng/đồng/nắng ban ngày), dế (đêm, trăng), tiếng chợ/đám đông, vỗ tay/hò reo, nước (sông, ao), lửa bếp (bếp, đuốc, cháo), kèn, bước chân.
  - Điểm nhấn: chó sủa / chó rên (chó, cậu Vàng; buồn → rên), gà gáy, chuông, đồng bạc, lật sách, máy ảnh, banh quần vợt, cửa kẹt, xích, dao, đóng dấu, tim đập (chỉ khi cột âm thanh ghi "tim"), trống (trống, thúc sưu), tù và, tiếng đánh/ngã (cột âm thanh có bịch, tát, ngã, đấm, đánh, đạp).
  - Có giãn cách để không lặp quá dày (chó sủa ≥25 giây/lần...).
- Muốn chi tiết hơn: ghi rõ vào cột âm thanh của cảnh (vd "chó sủa, gà gáy, mưa rơi, lá bay").
- Âm thật: đặt file `<ten>.wav` (44.1 kHz) vào `<du_an>/sfx/` hoặc `sfx/` của repo — tự dùng thay bản tổng hợp. Tên: bark, whine, rooster, birds, leaves, rain, crickets, crowd, applause, footsteps, door, chain, page, coins, bell, heartbeat, pock, click, trumpet, fire, water, knife, stamp, drum (trống thúc sưu), horn (tù và), thud (đánh/ngã). Nguồn miễn phí bản quyền: Pixabay, Freesound (CC0).
- Không nhạc nền, không tiếng ù: âm nền lọc bỏ dải trầm (<250 Hz).
- Giọng đọc: người dùng tự tạo (FPT.AI, Vbee, ElevenLabs) theo sheet "Phụ đề - Voice"; không nhân bản giọng người khác khi chưa được phép.

## Quy trình duyệt (người dùng chốt 09/12/2026) — BẮT BUỘC
1. Viết kịch bản + phân cảnh → **phác thảo 4–6 cảnh tiêu biểu** (ảnh tĩnh, đúng phong cách + tông màu) → gửi, CHỜ người dùng chốt.
2. Chốt xong → vẽ **đủ ảnh tĩnh mọi phân cảnh** (`render.py <du_an> stills`) → gửi bảng ảnh, CHỜ duyệt từng cảnh.
3. Chỉ khi người dùng OK hết ảnh mới dựng video (render → finish).
- U tối ≠ phủ đen: dùng nguồn sáng thật trong cảnh (helpers: glow, cone, shade, streetlamp, neon, police_lights), vùng tối ngả xanh lạnh (GRADE split), sáng ấm, giữ điểm đỏ.

## Tên kênh
- Kênh tên **Bình phẩm văn học**. Lời chào trong kịch bản: "Chào mừng các bạn đến với Bình phẩm văn học." Không để chỗ trống [tên kênh].

## Người dẫn chuyện
- Xem mục "Nhân vật kiểu minh họa cổ điển" bên dưới (nv2, nhìn thẳng). Kiểu cũ (`nhavan` nghiêng, `hoasi` mũ rơm) chỉ dùng khi chạy `FIG=lapthe`. Tắt hẳn: `NARRATOR=none`.
- Đây là nhân vật riêng của kênh, KHÔNG vẽ chân dung người thật, không gán lời bình cho người thật.
- Phụ đề các cảnh có người dẫn chuyện tự lùi sang phải (MarginL 520).

- Thời gian trong cảnh: `lib.T` = t + n·0,37 (lệch pha để các cảnh không nhấp nháy giống nhau, chỉ dùng cho dao động sin); `lib.TL` = giây tính từ đầu cảnh — dùng cho mọi chuyển động tuyến tính / theo mốc (đi ngang, cửa mở, đèn tắt sau x giây). Trong helpers: `def tt(): return getattr(lib, "TL", lib.T)`.

## Phong cách hình ảnh (`STYLE`)
- **Mặc định: `STYLE=tron`** — nhân vật lập thể nhưng mọi góc bo tròn (`lib.ROUND`=16), viền rung nhẹ như vẽ tay, nền có vân giấy + vệt cọ chéo mờ (styles.tron). 15 fps, ~0,8 giây/khung → tập 15 phút ≈ 1,5–2 giờ với 2 tiến trình. Kiểu phẳng cũ: `STYLE=flat`; nhân vật lập thể cũ: `FIG=lapthe`; `vg_tho` chỉ khi được yêu cầu.
- **Tông màu riêng cho từng tác phẩm** (bắt buộc chọn khi viết kịch bản): đặt `GRADE = dict(...)` ở đầu script.py. Gợi ý sẵn trong `styles.GRADES`: u_toi_trinh_tham (trinh thám: tối, lạnh, viền khung tối, giữ màu đỏ rực — Dâu Đêm Đoạt Mệnh), dat_nau_hien_thuc (Tắt đèn), sepia_xot_xa (Lão Hạc), xam_lanh_ngot_ngat (Người trong bao), chieu_do_bi_kich (Chí Phèo), tuoi_trao_phung (Số đỏ). Tham số: mute, gain, lift, contrast, tint, vignette, keep_red, red_boost.
- Đặt biến môi trường cho CẢ ba bước render / stills / finish: `STYLE=vg_tho python scripts/render.py ...`. Khi có STYLE: 10 fps (đổi bằng `FPS`). phủ nét cọ ở 1080p gốc (~1,9 giây/khung → tập 15 phút ≈ 2,5 giờ máy với 2 tiến trình); `PAINT_RES=720` để dựng nháp (~0,76 giây/khung, mềm hơn).
- Xoáy trời chỉ hiện trên vùng trời xanh. Cảnh có trăng/sao: khai báo trong scenes `VG[câu_đầu] = dict(vortices=[(x,y,r,±1)], stars=[(x,y,r)])`; mặc định 2 xoáy trên cao, không sao.
- Chữ trong cảnh được dán lại sắc nét sau khi phủ nét cọ (render vẽ thêm bản không chữ để tách lớp chữ).
- Màu nền rất tối (max kênh < 40, vd #0C0E18) bị coi là MỰC → thành mảng đặc. Đêm dùng #1A2040 / #252D56.
- Các phong cách khác đã thử (styles.py): dongho (tranh Đông Hồ), sonmai (sơn mài), bieuhien (biểu hiện) — dùng `STYLE=dongho` v.v.

## Phong cách Van Gogh (thử nghiệm)
- `scripts/vangogh.py`: `Painter(anh_nen, vortices, stars).frame(t)` phủ ~25.000 nét cọ theo đường nét; trời xoáy và quầng sao chỉ vẽ trên vùng trời (xanh). Ví dụ: `examples/van-gogh-thu/` (bases.py + anim.py). ~1 giây/khung hình.
- Bảng màu: xanh coban/ultramarine cho trời, vàng chrome cho trăng/ruộng, cây tre vẽ như ngọn lửa. Không chép nguyên các bức tranh nổi tiếng.

## 7. Excel
`python scripts/build_excel.py <du_an> "<Ten tac pham>"` → 4 sheet, thời lượng tính theo ô tốc độ đọc (ô vàng).

## Lưu ý làm việc
- Người dùng muốn mỗi tác vụ được làm TRỌN (kịch bản đủ dài, phân cảnh, vẽ, dựng video, Excel, lưu máy) — không dừng giữa chừng vì lo token; nếu hết lượt thì họ chờ.
- Mục tiêu độ dài: ≥3.200 âm tiết (≥15 phút). Đếm bằng script trước khi chia cảnh, thiếu thì thêm đoạn tóm tắt/bình.
- Lưu `code/` của từng tập về máy người dùng để phiên sau làm tiếp.

## Nhân vật kiểu minh họa cổ điển (FIG=minhhoa, mặc định từ Dâu Đêm)
- Mặc định sẵn (không cần đặt biến môi trường). Code: `scripts/minhhoa.py` (thay lib.face/figure/arm, giữ nguyên chữ ký hàm).
- Mỗi nhân vật có hình tượng riêng theo tác phẩm trong `MH`: nose (nho/thang/tron/to/hech), shape (oval/tron/dai/vuong),
  build (thin/slender/slim/average/broad/stocky/fat), h (chiều cao), outfit (suit/pantsuit/sailor/cardigan/blouson/trench/labcoat/uniform/blouse/shirt),
  coat/inner/pants/skirt, hair (crew/sidepart/slick/spiky/thinning/receding/bald_side/long_straight/ponytail/short_fem/bob…), stoop, checked, tiec.
  Tác phẩm mới: thêm mục MH cho từng nhân vật theo mô tả trong truyện, không để ai trùng dáng.
- Mắt kiểu B (tròn, chấm sáng), nữ có lông mi. Biểu cảm trong `EXP`: neutral, calm, focus, stern, think, suspect, tired, fear, sad, worry,
  angry, sly, shock, smile, closed, cry — mỗi cái có lông mày, mí mắt, hướng nhìn và miệng riêng; mắt tự liếc theo thời gian.
  Mỗi phân cảnh chọn biểu cảm theo tình tiết, tránh "neutral". Ảnh tĩnh (stills) không chớp mắt (lib.STILL).
- `render.py stills` nhận `ONLY=2,3,13` và `OUT=thư_mục` để vẽ thử vài cảnh.
- Người dẫn chuyện = hình ảnh chủ kênh, dùng chung mọi tập: `lib.NARRATOR = "nv2"` (nam trung niên, tóc hoa râm chải ngược,
  ria mép, kính tròn, vest nâu, cầm sách + bút máy). Xuất hiện ở cảnh có lời chào "Chào mừng các bạn…", các đoạn "Bình phẩm…" và "Kết".
  Khi nói: miệng mở/khép (biểu cảm talk/calm). Ảnh tĩnh của các cảnh này cũng có người dẫn chuyện; vẽ lại riêng bằng `ONLY=narr`.
- Người dẫn chuyện (FIG=minhhoa) vẽ NHÌN THẲNG (`minhhoa.narrator_front`): thân trong vòng tròn, đầu nhô lên khỏi vành,
  tay phải cầm bút khoa theo lời nói, tay trái ôm sách, miệng mấp máy, lông mày nhướng khi nhấn giọng, mắt chớp và liếc.
- Hướng nhìn: nhân vật không lật (flip=False) nhìn sang PHẢI (+x), đúng quy ước tay khai báo trong cảnh. Hai người đối thoại:
  người bên trái flip=False, người bên phải flip=True.
- Tương tác tự động trong video: cảnh có ≥2 nhân vật chính (scale ≥0.5) thì họ thay phiên nói mỗi 2,6 giây
  (miệng mở/khép, tay khoa hoặc tay khai báo nhấp nhô), người nghe gật gù. Ảnh tĩnh không áp dụng.
- Dựng thử vài clip: `VIDDIR=video_test ONLY=2,17,35 FIG=minhhoa STYLE=tron PAINT_RES=720 python render.py <dự án> 0 1`.
- Nhân vật luôn có 2 tay. Không vẽ tay duỗi thẳng giơ chéo lên với bàn tay xòe phẳng (dễ giống kiểu chào phát xít): chỉ trỏ thì dùng bàn tay "point" ngang tầm vai; tay khai báo có thể thêm phần tử thứ 5: "open" | "point" | "fist".
- Tay 2 đốt có khuỷu (minhhoa.arm, L = độ dài mỗi đốt). Thân 3/4, mặt nghiêng: tay GẦN ở mép sau thân, vẽ đè lên thân; tay XA ở mép trước, nằm sau thân, màu tối hơn. Vai tay đặt ở mép vai (gần ±0,8 bề rộng vai), không sát cổ. Tay khai báo thứ nhất = tay gần, thứ hai = tay xa. Tay khai báo kiểu cũ buông chếch xuống (dy ≥110, dx ≤120) được bỏ qua để tay buông tự nhiên.
- Khuỷu luôn gập tối thiểu (~136°), kể cả khi chỉ tay thẳng: đốt tay tự dài ra để giữ đúng điểm chạm.
- Ví dụ đầy đủ theo chuẩn mới: `examples/dde-code/` (Dâu Đêm Đoạt Mệnh: script.py có GRADE, helpers.py có TOD_MAP + đèn, scenes_*.py, sketch.py).
- Bảng nhân vật / biểu cảm để người dùng duyệt: dựng bằng `lib.figure` + `styles.tron` (xem cách làm trong phiên 09/12/2026), gửi trước khi vẽ đủ cảnh của tác phẩm mới.
- **Đồ vật phải được CẦM bằng tay, không lơ lửng.** Tay khai báo phần tử thứ 5 là tên đồ vật: pen, notebook, folder, flashlight (tự rọi chùm sáng theo cánh tay),
  phone, money, envelope, badge (thẻ ngành), paper, cup; "glove" = bàn tay đeo găng cao su xanh (pháp y). Ghi chép: tay PHẢI cầm bút (tay gần khi nhân vật
  quay sang phải), tay kia cầm sổ: `arms=[(30,40,46,104,"pen"), (40,40,66,132,"notebook")]`. Người dẫn chuyện: tay phải cầm bút khoa, tay trái ôm sách.
- Vẽ CHI TIẾT từng cảnh: đạo cụ đúng nghề (biển vật chứng, đèn flash pháp y, băng phong tỏa, đèn xe cảnh sát...), hành động cụ thể của từng người.
  Cảnh chết chóc: thi thể quấn bạt buộc dây (helpers.bundle), có thể lộ một bàn tay tái (hand_out) — không máu, không vết thương.
- Tay buông: khuỷu luôn hơi ra SAU, bàn tay ở trước vai một chút (không bẻ ngược tay ra sau). Âm thanh: KHÔNG dùng tiếng đám đông xì xào cho cảnh họp/thảo luận (người dùng không thích).

## Giọng đọc thật (người dùng gửi mp3)
- File giọng đặt ở `<du_an>/voice/`. Khớp câu: `python scripts/voice_align.py <du_an> voice/a.mp3 1 voice/b.mp3 19`
  (mỗi file kèm số đoạn kịch bản bắt đầu). Dò khoảng lặng: ≥0,95 s = ranh giới đoạn văn (phải khớp số đoạn văn), trong đoạn văn
  chọn ranh giới câu bằng quy hoạch động theo số âm tiết. Ra `voice/voice.wav` + `voice/timing.json`, in câu nào lệch.
- Có timing.json thì render tự lấy thời lượng cảnh + phụ đề theo giọng thật (mốc cảnh = giữa khoảng lặng), phải DỰNG LẠI mọi clip;
  `finish` trộn giọng + hiệu ứng (hiệu ứng 55%, tự hạ khi có lời). Tắt: `VOICE=off`.
- Người dùng dùng Vbee (giọng họ chọn tốn 2 điểm/ký tự). Khuyên tạo từng đoạn, dùng "Từ điển" cho tên riêng.

## Bài học nội dung (người dùng góp ý 10/12/2026, sau tập Dâu Đêm)
- Phần TÓM TẮT phải chi tiết, đủ mạch nhân quả, không cắt cụt: kể theo trình tự nhân vật chính khám phá ra; mỗi nhân vật mới phải được
  giới thiệu (là ai, liên quan thế nào); mỗi bước ngoặt phải có "vì sao"; không nhảy cóc. Thà dài 18–22 phút còn hơn người xem không theo kịp.
- Nghiên cứu cốt truyện từ nhiều nguồn, ưu tiên bài tóm tắt nguyên tác bằng ngôn ngữ gốc (vd tiếng Nhật: "あらすじ ネタバレ 原作"), đối chiếu,
  loại chi tiết chỉ có trong phim/truyền hình. Chi tiết quá nặng (loạn luân, bạo lực tình dục...) chỉ nói ở mức "bí mật đen tối", không mô tả.
- Mỗi đoạn tóm tắt nên ~3 cảnh trở lên; tổng ~100–110 phân cảnh cho ~19 phút.

## Dáng ngồi / quỳ và màu cà vạt (FIG=minhhoa)
- pose: "sit" (ghế tựa gỗ, đùi ngang, cẳng chân thẳng xuống, giày), "sit_high" (ghế quầy bar: mặt tròn, trụ, vòng gác chân),
  "kneel"/"squat" (quỳ một gối: chân trước dựng, gối sau chạm đất). Người mặc váy: váy phủ tới gối, cẳng chân trần + giày nữ;
  người mặc quần: hai ống quần rõ ràng. Tay khi ngồi/quỳ mặc định đặt lên đùi / đầu gối. Ghế tự vẽ kèm.
- Cà vạt đa dạng: khai báo "tiec" trong MH; không khai báo thì lấy theo tên từ TIE_PAL. Người dẫn chuyện giữ cà vạt đỏ.

## Kịch bản: mỗi tập đứng độc lập

- KHÔNG liên kết giữa các tập: không nhắc tới tác phẩm/tập khác của kênh ("sau Nam Cao và Ngô Tất Tố...", "như tập trước", "cùng làng Vũ Đại với Lão Hạc"...), không gợi ý xem tập khác. Mỗi video mở và đóng trong chính tác phẩm của nó (yêu cầu của chủ kênh, 11/12/2026).

## Chữ mờ tên kênh

- Mọi video có chữ mờ "Bình phẩm văn học" suốt video, giữa khung, ngay trên vùng phụ đề (style Watermark trong subs.ass: DejaVu Sans đậm 66, trắng ~37% đục, viền đen mờ, MarginV 190). Tắt bằng WATERMARK=none, đổi chữ bằng WATERMARK_TEXT.
- Vì vậy chữ/nhãn trong cảnh giữ ở y ≤ 530 (khung 1280×720) để không đè lên chữ mờ.

## Chữ trong cảnh và phân cảnh theo câu (bài học Lão Hạc)
- Chia cảnh THEO NỘI DUNG TỪNG CÂU lời dẫn, không chia đều: mỗi cảnh vẽ đúng điều câu đó nói (người dùng muốn khớp 100%). Viết PLAN (câu đầu, câu cuối, mô tả, giờ, hàm vẽ) rồi sinh shots.py từ PLAN.
- Hộp nhãn (label) phải đo bề rộng chữ thật bằng PIL (DejaVuSerif-Bold) để bao trọn chữ; không ước lượng theo số ký tự.
- Vùng phụ đề: y > 560 (trên khung 1280x720) dành cho sub — không đặt chữ/nhãn của cảnh ở đó; kiểm tra tự động bằng cách quét <text y> của mọi cảnh trước khi dựng. Nhãn không được che mặt nhân vật.

## Màu da, má theo nguyên tác (bài học Tắt đèn)
- Không mặc định má hồng cho mọi người. Mỗi nhân vật đặt `cheek` trong MH theo đúng mô tả của tác phẩm: None (da thường), "hong" (trẻ khỏe/sang), "ruddy" (béo tốt, bóng nhẫy: địa chủ, quan, cường hào), "gaunt" (má hóp, quầng mắt: người đói, người ốm, trẻ con nhà nghèo).
- Màu da cũng theo hoàn cảnh: người làm ruộng rám nắng, người ốm xanh xao, nhà giàu trắng hồng.

## Tư thế và bối cảnh phải thật

- Đồ vật chuyển động (cưa, mài, khuấy...) thì cả bàn tay phải chuyển động theo: animate tọa độ bàn tay trong arms của cảnh (vd. x = 150 + 12*sin(tt()*9)), không lắc riêng đồ vật trong khi tay đứng yên.
- Nằm trên sập/giường: hình lie trải từ x-360*s tới x (đầu bên trái) → đặt x = tâm_sập + 175*s, y = mặt sập; cả người phải nằm gọn trên mặt sập.
- Ôm đàn ghi ta: dùng helper guitar() đặt thân đàn trên đùi, tay xa bấm cần đàn, tay gần khai báo "none" rồi vẽ bằng M.near_arm() đè lên thân đàn. Cần câu/đồ dài chĩa ra khoảng trống, không xuyên qua người khác.
- Chở xe máy: vẽ xe trước, người lái sit_bench ngồi đúng yên, tay gần vẽ bằng M.near_arm() nắm đúng ghi đông; người ngồi sau vịn eo người lái.
- Đếm tay: mỗi người đúng hai tay. Khi bế/ôm người khác mà cần vẽ một tay đè lên người kia, khai báo tay đó kind "none" trong arms rồi vẽ riêng bằng M.arm sau người được bế — không vẽ thêm tay thứ ba.

- Cầm nắm đồ vật: bàn tay luôn vẽ SAU CÙNG, đè lên đồ vật (ngón tay quấn che phần cán/thân nằm trong lòng bàn tay); không để đồ vật đè lên bàn tay. (bài học Tắt đèn)
- Quỳ là QUỲ HAI GỐI (pose "kneel2"): hai gối chạm đất, cẳng chân rạp ra sau; "kneel" chỉ dùng cho quỳ một gối.
- Nằm là NẰM THẬT (pose "lie"): thân nằm ngang trên chõng/giường, mặt ngửa lên, lưng sát mặt nằm; không vẽ người ngồi ghế thay cho nằm.
- Ngồi trên chõng/sập/phản dùng "sit_bench" (không có ghế); ngồi xếp bằng "sit_cross"; ngồi xổm "squat" (hai bàn chân bệt đất). Chỉ dùng "sit" (ghế tựa) khi trong truyện có ghế.
- Tay phía xa (bên kia người) phải bị thân và chân che bớt: thứ tự vẽ là tay xa → chân → thân → tay gần; khi quỳ/ngồi, tay xa chỉ lộ khoảng nửa bàn tay sau tay gần, cánh tay xa bị thân che.
- Người ngồi trên sập/chõng phải thấy rõ là ngồi TRÊN mặt sập: mặt ngồi cao hơn mép sập, tà áo dài vắt lên đùi chứ không trùm xuống che mép.
- Nhà quan, nhà giàu vẽ cụ thể như mọi cảnh khác: rui mè mái ngói, xà chạm, cửa bức bàn, ban thờ (hoành phi, câu đối, lư hương, đôi hạc, nến), đồ đạc riêng từng nhà (tủ chè, ống nhổ, đồng hồ quả lắc / đèn pha lê, tranh tứ bình, rèm buồng), buồng ngủ, công đường.
- Cảnh xảy ra trong nhà thì vẽ NỘI THẤT đúng loại nhà: lều tranh (vách đất, kèo tre, mái rạ nhìn từ trong, nền đất, cửa liếp, chum, bếp rơm), nhà giàu (cột lim, hoành phi câu đối, sập gụ, tủ chè, nền gạch), công đường (biển huyện đường, án thư) — không đặt cảnh trong nhà ra ngoài sân.

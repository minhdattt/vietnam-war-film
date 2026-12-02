# Chiến tranh Việt Nam (bản demo 60 giây)

Tài liệu lịch sử 1945–1975, 14 câu, khoảng 60 giây. Xem [beats.md](beats.md) để duyệt nội dung.

| File | Việc |
| --- | --- |
| [script.json](script.json) | lời đọc (text / spoken / hero / typed) và fact_notes |
| [photos.json](photos.json) | 6 ảnh đề xuất từ Wikimedia Commons, chưa tải và chưa kiểm giấy phép |
| [map.json](map.json) | bản đồ Việt Nam (mercator) với Hà Nội, Điện Biên Phủ, vĩ tuyến 17, Đà Nẵng, Sài Gòn |
| beats.md | bảng beat để duyệt (thay bản do make_beats.py sinh ra) |
| scene.py | chưa viết, phải chờ giọng đọc thật để có timing |

## Render trên GitHub (không cần máy tính)

Workflow [vietnam-film.yml](../../.github/workflows/vietnam-film.yml): push repo lên GitHub, vào tab Actions, chọn
"Vietnam war film (draft)", bấm Run workflow. Nó tải ảnh (và từ chối ảnh không rõ giấy phép), dựng bản đồ,
đọc thử bằng espeak-ng tiếng Việt, render 15 ảnh still và video nháp 1280x720. Tải artifact
`vietnam-war-draft` về xem trước. `scene.py` chưa từng được chạy, nên lần đầu rất có thể cần chỉnh tọa độ
sau khi xem ảnh still.

## Giọng đọc

`tts_edgetts.py` dùng Microsoft Edge TTS (miễn phí, không cần tài khoản) với giọng tiếng Việt thật, thay cho
espeak-ng nghe không ra chữ. Mỗi câu được đọc riêng nên bỏ được bước cắt take:

```bash
pip install edge-tts
python films/vietnam-war/tts_edgetts.py --project films/vietnam-war --voice vi-VN-NamMinhNeural
python skills/cinematic-film/scripts/build_narration.py --project films/vietnam-war
```

Muốn giọng nữ thì dùng `--voice vi-VN-HoaiMyNeural`, đọc chậm hơn thì `--rate -5%`.

## Thứ tự chạy (trên máy có Python)

```bash
S=skills/cinematic-film/scripts
python $S/get_fonts.py --project films/vietnam-war          # rồi thay fonts/cond.ttf bằng Oswald (có đủ dấu tiếng Việt)
python $S/make_beats.py --project films/vietnam-war
python $S/fetch_commons.py get --project films/vietnam-war  # xem credits.md, thay ảnh nào không rõ giấy phép
python $S/make_map.py --project films/vietnam-war
python $S/prep_assets.py --project films/vietnam-war
python $S/tts_say.py --project films/vietnam-war --voice vi   # cần espeak-ng; bản cuối dùng TTS tiếng Việt tốt hơn
python $S/split_takes.py --project films/vietnam-war
python $S/build_narration.py --project films/vietnam-war
```

Rồi viết `scene.py` theo timing có thật, render `--probe` từng câu, và chỉ khi ảnh still đã đúng mới render draft.

## Chưa xử lý

- Ảnh P01 (Dinh Độc Lập) là ảnh hiện nay, không phải 30/4/1975: phải ghi rõ trên màn hình, không được để người xem hiểu nhầm.
- Chưa có ảnh xe tăng 30/4/1975 đã xác nhận miễn phí bản quyền.
- Con số thiệt hại của người Việt dao động rất rộng giữa các nguồn, nên giữ cách nói "ước tính hàng triệu".

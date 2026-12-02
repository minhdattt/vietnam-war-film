# Chiến tranh Việt Nam 1945–1975 (bản 5 phút)

Tài liệu lịch sử, 66 câu, khoảng 5 phút, 11 chương. Gọi "Bác Hồ" xuyên suốt, chỉ dùng tên đầy đủ khi nói tên
chiến dịch ("Chiến dịch Hồ Chí Minh") hoặc tên thành phố ("thành phố Hồ Chí Minh").

| Chương | Câu | Nội dung |
| --- | --- | --- |
| 1 Mở đầu | 1–4 | 30.4.1975, Dinh Độc Lập, Bác Hồ đã đi xa gần sáu năm trước, tiêu đề |
| 2 Độc lập | 5–10 | Cách mạng Tháng Tám, Tuyên ngôn Độc lập, toàn quốc kháng chiến 1946 |
| 3 Điện Biên Phủ | 11–17 | 56 ngày đêm, 7.5.1954, Hiệp định Genève, vĩ tuyến 17, tổng tuyển cử 1956 không diễn ra |
| 4 Hai miền | 18–24 | Việt Nam Cộng hòa 1955, di cư, đường Trường Sơn 1959, Mặt trận 1960, đảo chính 1963 |
| 5 Leo thang | 25–31 | Vịnh Bắc Bộ 1964, Sấm Rền 1965, Đà Nẵng 1965, câu nói 1966 của Bác, 543.000 lính Mỹ |
| 6 Trên chiến trường | 32–35 | Ném bom miền Bắc, vượt Trường Sơn, chất diệt cỏ 1961–1971 và hậu quả |
| 7 Mậu Thân | 36–41 | Tết Mậu Thân, Huế, Johnson ngừng ném bom và không tái tranh cử |
| 8 Bác ra đi | 42–47 | Paris 1968, Bác Hồ mất 2.9.1969, Di chúc, chiến tranh lan sang Lào và Campuchia, B-52 1972 |
| 9 Hiệp định Paris | 48–51 | Ký kết 27.1.1973, rút quân, trao trả tù binh, cắt viện trợ 1974 |
| 10 Năm 1975 | 52–59 | Tây Nguyên, Buôn Ma Thuột, Huế, Đà Nẵng, Chiến dịch Hồ Chí Minh, di tản, 30.4.1975 |
| 11 Sau chiến tranh | 60–66 | Thống nhất 1976, thiệt hại, di chứng, quan hệ với Mỹ 1995, di nguyện của Bác |

Trích dẫn trong phim: lời mở đầu Tuyên ngôn Độc lập (1945), Lời kêu gọi Toàn quốc kháng chiến (1946),
"Không có gì quý hơn độc lập, tự do" (1966), và Di chúc của Bác. Cả bốn đều là nguyên văn.

## Chạy

Workflow [vietnam-film-5min.yml](../../.github/workflows/vietnam-film-5min.yml) tự chạy khi push thay đổi
trong thư mục này. Render 5 phút ở 1280x720 mất khoảng 20–30 phút; tải artifact `vietnam-war-5min-draft`.

Trên máy có Python:

```bash
S=skills/cinematic-film/scripts; P=films/vietnam-war-5min
python $S/fetch_commons.py get --project $P
python $S/make_map.py --project $P && python $S/prep_assets.py --project $P
python $S/make_beats.py --project $P
pip install edge-tts
python films/vietnam-war/tts_edgetts.py --project $P --voice vi-VN-NamMinhNeural
python $S/build_narration.py --project $P
python $S/render.py --project $P --probe 3,25,70 --size 1280x720
python $S/render.py --project $P --size 1280x720 --out out/draft.mp4 --audio audio/narration.m4a
```

## Lưu ý

- Ảnh P01 (Dinh Độc Lập) là ảnh năm 2025: nhãn trên màn hình ghi "ẢNH HIỆN NAY", không được để hiểu là ảnh ngày 30/4/1975.
- Ảnh P11 (F-105) ghi năm 1966, trong khi câu 28 nói về tháng 3 năm 1965; nhãn ảnh ghi đúng năm của ảnh.
- P07 (chân dung Bác Hồ 1946) và P02, P03, P08 là ảnh ghi công cộng ở Việt Nam với tác giả không rõ; nên kiểm lại trước khi đăng chính thức.
- Số người Việt thiệt mạng dao động rất rộng giữa các nguồn nên phim chỉ nói "ước tính hàng triệu".
- `scene.py` chưa được xem bằng mắt: ảnh still sẽ cho biết cần chỉnh tọa độ chỗ nào.

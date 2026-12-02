"""CHIẾN TRANH VIỆT NAM 1945-1975, bản demo khoảng 60 giây (cinematic-film).

Một camera liên tục trên một bức tường: tờ bản đồ Việt Nam ở giữa (khoảng x -4300..3900, y -25000..-8900
với K=60000; Hà Nội ở y -22500, Sài Gòn ở y -11400), ba cột tư liệu ở phía đông (A, B, C), cụm Điện Biên
Phủ ở phía tây bắc và cụm thiệt hại ở phía tây. Mọi thời điểm đều lấy từ giọng đọc: doc.L(i) là lúc câu
i bắt đầu, W(i, "từ") là lúc một từ được đọc, nên đổi giọng thì cả phim tự căn lại. Chưa dựng thử được
trên thiết bị này: tọa độ cần xem lại bằng render.py --probe.

Đơn vị thế giới là điểm ảnh 4K ở zoom 1 (zoom 0.5 hiện 7680 x 4320).
"""
import unicodedata

from engine import (HILITE, MUSTARD, RUST, BigText, Counter, DotField, Film, GeoMap, PenMark, Print,
                    RegionFill, Route, Stamp, StringLine, XMarker)

A, B, C = 10500, 16800, 23800        # ba cột tư liệu phía đông bản đồ
LX = -11500                          # cụm thiệt hại phía tây
K = 60000                            # tỉ lệ bản đồ: đủ rộng để mỗi thành phố có chỗ cho nhãn
LBL = dict(size=2.6, label_size=140)
INK = (30, 26, 22)                   # chữ tối chỉ dùng trên khối vàng
PAPER = (244, 240, 232)


def build_film(doc):
    for s in doc.seg.values():       # so khớp từ khoá theo chuẩn NFC, bất kể cách gõ dấu
        s["vo"] = unicodedata.normalize("NFC", s["vo"])
    L, E = doc.L, doc.E

    def W(i, word, nth=0):
        return doc.W(i, unicodedata.normalize("NFC", word), nth)

    film = Film(doc.duration, fps=30, look="wall")
    cue, shot = film.cue, film.shot

    vn = film.add(GeoMap(doc.map("vietnam"), K, look="explainer"))
    sg, hn, dbp, dn, p17 = (vn.place(n) for n in ("Sài Gòn", "Hà Nội", "Điện Biên Phủ", "Đà Nẵng", "Bến Hải (vĩ tuyến 17)"))

    # ============================================================ MỞ ĐẦU (1-3)
    # 1: ngày tháng cỡ lớn, ghim Sài Gòn, ảnh Dinh Độc Lập (ảnh hiện nay, ghi rõ trên nhãn)
    film.add(BigText("30.4.1975", A, -14600, 520, L(1) - 0.1, t_out=L(3), type_on=0.6, bar=HILITE, bar_h=0.92, rgb=INK, shadow=False))
    film.add(Print("P01", A, -10200, 3200, rot=-1.2, t_in=W(1, "Dinh"), label="ẢNH HIỆN NAY", label_t=W(1, "Dinh") + 0.3))
    film.add(StringLine(sg, (A - 1000, -11450), t_in=W(1, "Dinh") + 0.2, dur=0.9, sag=0.03, width=22))
    film.add(XMarker(*sg, "SÀI GÒN", t_in=W(1, "Sài"), side="left", **LBL))
    # 2: bộ đếm 30 năm
    film.add(Counter(A, -7600, 760, 30, W(2, "ba mươi"), dur=1.0, caption="NĂM"))
    # 3: tiêu đề
    title_t = E(3) + 0.45
    film.add(BigText("CHIẾN TRANH VIỆT NAM", A, -14600, 640, title_t, rgb=PAPER, hit=None))
    film.add(BigText("1945 – 1975", A, -13850, 300, title_t + 0.3, rgb=PAPER, hit=None))
    film.add(PenMark("ellipse", A, -14350, 9000, 2000, t_in=title_t + 0.35, dur=0.8, width=26, seed=4, rot=-2, rgb=(236, 230, 220)))
    cue("boom", title_t, 0.55)

    shot(0.0, A, -14400, 0.95, -1.0)
    shot(W(1, "Dinh") + 0.3, A, -11400, 0.62, -0.5)
    shot(W(1, "Sài") + 0.3, 5400, -11200, 0.33, 0.0, radius=7000, strength=0.3)
    shot(L(2) + 0.5, A, -8800, 0.75, 0.3)
    shot(L(3) + 0.4, A, -11800, 0.62, 0.0)
    shot(title_t + 0.5, A, -13300, 0.36, -0.2, radius=4800, strength=0.5)

    # ============================================================ ĐỘC LẬP VÀ ĐIỆN BIÊN PHỦ (4-7)
    # 4: dây đỏ từ Sài Gòn lên Hà Nội, ảnh Ba Đình
    film.add(StringLine(sg, hn, t_in=L(4) + 0.3, dur=1.4, sag=0.02, width=26))
    film.add(XMarker(*hn, "HÀ NỘI", t_in=L(4) + 1.5, side="left", **LBL))
    film.add(Print("P02", A, -23500, 2400, rot=1.4, t_in=W(4, "hai tháng") - 0.1, label="BA ĐÌNH · 2.9.1945", label_t=W(4, "ông Hồ")))
    film.add(StringLine(hn, (A - 900, -24700), t_in=W(4, "hai tháng"), dur=0.9, sag=0.04, width=22))
    shot(L(4) + 0.4, 1500, -17000, 0.19, 0.0, radius=11000, strength=0.2)
    shot(W(4, "hai tháng") + 0.2, 5600, -23200, 0.3, 0.0, radius=6500, strength=0.3)
    shot(W(4, "ông Hồ") + 0.3, A, -23700, 0.72, 0.6)

    # 5: tám năm kháng chiến
    film.add(Counter(A, -20500, 700, 8, W(5, "tám") - 0.1, dur=0.8, caption="NĂM KHÁNG CHIẾN"))
    shot(L(5) + 0.5, A, -21800, 0.55, 0.3)
    shot(W(5, "tám") + 0.3, A, -20900, 0.8, 0.5)

    # 6: Điện Biên Phủ, ảnh tù binh, con dấu rơi trên "thất bại"
    film.add(XMarker(*dbp, None, t_in=W(6, "Điện") - 0.1, size=2.6))
    film.add(Print("P03", LX, -21000, 3000, rot=-1.5, t_in=W(6, "Điện"), label="ĐIỆN BIÊN PHỦ · 1954", label_t=W(6, "Điện") + 0.3))
    film.add(StringLine(dbp, (LX + 1200, -22000), t_in=W(6, "Điện") + 0.1, dur=0.9, sag=0.04, width=22))
    # "thất bại" được đọc trước tên địa danh, nên con dấu rơi ở cuối câu, sau khi ảnh đã hiện
    film.add(Stamp("7.5.1954", LX, -20600, size=300, rot=-9, t_in=E(6) - 0.3))
    shot(L(6) + 0.3, -2500, -21800, 0.3, 0.0, radius=8000, strength=0.3)
    shot(W(6, "Điện") + 0.3, -7500, -21800, 0.45, 0.0)
    shot(E(6) - 0.4, LX + 200, -21000, 0.8, -0.6)

    # 7: vĩ tuyến mười bảy cắt bản đồ
    film.add(PenMark("underline", p17[0] + 600, p17[1], 9000, 50, t_in=W(7, "vĩ tuyến") - 0.3, dur=0.7, width=40, seed=8))
    film.add(BigText("17°B", 3800, p17[1] - 700, 380, W(7, "mười") - 0.1, bar=HILITE, bar_h=0.92, rgb=INK, shadow=False))
    shot(L(7) + 0.4, -3500, -20000, 0.34, 0.0, radius=7000, strength=0.3)
    shot(W(7, "vĩ tuyến") + 0.2, 1500, -18200, 0.4, 0.4, radius=5000, strength=0.35)

    # ============================================================ LEO THANG (8-11)
    # 8: Đà Nẵng 1965
    film.add(XMarker(*dn, "ĐÀ NẴNG", t_in=W(8, "Đà Nẵng") - 0.3, side="left", **LBL))
    film.add(Print("P04", A, -17300, 2200, rot=1.2, t_in=W(8, "thủy") - 0.1, label="ĐÀ NẴNG · 1965", label_t=W(8, "đổ bộ")))
    film.add(StringLine(dn, (A - 1000, -18900), t_in=W(8, "Đà Nẵng") - 0.1, dur=0.9, sag=0.04, width=22))
    shot(W(8, "thủy") + 0.3, 5500, -17300, 0.3, 0.2, radius=7000, strength=0.3)
    shot(W(8, "Đà Nẵng") + 0.3, A - 400, -17300, 0.7, 0.4)

    # 9: hơn nửa triệu lính Mỹ (543.000, đỉnh điểm 1969)
    film.add(Counter(B, -17300, 800, 543, W(9, "nửa") - 0.1, dur=1.2, suffix=".000", caption="LÍNH MỸ, ĐỈNH ĐIỂM 1969"))
    shot(L(9) + 0.4, 13500, -17300, 0.5, 0.0)
    shot(W(9, "nửa") + 0.3, B, -17100, 0.7, 0.4)

    # 10: Tết Mậu Thân, ảnh Đại sứ quán, nhiều điểm bùng lên cùng lúc
    film.add(Print("P05", B, -12500, 3200, rot=-1.0, t_in=W(10, "Tết") - 0.1, label="ĐẠI SỨ QUÁN MỸ, SÀI GÒN", label_t=W(10, "Tết") + 0.2))
    film.add(BigText("31.1.1968", B, -15250, 420, W(10, "Tết") + 0.1, bar=HILITE, bar_h=0.92, rgb=INK, shadow=False))
    cities = [vn.place(n) for n in ("Sài Gòn", "Huế", "Đà Nẵng", "Quy Nhơn", "Nha Trang", "Buôn Ma Thuột", "Pleiku", "Cần Thơ", "Mỹ Tho")]
    film.add(DotField(cities, W(10, "hàng chục"), W(10, "hàng chục") + 1.3, r=120, seed=5))
    shot(L(10) + 0.4, B, -13400, 0.62, 0.3)
    shot(W(10, "hàng chục") - 0.3, 1800, -14500, 0.27, 0.0, radius=9000, strength=0.25)

    # 11: Hiệp định Paris, quân Mỹ rút đi
    film.add(Print("P06", C, -12500, 3600, rot=1.2, t_in=W(11, "Paris") - 0.1, label="PARIS · 27.1.1973", label_t=W(11, "Paris") + 0.2))
    film.add(Route(sg, (8000, -5600), t_in=W(11, "rút") - 0.2, dur=1.4, bend=0.2, width=55))
    shot(W(11, "Paris") - 0.3, C, -12500, 0.7, 0.4)
    shot(W(11, "rút") - 0.1, 4500, -8800, 0.3, 0.0, radius=7000, strength=0.3)

    # ============================================================ KẾT THÚC (12-14)
    # 12: trở lại Dinh Độc Lập, hoàn lại cảnh mở đầu
    film.add(StringLine(sg, (A - 1000, -11450), t_in=L(12) + 0.3, dur=0.9, sag=0.03, width=22))
    film.add(PenMark("ellipse", A, -10200, 4600, 3300, t_in=W(12, "kết thúc") - 0.2, dur=0.7, width=26, seed=21, rot=-2))
    shot(L(12) + 0.4, 6200, -10800, 0.33, 0.0, radius=6500, strength=0.3)
    shot(W(12, "kết thúc") - 0.1, A, -10400, 0.68, 0.4)

    # 13: thiệt hại, hai con số cạnh nhau
    film.add(BigText("HÀNG TRIỆU", LX, -12900, 620, W(13, "hàng triệu") - 0.1))
    film.add(BigText("NGƯỜI VIỆT · ƯỚC TÍNH", LX, -12150, 170, W(13, "hàng triệu") + 0.3, grunge=False))
    film.add(Counter(LX, -8800, 700, 58, W(13, "năm mươi") - 0.1, dur=1.0, suffix=".000+", caption="LÍNH MỸ TỬ TRẬN"))
    shot(L(13) + 0.5, LX, -11800, 0.5, -0.3)
    shot(W(13, "năm mươi") + 0.3, LX, -9800, 0.62, 0.3)

    # 14: đất nước thống nhất, kéo lùi toàn cảnh cả bức tường
    film.add(RegionFill(vn, ["Vietnam"], RUST, W(14, "thống nhất") - 0.1, to_rgb=MUSTARD, t_change=W(14, "vết thương")))
    shot(L(14) + 0.6, 0, -17000, 0.1, 0.0, radius=14000, strength=0.2)
    shot(W(14, "vết thương") + 0.4, 6300, -15500, 0.085, 0.0, radius=26000, strength=0.15)
    shot(film.duration, 6300, -15500, 0.08, 0.0, radius=40000, strength=0.08)

    film.fade_in, film.fade_out = 0.9, 2.2
    return film

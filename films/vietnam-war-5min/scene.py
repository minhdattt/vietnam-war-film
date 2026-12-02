"""CHIẾN TRANH VIỆT NAM 1945-1975, bản 5 phút, 66 câu (cinematic-film).

Một camera liên tục trên một bức tường. Tờ bản đồ Việt Nam nằm giữa (K=60000: khoảng x -4000..3700,
y -25300..-9000; Hà Nội ở y -22500, Sài Gòn ở y -11500). Ảnh tư liệu treo thành cột hai bên:
  phía đông: cột 1 x=9800, cột 2 x=14500, cột 3 x=19300, cột 4 x=24000 (từ Bác Hồ, Ba Đình đến 1975)
  phía tây:  cột x=-10000 (Điện Biên Phủ, Genève, Diệm) và cột x=-13500..-15500 (chất độc da cam, thiệt hại)
Mọi thời điểm lấy từ giọng đọc: L(i) là lúc câu i bắt đầu, W(i, "từ") là lúc từ đó được đọc, nên đổi
giọng thì cả phim tự căn lại. Chưa xem được bằng mắt trên thiết bị này: tọa độ cần xem lại bằng ảnh
still (render.py --probe).

Đơn vị thế giới là điểm ảnh 4K ở zoom 1 (zoom 0.5 hiện 7680 x 4320).
"""
import unicodedata

from engine import (HILITE, MUSTARD, RUST, BigText, Counter, DotField, Film, GeoMap, PenMark, Print,
                    RegionFill, Route, Stamp, StringLine, XMarker)

K = 60000
LBL = dict(size=2.6, label_size=140)
INK = (30, 26, 22)                   # chữ tối chỉ dùng trên khối vàng
PAPER = (244, 240, 232)
RED = (190, 30, 24)


def nfc(s):
    return unicodedata.normalize("NFC", s)


def build_film(doc):
    for s in doc.seg.values():       # so khớp từ khoá theo chuẩn NFC, bất kể cách gõ dấu
        s["vo"] = nfc(s["vo"])
    L, E = doc.L, doc.E

    def W(i, word, nth=0):           # nếu từ không có trong câu thì rơi về đầu câu, không làm hỏng cả phim
        try:
            return doc.W(i, nfc(word), nth)
        except ValueError:
            return L(i) + 0.4

    film = Film(doc.duration, fps=30, look="wall")
    last = [-1.0]

    def shot(t, x, y, zoom, rot=0.0, radius=None, strength=0.5):
        t = max(t, last[0] + 0.35)   # các khoá camera không được trùng giờ
        last[0] = t
        film.shot(t, x, y, zoom, rot, radius, strength)

    def photo(key, x, y, w, rot, t_in, label=None, label_t=None):
        if key not in doc.meta:      # ảnh không tải được (giấy phép) thì bỏ, phim vẫn chạy
            return None
        return film.add(Print(key, x, y, w, rot=rot, t_in=t_in, label=label, label_t=label_t))

    def date(text, x, y, t_in, t_out=None, size=330):
        return film.add(BigText(text, x, y, size, t_in, t_out=t_out, type_on=0.5, bar=HILITE, bar_h=0.92, rgb=INK, shadow=False))

    def count(x, y, size, value, t_in, suffix="", caption=None, dur=1.0):
        return film.add(Counter(x, y, size, value, t_in, dur=dur, suffix=suffix, caption=caption))

    def ring(x, y, w, h, t_in, t_out=None, seed=4, rot=-2):
        return film.add(PenMark("ellipse", x, y, w, h, t_in=t_in, dur=0.8, width=26, seed=seed, rot=rot, t_out=t_out, rgb=(236, 230, 220)))

    vn = film.add(GeoMap(doc.map("vietnam"), K, look="explainer"))
    pl = {n: vn.place(n) for n in ("Hà Nội", "Điện Biên Phủ", "Bến Hải (vĩ tuyến 17)", "Đà Nẵng", "Sài Gòn", "Huế", "Quy Nhơn",
                                   "Nha Trang", "Buôn Ma Thuột", "Pleiku", "Cần Thơ", "Mỹ Tho", "Hải Phòng", "Thanh Hóa", "Vinh",
                                   "Đồng Hới", "Lào", "Campuchia", "Vịnh Bắc Bộ")}
    sg, hn, dbp, dn, p17, hue = pl["Sài Gòn"], pl["Hà Nội"], pl["Điện Biên Phủ"], pl["Đà Nẵng"], pl["Bến Hải (vĩ tuyến 17)"], pl["Huế"]
    gulf, bmt, plk = pl["Vịnh Bắc Bộ"], pl["Buôn Ma Thuột"], pl["Pleiku"]

    # ============================================================ 1. MỞ ĐẦU (1-4)
    date("30.4.1975", 9800, -13300, L(1) - 0.1, t_out=L(5), size=420)
    photo("P01", 9800, -11000, 3000, -1.2, W(1, "Dinh"), "ẢNH HIỆN NAY", W(1, "Dinh") + 0.3)
    film.add(StringLine(sg, (8800, -12100), t_in=W(1, "Dinh") + 0.2, dur=0.9, sag=0.03, width=22))
    film.add(XMarker(*sg, "SÀI GÒN", t_in=W(1, "Sài"), side="left", **LBL))
    shot(0.0, 9800, -12800, 0.8, -1.0)
    shot(W(1, "Dinh") + 0.3, 9800, -11500, 0.55, -0.5)
    shot(W(1, "Sài") + 0.2, 4500, -12000, 0.3, 0.0, radius=7000, strength=0.3)

    count(9800, -7600, 600, 30, W(2, "ba mươi"), caption="NĂM")
    shot(L(2) + 0.4, 9800, -8800, 0.6)

    photo("P07", 9800, -16300, 2200, 1.4, W(3, "Bác"), "BÁC HỒ", L(3) + 0.4)
    shot(L(3) + 0.5, 9800, -14000, 0.36, 0.0)
    shot(W(3, "đi xa") + 0.2, 9800, -16300, 0.7, 0.4)

    film.add(BigText("CHIẾN TRANH VIỆT NAM", 0, -27000, 700, L(4) + 0.3, rgb=PAPER))
    film.add(BigText("1945 – 1975", 0, -26100, 300, L(4) + 0.7, rgb=PAPER, grunge=False))
    ring(0, -26700, 10400, 2300, E(4) - 0.5)
    film.cue("boom", L(4) + 0.3, 0.55)
    shot(L(4) + 0.3, 0, -24500, 0.26, 0.0, radius=9000, strength=0.4)

    # ============================================================ 2. ĐỘC LẬP (5-10)
    film.add(StringLine(sg, hn, t_in=L(5) + 0.3, dur=1.4, sag=0.02, width=26))
    film.add(XMarker(*hn, "HÀ NỘI", t_in=L(5) + 1.5, side="left", **LBL))
    shot(L(5) + 0.3, -500, -17000, 0.2, 0.0, radius=11000, strength=0.25)
    shot(E(5) - 0.2, -300, -21500, 0.45, 0.3)

    film.add(RegionFill(vn, ["Vietnam"], RUST, W(6, "Cách"), t_out=E(6) + 1.5))
    date("8.1945", 5600, -22800, W(6, "Cách"), t_out=L(7))
    shot(L(6) + 0.4, -300, -17500, 0.24, 0.0, radius=9000, strength=0.3)

    photo("P02", 14500, -23000, 2600, 1.4, W(7, "Quảng"), "BA ĐÌNH · 2.9.1945", W(7, "Ba Đình"))
    film.add(StringLine(hn, (13300, -24200), t_in=W(7, "Quảng"), dur=1.0, sag=0.03, width=22))
    shot(L(7) + 0.3, 4000, -22500, 0.28, 0.0, radius=8000, strength=0.3)
    shot(W(7, "Quảng") + 0.4, 14500, -23000, 0.7, 0.3)

    ring(14500, -23000, 3700, 4000, W(8, "Tất cả"), t_out=E(9), seed=6)
    shot(L(8) + 0.3, 14500, -23000, 0.68, 0.4)

    date("19.12.1946", 14500, -25700, W(9, "Đêm"))
    shot(W(9, "Đêm") + 0.2, 15000, -24200, 0.45, 0.6)
    film.add(PenMark("underline", 14500, -25300, 3200, 40, t_in=W(10, "thà"), dur=0.5, width=34, seed=8, rgb=RED))
    shot(L(10) + 0.5, 15500, -24000, 0.5, -0.4)

    # ============================================================ 3. ĐIỆN BIÊN PHỦ VÀ GENÈVE (11-17)
    count(19300, -26400, 600, 7, W(11, "bảy"), suffix="+", caption="NĂM KHÁNG CHIẾN")
    shot(L(11) + 0.4, 17500, -25000, 0.45, 0.0)

    film.add(XMarker(*dbp, "ĐIỆN BIÊN PHỦ", t_in=W(12, "Điện"), side="left", **LBL))
    shot(L(12) + 0.3, -2000, -22000, 0.3, 0.0, radius=8000, strength=0.3)
    shot(W(12, "Điện") + 0.4, -5500, -22900, 0.5)

    film.add(BigText("TƯỚNG VÕ NGUYÊN GIÁP", -10000, -27700, 240, W(13, "Võ"), grunge=False))
    count(-10000, -26200, 600, 56, W(13, "năm mươi"), caption="NGÀY ĐÊM")
    shot(L(13) + 0.4, -8500, -25000, 0.5)

    photo("P03", -10000, -23000, 3000, -1.5, W(14, "hơn mười"), "ĐIỆN BIÊN PHỦ · 1954", W(14, "hơn mười") + 0.3)
    film.add(StringLine(dbp, (-8500, -23800), t_in=W(14, "hơn mười") + 0.1, dur=0.9, sag=0.04, width=22))
    film.add(Stamp("7.5.1954", -10000, -22700, size=300, rot=-9, t_in=W(14, "đầu hàng") - 0.1))
    shot(W(14, "hơn mười") + 0.3, -8500, -23000, 0.7, -0.5)

    photo("P08", -10000, -18800, 2600, 1.2, W(15, "Hiệp"), "HỘI NGHỊ GENÈVE · 1954", W(15, "Hiệp") + 0.3)
    film.add(PenMark("underline", p17[0], p17[1], 9000, 50, t_in=W(15, "vĩ tuyến") - 0.2, dur=0.7, width=40, seed=8, rgb=RED))
    date("17°B", 5600, p17[1] + 380, W(15, "vĩ tuyến"), size=380)
    shot(W(15, "Hiệp") + 0.3, -8000, -19500, 0.5)
    shot(W(15, "vĩ tuyến") - 0.2, 1500, -18200, 0.33, 0.0, radius=6000, strength=0.3)

    date("7.1956", 5600, -19200, W(16, "tổng tuyển cử"), t_out=E(17) + 2.0, size=380)
    shot(L(16) + 0.4, 3500, -18500, 0.35)
    film.add(PenMark("strike", 5600, -19350, 2600, 300, t_in=W(17, "không"), dur=0.4, width=40, seed=3, rgb=RED))
    shot(L(17) + 0.5, 4200, -18800, 0.4, 0.3)

    # ============================================================ 4. HAI MIỀN (18-24)
    photo("P09", -10000, -14500, 2800, -1.0, W(18, "Ngô"), "NGÔ ĐÌNH DIỆM, 1957", W(18, "Ngô") + 0.3)
    date("1955", -14000, -14200, W(18, "năm lăm"))
    shot(L(18) + 0.4, -9500, -14800, 0.6)

    film.add(Route((p17[0] - 300, p17[1] - 1800), (p17[0] - 300, p17[1] + 1800), t_in=W(19, "di cư"), dur=1.6, bend=0.35, width=40))
    film.add(Route((p17[0] - 300, p17[1] + 1800), (p17[0] - 300, p17[1] - 1800), t_in=W(19, "chiều"), dur=1.6, bend=0.35, width=40, rgb=(240, 200, 60)))
    shot(L(19) + 0.3, 1000, -18000, 0.38)

    ring(hn[0], hn[1], 1900, 1400, W(20, "Bác Hồ"), t_out=E(21), seed=9)
    shot(L(20) + 0.4, -200, -21500, 0.5, 0.5)

    film.add(Route((hn[0] - 600, hn[1] + 700), (sg[0] - 900, sg[1] - 500), t_in=W(21, "Trường Sơn") - 0.2, dur=2.5, bend=0.1, width=45))
    date("1959", -6300, -15300, W(21, "Năm"))
    shot(L(21) + 0.4, -1500, -17000, 0.26, 0.0, radius=9000, strength=0.25)

    date("20.12.1960", -6300, -12500, W(22, "Mặt trận"))
    shot(L(22) + 0.4, -4500, -13000, 0.45)

    film.add(Stamp("1.11.1963", -10000, -14400, size=260, rot=7, t_in=W(23, "giết") - 0.1))
    shot(L(23) + 0.4, -9500, -14500, 0.65)

    count(-5800, -10500, 600, 16, W(24, "mười sáu"), suffix=".000", caption="CỐ VẤN MỸ")
    shot(L(24) + 0.5, -7500, -11500, 0.5)

    # ============================================================ 5. LEO THANG (25-31)
    film.add(XMarker(*gulf, "VỊNH BẮC BỘ", t_in=W(25, "Vịnh"), side="right", **LBL))
    date("8.1964", 10500, -20300, W(25, "Tháng Tám"))
    shot(L(25) + 0.3, 3000, -20000, 0.33)
    shot(W(25, "Vịnh") + 0.3, 4500, -20200, 0.45)

    film.add(Stamp("KHÔNG XẢY RA", 7600, -19700, size=230, rot=-6, t_in=W(26, "không") - 0.1))
    shot(L(26) + 0.5, 5500, -20000, 0.4)

    photo("P10", 19300, -23000, 2400, 1.2, W(27, "nghị quyết"), "JOHNSON KÝ NGHỊ QUYẾT", W(27, "nghị quyết") + 0.3)
    shot(W(27, "nghị quyết") + 0.2, 19300, -23000, 0.7, 0.5)

    date("2.3.1965", 24000, -25400, W(28, "Tháng Ba"))
    photo("P11", 24000, -23000, 2600, -1.3, W(28, "ném bom"), "F-105 NÉM BOM, 1966", W(28, "ném bom") + 0.3)
    shot(W(28, "ném bom") + 0.3, 24000, -23500, 0.65, -0.4)

    film.add(XMarker(*dn, "ĐÀ NẴNG", t_in=W(29, "thủy"), side="left", **LBL))
    photo("P04", 14500, -17500, 1900, 1.2, W(29, "đổ bộ"), "ĐÀ NẴNG · 1965", W(29, "đổ bộ") + 0.3)
    film.add(StringLine(dn, (13400, -18900), t_in=W(29, "đổ bộ") - 0.1, dur=0.9, sag=0.04, width=22))
    shot(L(29) + 0.3, 6000, -17000, 0.28, 0.0, radius=8000, strength=0.3)
    shot(W(29, "đổ bộ") + 0.3, 14500, -17500, 0.7, 0.4)

    ring(9800, -16300, 3200, 4200, W(30, "Không"), t_out=E(30) + 1.5, seed=11)
    shot(W(30, "Bác"), 9800, -16300, 0.7, 0.4)

    count(14500, -8200, 650, 543, W(31, "nửa triệu"), suffix=".000", caption="LÍNH MỸ · ĐỈNH ĐIỂM 1969", dur=1.2)
    shot(L(31) + 0.4, 12000, -9000, 0.45)

    # ============================================================ 6. TRÊN CHIẾN TRƯỜNG (32-35)
    north = [pl[n] for n in ("Hà Nội", "Hải Phòng", "Thanh Hóa", "Vinh", "Đồng Hới")]
    pts = [(x + dx, y + dy) for x, y in north for dx, dy in ((0, 0), (-260, 160), (300, -210), (120, 380))]
    film.add(DotField(pts, W(32, "Bom"), E(32), r=140, seed=5))
    shot(L(32) + 0.3, -300, -20500, 0.35)

    count(-6800, -8600, 600, 100, W(33, "Trường Sơn"), suffix=".000+", caption="NGƯỜI VƯỢT TRƯỜNG SƠN")
    shot(W(33, "Trường Sơn") + 0.2, -4500, -12000, 0.4)

    film.add(BigText("1961 – 1971", -15500, -16500, 420, W(34, "chất diệt cỏ"), bar=HILITE, bar_h=0.92, rgb=INK, shadow=False))
    film.add(BigText("CHẤT DIỆT CỎ · RANCH HAND", -15500, -15500, 150, W(34, "chất diệt cỏ") + 0.3, grunge=False))
    shot(L(34) + 0.4, -14000, -15500, 0.4)
    ring(-15500, -16000, 4600, 1900, W(35, "còn kéo dài"), t_out=E(35) + 1.5, seed=13)
    shot(L(35) + 0.4, -14500, -15800, 0.5, 0.4)

    # ============================================================ 7. MẬU THÂN (36-41)
    date("31.1.1968", 14500, -14100, W(36, "Đêm") - 0.1, size=380)
    shot(L(36) + 0.4, 14500, -13500, 0.5)

    cities = [pl[n] for n in ("Sài Gòn", "Huế", "Đà Nẵng", "Quy Nhơn", "Nha Trang", "Buôn Ma Thuột", "Pleiku", "Cần Thơ", "Mỹ Tho")]
    film.add(DotField(cities, W(37, "Hàng chục"), W(37, "Hàng chục") + 1.3, r=200, seed=5))
    shot(L(37) + 0.3, 2000, -15000, 0.26, 0.0, radius=9000, strength=0.25)

    photo("P05", 14500, -12000, 2800, -1.0, W(38, "Đại sứ quán"), "ĐẠI SỨ QUÁN MỸ, SÀI GÒN", W(38, "Đại sứ quán") + 0.3)
    shot(W(38, "Đại sứ quán") + 0.3, 14500, -12000, 0.7, -0.4)

    film.add(XMarker(*hue, "HUẾ", t_in=W(39, "Huế"), side="left", **LBL))
    photo("P12", 19300, -17500, 2800, 1.3, W(39, "trận chiến"), "THÀNH NỘI HUẾ · 1968", W(39, "trận chiến") + 0.3)
    shot(W(39, "trận chiến") + 0.3, 19300, -17500, 0.65, 0.4)

    shot(L(40) + 0.4, 17000, -15000, 0.22, 0.0, radius=12000, strength=0.2)

    date("31.3.1968", 19300, -19700, W(41, "Ngày"), size=360)
    shot(L(41) + 0.4, 19300, -19500, 0.5)

    # ============================================================ 8. BÁC RA ĐI (42-47)
    date("13.5.1968", 24000, -19800, W(42, "đàm phán"), size=360)
    shot(L(42) + 0.4, 22000, -19800, 0.45)

    date("2.9.1969", 9800, -19300, W(43, "Quốc khánh"), size=400)
    count(5800, -14000, 520, 79, W(43, "bảy mươi chín"), caption="TUỔI")
    shot(W(43, "Quốc khánh"), 9800, -16300, 0.55, 0.3)

    ring(9800, -16300, 3000, 4100, W(44, "Tổ quốc"), t_out=E(45) + 1.5, seed=15)
    shot(L(44) + 0.5, 9800, -16300, 0.62, -0.4)
    shot(L(45) + 0.5, 9800, -16300, 0.5, 0.3)

    film.add(XMarker(*pl["Lào"], "LÀO", t_in=W(46, "Lào"), side="left", **LBL))
    film.add(XMarker(*pl["Campuchia"], "CAMPUCHIA", t_in=W(46, "Campuchia"), side="left", **LBL))
    shot(L(46) + 0.4, -2500, -14500, 0.3, 0.0, radius=8000, strength=0.3)

    date("18 – 29.12.1972", 5800, -23800, W(47, "máy bay"), size=300)
    film.add(DotField([hn, pl["Hải Phòng"], (hn[0] + 260, hn[1] + 300), (hn[0] - 300, hn[1] + 160), (pl["Hải Phòng"][0] + 250, pl["Hải Phòng"][1] - 120)],
                      W(47, "ném bom"), E(47), r=160, seed=7))
    shot(L(47) + 0.4, 1500, -22500, 0.4)

    # ============================================================ 9. HIỆP ĐỊNH PARIS (48-51)
    photo("P06", 19300, -12500, 3200, 1.2, W(48, "Hiệp định"), "KÝ HIỆP ĐỊNH PARIS · 27.1.1973", W(48, "Hiệp định") + 0.3)
    shot(W(48, "Hiệp định") + 0.2, 19300, -12500, 0.62, 0.4)

    photo("P13", 24000, -12500, 2800, -1.2, W(49, "tù binh"), "TRAO TRẢ TÙ BINH MỸ · 1973", W(49, "tù binh") + 0.3)
    shot(W(49, "tù binh") + 0.3, 24000, -12500, 0.62, -0.4)

    shot(L(50) + 0.4, 21500, -12500, 0.3, 0.0, radius=9000, strength=0.3)

    date("1974", 19300, -9600, W(51, "Năm"), size=420)
    shot(L(51) + 0.4, 19300, -10000, 0.5)

    # ============================================================ 10. NĂM 1975 (52-59)
    pcx, pcy = (plk[0] + bmt[0]) / 2, (plk[1] + bmt[1]) / 2
    ring(pcx, pcy, 2400, 2900, W(52, "Tây Nguyên"), t_out=E(53) + 1.0, seed=17)
    shot(L(52) + 0.4, 1800, -14000, 0.5)

    film.add(XMarker(*bmt, "BUÔN MA THUỘT", t_in=W(53, "Buôn"), side="right", **LBL))
    date("10.3.1975", 6500, -13300, W(53, "Ngày"))
    shot(W(53, "Buôn") + 0.3, 2500, -13500, 0.55)

    ring(*hue, 1500, 1100, W(54, "Huế"), t_out=E(55), seed=19)
    ring(*dn, 1500, 1100, W(54, "Đà Nẵng"), t_out=E(55), seed=20)
    date("26 – 29.3.1975", 6800, -16300, W(54, "Huế"), size=300)
    shot(L(54) + 0.4, 2200, -16500, 0.5)

    film.add(Route(dn, (sg[0] + 150, sg[1] - 350), t_in=W(55, "chiến dịch"), dur=2.0, bend=-0.12, width=50))
    film.add(Route(bmt, (sg[0] - 150, sg[1] - 350), t_in=W(55, "chiến dịch") + 0.2, dur=2.0, bend=0.15, width=50))
    date("26.4.1975", 6600, -12000, W(55, "chiến dịch"))
    shot(L(55) + 0.3, 1500, -14000, 0.3, 0.0, radius=8000, strength=0.3)
    shot(W(55, "Hồ Chí Minh") - 0.5, 600, -12000, 0.4)

    photo("P14", 24000, -17500, 2200, 1.0, W(56, "trực thăng"), "DI TẢN BẰNG TRỰC THĂNG · 4.1975", W(56, "trực thăng") + 0.3)
    shot(W(56, "trực thăng") + 0.3, 24000, -17500, 0.62, 0.5)

    shot(L(57) + 0.2, 4500, -12000, 0.3, 0.0, radius=7000, strength=0.3)
    shot(W(57, "xe tăng") + 0.5, 9800, -11000, 0.6, 0.4)

    film.add(Stamp("30.4.1975", 9800, -10800, size=380, rot=-8, t_in=W(58, "đầu hàng")))
    shot(L(58) + 0.5, 9800, -11000, 0.65, 0.5)

    ring(9800, -11000, 3900, 3000, W(59, "nỗi đau"), seed=21)
    shot(L(59) + 0.5, 9800, -11000, 0.4, -0.3)

    # ============================================================ 11. SAU CHIẾN TRANH (60-66)
    film.add(RegionFill(vn, ["Vietnam"], RUST, W(60, "thống nhất"), to_rgb=MUSTARD, t_change=W(60, "thống nhất") + 1.5))
    date("2.7.1976", 6500, -10200, W(60, "Năm"), size=360)
    shot(L(60) + 0.4, 500, -17000, 0.2, 0.0, radius=14000, strength=0.15)

    count(-13500, -10800, 650, 58, W(61, "năm mươi tám"), suffix=".000+", caption="LÍNH MỸ")
    shot(L(61) + 0.4, -13500, -10800, 0.5)

    film.add(BigText("HÀNG TRIỆU", -13500, -7800, 600, W(62, "hàng triệu")))
    film.add(BigText("NGƯỜI VIỆT · ƯỚC TÍNH", -13500, -7000, 170, W(62, "hàng triệu") + 0.4, grunge=False))
    shot(L(62) + 0.4, -13500, -9300, 0.45)

    shot(L(63) + 0.4, -13500, -12500, 0.22, 0.0, radius=12000, strength=0.2)

    date("1995", 0, -6600, W(64, "Năm"), size=700)
    shot(L(64) + 0.4, 0, -7500, 0.4)

    ring(9800, -16300, 3000, 4100, W(65, "Nam Bắc"), seed=23)
    shot(L(65) + 0.4, 9800, -14000, 0.34, 0.0)

    shot(L(66) + 0.5, 4250, -17000, 0.1, 0.0, radius=40000, strength=0.1)
    shot(film.duration, 4250, -17000, 0.082, 0.0, radius=60000, strength=0.05)

    film.fade_in, film.fade_out = 0.9, 2.2
    return film

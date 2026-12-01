from models import SanBay, TaiKhoan, ChuyenBay, HangVe, QuyDinh


def load_san_bay():
    return SanBay.query.all()


def load_hang_ve():
    return HangVe.query.all()


def get_taikhoan_by_id(user_id):
    return TaiKhoan.query.get(int(user_id))


def check_login(so_dt):
    if not so_dt:
        return None
    return TaiKhoan.query.filter(TaiKhoan.soDT == so_dt.strip()).first()


def tim_chuyen_bay(diem_di=None, diem_den=None, hang_ve_id=None, khung_gio=None):
    ds_cb = ChuyenBay.query.all()
    quy_dinh = QuyDinh.query.first()
    don_gia_goc = quy_dinh.bangDonGiaVe if quy_dinh else 1000000

    hang_ve = HangVe.query.get(int(hang_ve_id)) if hang_ve_id else None
    ket_qua = []

    for cb in ds_cb:
        # 1. Lấy thông tin điểm đi và điểm đến của chuyến bay
        id_di, id_den = None, None
        ten_di, ten_den = '', ''
        for dmt in cb.tuyenBay.dsDauMucTuyen:
            if not dmt.diemDen:
                id_di = str(dmt.sanBay_id)
                ten_di = f"{dmt.sanBay.thanhPho} ({dmt.sanBay.tenSanBay})"
            else:
                id_den = str(dmt.sanBay_id)
                ten_den = f"{dmt.sanBay.thanhPho} ({dmt.sanBay.tenSanBay})"

        # 2. Lọc theo điểm đi & điểm đến
        if diem_di and id_di != diem_di:
            continue
        if diem_den and id_den != diem_den:
            continue

        # 3. Lọc theo khung giờ khởi hành
        gio = cb.khoiHanh.hour
        if khung_gio == 'sang' and gio >= 12:
            continue
        if khung_gio == 'chieu' and (gio < 12 or gio >= 18):
            continue
        if khung_gio == 'toi' and gio < 18:
            continue

        # 4. Lọc theo hạng ghế và tính giá vé
        if hang_ve:
            ghe_trong = 0
            for ct in cb.dsChiTietHangVe:
                if ct.hangVe_id == hang_ve.id:
                    ghe_trong = ct.gheTrong
                    break
            if ghe_trong <= 0:
                continue
            gia_ve = don_gia_goc * hang_ve.heSo
        else:
            ghe_trong = sum(ct.gheTrong for ct in cb.dsChiTietHangVe)
            gia_ve = don_gia_goc

        ket_qua.append({
            'id': cb.id,
            'ma_cb': f"VNJET0{cb.id}",
            'diem_di': ten_di,
            'diem_den': ten_den,
            'ngay_bay': cb.khoiHanh.strftime('%d/%m/%Y'),
            'gio_bay': cb.khoiHanh.strftime('%H:%M'),
            'thoi_gian_bay': cb.thoiGianBay,
            'ghe_trong': ghe_trong,
            'gia_ve': int(gia_ve)
        })

    return ket_qua
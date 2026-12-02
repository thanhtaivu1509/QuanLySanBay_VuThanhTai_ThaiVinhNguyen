from datetime import datetime
from eapp import db
from models import SanBay, TaiKhoan, ChuyenBay, HangVe, KhachHang, Ve, ChiTietHangVe, TuyenBay, SanBayTrungGian, \
    DauMucTuyen, NhanVien


def load_san_bay():
    return SanBay.query.all()

def load_nhan_vien():
    return NhanVien.query.all()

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

        # 4. Lọc theo hạng ghế và tính giá vé theo đơn giá tuyến bay
        don_gia_tuyen = float(cb.tuyenBay.donGia)

        if hang_ve:
            ghe_trong = 0
            for ct in cb.dsChiTietHangVe:
                if ct.hangVe_id == hang_ve.id:
                    ghe_trong = ct.gheTrong
                    break
            if ghe_trong <= 0:
                continue
            gia_ve = don_gia_tuyen * float(hang_ve.heSo)
        else:
            ghe_trong = sum(ct.gheTrong for ct in cb.dsChiTietHangVe)
            gia_ve = don_gia_tuyen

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


def xuat_ve(ho_ten, ngay_sinh, cccd, sdt, chuyen_bay_id, hang_ve_id, nhan_vien_id=None):
    # 1. Kiểm tra khách hàng đã tồn tại theo CCCD chưa, nếu chưa thì thêm mới
    kh = KhachHang.query.filter(KhachHang.cccd == cccd.strip()).first()
    if not kh:
        kh = KhachHang(
            hoTen=ho_ten.strip(),
            soDienThoai=sdt.strip(),
            cccd=cccd.strip(),
            ngaySinh=ngay_sinh
        )
        db.session.add(kh)
        db.session.flush()

    # 2. Kiểm tra ghế trống và tính giá vé theo đơn giá tuyến bay
    cb = ChuyenBay.query.get(int(chuyen_bay_id))
    hv = HangVe.query.get(int(hang_ve_id))
    ct_hang_ve = ChiTietHangVe.query.filter_by(
        chuyenBay_id=cb.id,
        hangVe_id=hv.id
    ).first()

    if not ct_hang_ve or ct_hang_ve.gheTrong <= 0:
        raise Exception("Hạng ghế này đã hết chỗ trống!")

    gia_ve = float(cb.tuyenBay.donGia) * float(hv.heSo)

    # 3. Lưu vé mới vào bảng ve và trừ 1 ghế trống
    ve_moi = Ve(
        giaVe=gia_ve,
        ngayMua=datetime.now(),
        trangThaiVe='Đã thanh toán',
        khachHang_id=kh.id,
        hangVe_id=hv.id,
        chuyenBay_id=cb.id,
        nhanVien_id=nhan_vien_id
    )
    ct_hang_ve.gheTrong -= 1

    db.session.add(ve_moi)
    db.session.commit()
    return ve_moi

def tim_ve(diem_di=None, diem_den=None, ngay_di=None):
    ds_cb = ChuyenBay.query.all()
    ket_qua = []

    for cb in ds_cb:
        # 1. Lấy điểm đi và điểm đến của chuyến bay
        id_di, id_den = None, None
        ten_di, ten_den = '', ''
        for dmt in cb.tuyenBay.dsDauMucTuyen:
            if not dmt.diemDen:
                id_di = str(dmt.sanBay_id)
                ten_di = f"{dmt.sanBay.thanhPho} ({dmt.sanBay.tenSanBay})"
            else:
                id_den = str(dmt.sanBay_id)
                ten_den = f"{dmt.sanBay.thanhPho} ({dmt.sanBay.tenSanBay})"

        # 2. Lọc theo điểm đi, điểm đến và ngày khởi hành (YYYY-MM-DD)
        if diem_di and id_di != str(diem_di):
            continue
        if diem_den and id_den != str(diem_den):
            continue
        if ngay_di and cb.khoiHanh.strftime('%Y-%m-%d') != ngay_di:
            continue

        # 3. Lấy từng hạng vé còn đủ ghế trống trên chuyến bay này
        don_gia_tuyen = float(cb.tuyenBay.donGia)
        for ct in cb.dsChiTietHangVe:
            if ct.gheTrong > 0:
                gia_ve = int(don_gia_tuyen * float(ct.hangVe.heSo))
                ket_qua.append({
                    'chuyen_bay_id': cb.id,
                    'ma_cb': f"VNJET0{cb.id}",
                    'diem_di': ten_di,
                    'diem_den': ten_den,
                    'ngay_gio_khoi_hanh': cb.khoiHanh.strftime('%d/%m/%Y %H:%M'),
                    'hang_ve_id': ct.hangVe_id,
                    'ten_hang_ve': ct.hangVe.tenHangVe,
                    'ghe_trong': ct.gheTrong,
                    'gia_ve': gia_ve
                })

    return ket_qua


def get_thong_tin_ve(chuyen_bay_id, hang_ve_id):
    cb = ChuyenBay.query.get(int(chuyen_bay_id))
    hv = HangVe.query.get(int(hang_ve_id))
    if not cb or not hv:
        return None

    ten_di, ten_den = '', ''
    for dmt in cb.tuyenBay.dsDauMucTuyen:
        if not dmt.diemDen:
            ten_di = f"{dmt.sanBay.thanhPho} ({dmt.sanBay.tenSanBay})"
        else:
            ten_den = f"{dmt.sanBay.thanhPho} ({dmt.sanBay.tenSanBay})"

    gia_ve = int(float(cb.tuyenBay.donGia) * float(hv.heSo))

    return {
        'chuyen_bay_id': cb.id,
        'hang_ve_id': hv.id,
        'ma_cb': f"VNJET0{cb.id}",
        'tuyen_bay': f"{ten_di} → {ten_den}",
        'ngay_gio_khoi_hanh': cb.khoiHanh.strftime('%d/%m/%Y %H:%M'),
        'ten_hang_ve': hv.tenHangVe,
        'gia_ve': gia_ve
    }

def nap_ds_chuyen_bay():
    ds_cb = ChuyenBay.query.all()
    ket_qua = []

    for cb in ds_cb:
        # Lấy điểm đi & điểm đến
        ten_di, ten_den = '', ''
        for dmt in cb.tuyenBay.dsDauMucTuyen:
            if not dmt.diemDen:
                ten_di = f"{dmt.sanBay.thanhPho} ({dmt.sanBay.tenSanBay})"
            else:
                ten_den = f"{dmt.sanBay.thanhPho} ({dmt.sanBay.tenSanBay})"

        # Lấy danh sách sân bay trung gian
        ds_sbtg = [
            f"{sbtg.sanBay.thanhPho} ({sbtg.thoiGianDung}p)"
            for sbtg in cb.dsSanBayTrungGian
        ]

        # Lấy tình trạng ghế từng hạng vé
        ds_ghe = [
            f"{ct.hangVe.tenHangVe}: {ct.gheTrong}/{ct.tongGhe}"
            for ct in cb.dsChiTietHangVe
        ]

        ket_qua.append({
            'id': cb.id,
            'ma_cb': f"VNJET0{cb.id}",
            'diem_di': ten_di,
            'diem_den': ten_den,
            'ngay_gio': cb.khoiHanh.strftime('%d/%m/%Y %H:%M'),
            'thoi_gian_bay': cb.thoiGianBay,
            'trung_gian': ', '.join(ds_sbtg) if ds_sbtg else 'Bay thẳng',
            'chi_tiet_ghe': ' | '.join(ds_ghe) if ds_ghe else 'Chưa chia ghế'
        })

    return ket_qua
def tim_kiem_chuyen_bay(kw):
    tat_ca_cb = nap_ds_chuyen_bay()
    if not kw or not kw.strip():
        return tat_ca_cb

    tu_khoa = kw.strip().lower()
    ket_qua = []

    for cb in tat_ca_cb:
        chuoi_tim = f"{cb['ma_cb']} {cb['diem_di']} {cb['diem_den']} {cb['ngay_gio']}".lower()
        if tu_khoa in chuoi_tim:
            ket_qua.append(cb)

    return ket_qua
def xoa_chuyen_bay(cb_id):
    cb = ChuyenBay.query.get(int(cb_id))
    if not cb:
        raise Exception("Chuyến bay không tồn tại!")
    if cb.dsVe:
        raise Exception("Không thể xóa chuyến bay đã có khách đặt vé!")

    ChiTietHangVe.query.filter_by(chuyenBay_id=cb.id).delete()
    SanBayTrungGian.query.filter_by(chuyenBay_id=cb.id).delete()

    db.session.delete(cb)
    db.session.commit()
def get_chuyen_bay_by_id(cb_id):
    cb = ChuyenBay.query.get(int(cb_id))
    if not cb:
        return None

    ghe_hang_ve = {ct.hangVe_id: ct.tongGhe for ct in cb.dsChiTietHangVe}
    ds_sbtg = [
        {
            'san_bay_id': sbtg.sanBay_id,
            'thoi_gian_dung': sbtg.thoiGianDung
        }
        for sbtg in cb.dsSanBayTrungGian
    ]

    return {
        'id': cb.id,
        'ma_cb': f"VNJET0{cb.id}",
        'tuyen_bay_id': cb.tuyenBay_id,
        'khoi_hanh': cb.khoiHanh.strftime('%Y-%m-%dT%H:%M'),
        'thoi_gian_bay': cb.thoiGianBay,
        'ghe_hang_ve': ghe_hang_ve,
        'ds_sbtg': ds_sbtg
    }
def them_chuyen_bay(tuyen_bay_id, khoi_hanh_str, thoi_gian_bay, ds_ghe, ds_sbtg=None):
    cb_moi = ChuyenBay(
        tuyenBay_id=int(tuyen_bay_id),
        khoiHanh=datetime.strptime(khoi_hanh_str, '%Y-%m-%dT%H:%M'),
        thoiGianBay=int(thoi_gian_bay)
    )
    db.session.add(cb_moi)
    db.session.flush()

    for hang_ve_id, tong_ghe in ds_ghe.items():
        db.session.add(ChiTietHangVe(
            chuyenBay_id=cb_moi.id,
            hangVe_id=int(hang_ve_id),
            tongGhe=int(tong_ghe),
            gheTrong=int(tong_ghe)
        ))

    # Lưu danh sách sân bay trung gian
    if ds_sbtg:
        da_them = set()
        for sb_id, tg_dung in ds_sbtg:
            if sb_id and tg_dung:
                if int(sb_id) in da_them:
                    raise Exception("Không được chọn trùng sân bay trung gian!")
                da_them.add(int(sb_id))
                db.session.add(SanBayTrungGian(
                    chuyenBay_id=cb_moi.id,
                    sanBay_id=int(sb_id),
                    thoiGianDung=int(tg_dung)
                ))

    db.session.commit()
def cap_nhat_chuyen_bay(cb_id, tuyen_bay_id, khoi_hanh_str, thoi_gian_bay, ds_ghe_moi, ds_sbtg=None):
    cb = ChuyenBay.query.get(int(cb_id))
    cb.tuyenBay_id = int(tuyen_bay_id)
    cb.khoiHanh = datetime.strptime(khoi_hanh_str, '%Y-%m-%dT%H:%M')
    cb.thoiGianBay = int(thoi_gian_bay)

    for ct in cb.dsChiTietHangVe:
        if ct.hangVe_id in ds_ghe_moi:
            so_ghe_da_ban = ct.tongGhe - ct.gheTrong
            tong_moi = int(ds_ghe_moi[ct.hangVe_id])
            if tong_moi < so_ghe_da_ban:
                raise Exception(f"Hạng {ct.hangVe.tenHangVe} đã bán {so_ghe_da_ban} vé, không thể giảm nhỏ hơn!")
            ct.tongGhe = tong_moi
            ct.gheTrong = tong_moi - so_ghe_da_ban

    # Xóa danh sách sân bay trung gian cũ và lưu lại danh sách mới
    SanBayTrungGian.query.filter_by(chuyenBay_id=cb.id).delete()
    if ds_sbtg:
        da_them = set()
        for sb_id, tg_dung in ds_sbtg:
            if sb_id and tg_dung:
                if int(sb_id) in da_them:
                    raise Exception("Không được chọn trùng sân bay trung gian!")
                da_them.add(int(sb_id))
                db.session.add(SanBayTrungGian(
                    chuyenBay_id=cb.id,
                    sanBay_id=int(sb_id),
                    thoiGianDung=int(tg_dung)
                ))

    db.session.commit()


def nap_ds_tuyen_bay():
    ds_tb = TuyenBay.query.all()
    ket_qua = []

    for tb in ds_tb:
        ten_di, ten_den = 'Chưa xác định', 'Chưa xác định'
        for dmt in tb.dsDauMucTuyen:
            if not dmt.diemDen:
                ten_di = f"{dmt.sanBay.thanhPho} ({dmt.sanBay.tenSanBay})"
            else:
                ten_den = f"{dmt.sanBay.thanhPho} ({dmt.sanBay.tenSanBay})"

        ket_qua.append({
            'id': tb.id,
            'ma_tb': f"TB0{tb.id}",
            'diem_di': ten_di,
            'diem_den': ten_den,
            'don_gia': int(tb.donGia),
            'so_chuyen_bay': len(tb.dsChuyenBay)
        })

    return ket_qua
def tim_kiem_tuyen_bay(kw):
    tat_ca_tb = nap_ds_tuyen_bay()
    if not kw or not kw.strip():
        return tat_ca_tb

    tu_khoa = kw.strip().lower()
    ket_qua = []

    for tb in tat_ca_tb:
        chuoi_tim = f"{tb['ma_tb']} {tb['diem_di']} {tb['diem_den']}".lower()
        if tu_khoa in chuoi_tim:
            ket_qua.append(tb)

    return ket_qua
def xoa_tuyen_bay(tb_id):
    tb = TuyenBay.query.get(int(tb_id))
    if not tb:
        raise Exception("Tuyến bay không tồn tại!")
    if tb.dsChuyenBay:
        raise Exception("Không thể xóa tuyến bay đang có chuyến bay hoạt động!")

    DauMucTuyen.query.filter_by(tuyenBay_id=tb.id).delete()

    db.session.delete(tb)
    db.session.commit()
def get_tuyen_bay_by_id(tb_id):
    tb = TuyenBay.query.get(int(tb_id))
    if not tb:
        return None
    diem_di_id, diem_den_id = None, None
    for dmt in tb.dsDauMucTuyen:
        if not dmt.diemDen:
            diem_di_id = dmt.sanBay_id
        else:
            diem_den_id = dmt.sanBay_id
    return {
        'id': tb.id,
        'ma_tb': f"TB0{tb.id}",
        'diem_di_id': diem_di_id,
        'diem_den_id': diem_den_id,
        'don_gia': int(tb.donGia)
    }
def them_tuyen_bay(diem_di_id, diem_den_id, don_gia):
    if str(diem_di_id) == str(diem_den_id):
        raise Exception("Điểm đi và điểm đến không được trùng nhau!")

    # 1. Tạo tuyến bay mới và flush để lấy id
    tb_moi = TuyenBay(donGia=float(don_gia))
    db.session.add(tb_moi)
    db.session.flush()

    # 2. Thêm 2 đầu mục sân bay đi (diemDen=False) và sân bay đến (diemDen=True)
    dau_muc_di = DauMucTuyen(tuyenBay_id=tb_moi.id, sanBay_id=int(diem_di_id), diemDen=False)
    dau_muc_den = DauMucTuyen(tuyenBay_id=tb_moi.id, sanBay_id=int(diem_den_id), diemDen=True)

    db.session.add_all([dau_muc_di, dau_muc_den])
    db.session.commit()
def cap_nhat_tuyen_bay(tb_id, diem_di_id, diem_den_id, don_gia):
    if str(diem_di_id) == str(diem_den_id):
        raise Exception("Điểm đi và điểm đến không được trùng nhau!")

    tb = TuyenBay.query.get(int(tb_id))
    tb.donGia = float(don_gia)
    for dmt in tb.dsDauMucTuyen:
        if not dmt.diemDen:
            dmt.sanBay_id = int(diem_di_id)
        else:
            dmt.sanBay_id = int(diem_den_id)
    db.session.commit()

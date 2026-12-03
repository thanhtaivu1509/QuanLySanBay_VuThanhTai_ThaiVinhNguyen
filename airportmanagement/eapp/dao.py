from datetime import datetime, timedelta

from eapp import db
from models import (SanBay, TaiKhoan, ChuyenBay, HangVe, KhachHang, QuyDinh,
                    Ve, ChiTietHangVe, TuyenBay, DauMucTuyen, SanBayTrungGian)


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
    hang_ve = HangVe.query.get(int(hang_ve_id)) if hang_ve_id else None
    qd = load_quy_dinh()
    gio_ban_truoc = qd.soGioBanTruoc if (qd and qd.soGioBanTruoc is not None) else 0
    ket_qua = []

    for cb in ds_cb:
        if cb.khoiHanh - datetime.now() < timedelta(hours=gio_ban_truoc):
            continue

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

        if not id_di or not id_den:
            continue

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
    qd = load_quy_dinh()
    gio_ban_truoc = qd.soGioBanTruoc if (qd and qd.soGioBanTruoc is not None) else 0
    if cb.khoiHanh - datetime.now() < timedelta(hours=gio_ban_truoc):
        raise Exception(f"Phải bán vé trước giờ khởi hành ít nhất {gio_ban_truoc} giờ!")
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

def dat_ve_online(ho_ten, ngay_sinh, cccd, sdt, email, chuyen_bay_id, hang_ve_id):
    if not chuyen_bay_id or not hang_ve_id:
        raise Exception("Thiếu thông tin chuyến bay hoặc hạng vé!")

    cccd_clean = cccd.strip()
    sdt_clean = sdt.strip() if sdt else None
    email_clean = email.strip() if email else None

    # 1. Tìm khách hàng theo CCCD (hoặc SĐT), chưa có thì thêm mới, có rồi thì cập nhật
    kh = KhachHang.query.filter(KhachHang.cccd == cccd_clean).first()
    if not kh and sdt_clean:
        kh = KhachHang.query.filter(KhachHang.soDienThoai == sdt_clean).first()

    if not kh:
        kh = KhachHang(
            hoTen=ho_ten.strip(),
            soDienThoai=sdt_clean,
            email=email_clean,
            cccd=cccd_clean,
            ngaySinh=ngay_sinh
        )
        db.session.add(kh)
        db.session.flush()
    else:
        kh.hoTen = ho_ten.strip()
        kh.cccd = cccd_clean
        kh.ngaySinh = ngay_sinh
        if sdt_clean:
            kh.soDienThoai = sdt_clean
        if email_clean:
            kh.email = email_clean

    # 2. Kiểm tra ghế trống trong bảng chitiethangve
    cb = ChuyenBay.query.get(int(chuyen_bay_id))
    hv = HangVe.query.get(int(hang_ve_id))
    if not cb or not hv:
        raise Exception("Chuyến bay hoặc hạng vé không tồn tại!")

    ct_hang_ve = ChiTietHangVe.query.filter_by(
        chuyenBay_id=cb.id,
        hangVe_id=hv.id
    ).first()

    if not ct_hang_ve or ct_hang_ve.gheTrong <= 0:
        raise Exception("Hạng ghế này đã hết chỗ trống!")

    # 3. Tính giá vé theo đơn giá tuyến bay * hệ số hạng vé
    gia_ve = float(cb.tuyenBay.donGia) * float(hv.heSo)

    # 4. Lưu vào bảng ve và trừ 1 ghế trống
    ve_moi = Ve(
        giaVe=gia_ve,
        ngayMua=datetime.now(),
        trangThaiVe='Đã thanh toán',
        khachHang_id=kh.id,
        hangVe_id=hv.id,
        chuyenBay_id=cb.id,
        nhanVien_id=None
    )
    ct_hang_ve.gheTrong -= 1

    db.session.add(ve_moi)
    db.session.commit()
    return ve_moi

def load_ve_khach_hang(user):
    if not user or not user.is_authenticated:
        return []

    # Tìm tất cả hồ sơ khách hàng gắn với tài khoản hoặc số điện thoại đang đăng nhập
    ds_kh_id = set()
    if user.khachHang_id:
        ds_kh_id.add(user.khachHang_id)
    if user.soDT:
        for kh in KhachHang.query.filter(KhachHang.soDienThoai == user.soDT).all():
            ds_kh_id.add(kh.id)

    if not ds_kh_id:
        return []

    ds_ve = Ve.query.filter(Ve.khachHang_id.in_(ds_kh_id)).order_by(Ve.ngayMua.desc()).all()
    ket_qua = []

    for v in ds_ve:
        cb = v.chuyenBay
        ten_di, ten_den = '', ''
        for dmt in cb.tuyenBay.dsDauMucTuyen:
            if not dmt.diemDen:
                ten_di = f"{dmt.sanBay.thanhPho} ({dmt.sanBay.tenSanBay})"
            else:
                ten_den = f"{dmt.sanBay.thanhPho} ({dmt.sanBay.tenSanBay})"

        ket_qua.append({
            'ma_ve': f"VE0{v.id}",
            'ma_cb': f"VNJET0{cb.id}",
            'diem_di': ten_di,
            'diem_den': ten_den,
            'ngay_gio_khoi_hanh': cb.khoiHanh.strftime('%d/%m/%Y %H:%M'),
            'ten_hang_ve': v.hangVe.tenHangVe,
            'hanh_khach': v.khachHang.hoTen,
            'cccd': v.khachHang.cccd,
            'gia_ve': int(v.giaVe),
            'ngay_mua': v.ngayMua.strftime('%d/%m/%Y %H:%M'),
            'trang_thai': v.trangThaiVe
        })

    return ket_qua

def tim_ve(diem_di=None, diem_den=None, ngay_di=None):
    ds_cb = ChuyenBay.query.all()
    qd = load_quy_dinh()
    gio_dat_truoc = qd.soGioDatTruoc if (qd and qd.soGioDatTruoc is not None) else 0
    ket_qua = []

    for cb in ds_cb:
        if cb.khoiHanh - datetime.now() < timedelta(hours=gio_dat_truoc):
            continue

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

def kiem_tra_quy_dinh(tuyen_bay_id, khoi_hanh_str, thoi_gian_bay, ds_ghe, ds_sbtg=None):
    tb = TuyenBay.query.get(int(tuyen_bay_id))
    if not tb:
        raise Exception("Tuyến bay không tồn tại!")

    if datetime.strptime(khoi_hanh_str, '%Y-%m-%dT%H:%M') <= datetime.now():
        raise Exception("Ngày giờ khởi hành phải lớn hơn hiện tại!")

    qd = load_quy_dinh()
    tg_bay = int(thoi_gian_bay)

    # 1. Thời gian bay tối thiểu
    if qd and qd.thoiGianBayToiThieu is not None and tg_bay < qd.thoiGianBayToiThieu:
        raise Exception(f"Thời gian bay tối thiểu phải từ {qd.thoiGianBayToiThieu} phút trở lên!")

    # 2. Tổng số ghế các hạng vé không vượt quá quy định
    tong_ghe = 0
    for so_ghe in ds_ghe.values():
        g = int(so_ghe)
        if g < 0:
            raise Exception("Số lượng ghế từng hạng không được nhỏ hơn 0!")
        tong_ghe += g

    if tong_ghe <= 0:
        raise Exception("Tổng số ghế của chuyến bay phải lớn hơn 0!")

    if qd and qd.soLuongHangVe is not None and tong_ghe > int(qd.soLuongHangVe):
        raise Exception(f"Chuyến bay chỉ chứa tổng tối đa {int(qd.soLuongHangVe)} ghế theo quy định!")

    # 3. Lọc và kiểm tra sân bay trung gian + thời gian dừng
    ds_trung_gian_hop_le = []
    if ds_sbtg:
        for sb_id, tg_dung in ds_sbtg:
            if sb_id and tg_dung:
                ds_trung_gian_hop_le.append((int(sb_id), int(tg_dung)))

    if qd:
        if qd.sanBayTrungGianToiDa is not None and len(ds_trung_gian_hop_le) > qd.sanBayTrungGianToiDa:
            raise Exception(f"Số sân bay trung gian tối đa chỉ được phép là {qd.sanBayTrungGianToiDa}!")

        for _, tgd in ds_trung_gian_hop_le:
            if qd.thoiGianDungToiThieu is not None and tgd < qd.thoiGianDungToiThieu:
                raise Exception(f"Thời gian dừng tối thiểu tại sân bay trung gian là {qd.thoiGianDungToiThieu} phút!")
            if qd.thoiGianDungToiDa is not None and tgd > qd.thoiGianDungToiDa:
                raise Exception(f"Thời gian dừng tối đa tại sân bay trung gian là {qd.thoiGianDungToiDa} phút!")

    # 4. Sân bay trung gian không trùng điểm đi, điểm đến và không lặp lại
    da_chon = {dmt.sanBay_id for dmt in tb.dsDauMucTuyen}
    for sb_id, _ in ds_trung_gian_hop_le:
        if sb_id in da_chon:
            raise Exception("Sân bay trung gian không được trùng điểm đi, điểm đến hoặc lặp lại!")
        da_chon.add(sb_id)

    return ds_trung_gian_hop_le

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
    ds_trung_gian_hop_le = kiem_tra_quy_dinh(
        tuyen_bay_id, khoi_hanh_str, thoi_gian_bay, ds_ghe, ds_sbtg
    )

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

    for sb_id, tg_dung in ds_trung_gian_hop_le:
        db.session.add(SanBayTrungGian(
            chuyenBay_id=cb_moi.id,
            sanBay_id=sb_id,
            thoiGianDung=tg_dung
        ))

    db.session.commit()

def cap_nhat_chuyen_bay(cb_id, tuyen_bay_id, khoi_hanh_str, thoi_gian_bay, ds_ghe_moi, ds_sbtg=None):
    cb = ChuyenBay.query.get(int(cb_id))
    if not cb:
        raise Exception("Chuyến bay không tồn tại!")
    if cb.khoiHanh <= datetime.now():
        raise Exception("Không thể sửa chuyến bay đã khởi hành!")
    if cb.dsVe and int(tuyen_bay_id) != cb.tuyenBay_id:
        raise Exception("Chuyến bay đã có khách đặt vé, không được đổi tuyến bay!")

    ds_trung_gian_hop_le = kiem_tra_quy_dinh(
        tuyen_bay_id, khoi_hanh_str, thoi_gian_bay, ds_ghe_moi, ds_sbtg
    )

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

    SanBayTrungGian.query.filter_by(chuyenBay_id=cb.id).delete()
    for sb_id, tg_dung in ds_trung_gian_hop_le:
        db.session.add(SanBayTrungGian(
            chuyenBay_id=cb.id,
            sanBay_id=sb_id,
            thoiGianDung=tg_dung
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

    for tb_cu in TuyenBay.query.all():
        ds_id = {d.diemDen: str(d.sanBay_id) for d in tb_cu.dsDauMucTuyen}
        if ds_id.get(False) == str(diem_di_id) and ds_id.get(True) == str(diem_den_id):
            raise Exception("Tuyến bay này đã tồn tại!")

    gia = float(don_gia)
    quy_dinh = QuyDinh.query.first()
    if quy_dinh and quy_dinh.bangDonGiaVe is not None and gia < float(quy_dinh.bangDonGiaVe):
        raise Exception(f"Đơn giá tuyến bay không được thấp hơn đơn giá tối thiểu ({int(quy_dinh.bangDonGiaVe):,} VNĐ)!")

    tb_moi = TuyenBay(donGia=gia)
    db.session.add(tb_moi)
    db.session.flush()

    dau_muc_di = DauMucTuyen(tuyenBay_id=tb_moi.id, sanBay_id=int(diem_di_id), diemDen=False)
    dau_muc_den = DauMucTuyen(tuyenBay_id=tb_moi.id, sanBay_id=int(diem_den_id), diemDen=True)

    db.session.add_all([dau_muc_di, dau_muc_den])
    db.session.commit()

def cap_nhat_tuyen_bay(tb_id, diem_di_id, diem_den_id, don_gia):
    if str(diem_di_id) == str(diem_den_id):
        raise Exception("Điểm đi và điểm đến không được trùng nhau!")

    tb = TuyenBay.query.get(int(tb_id))
    if not tb:
        raise Exception("Tuyến bay không tồn tại!")

    for tb_cu in TuyenBay.query.all():
        if tb_cu.id != int(tb_id):
            ds_id = {d.diemDen: str(d.sanBay_id) for d in tb_cu.dsDauMucTuyen}
            if ds_id.get(False) == str(diem_di_id) and ds_id.get(True) == str(diem_den_id):
                raise Exception("Tuyến bay này đã tồn tại!")

    if tb.dsChuyenBay and any(
        (not d.diemDen and d.sanBay_id != int(diem_di_id)) or (d.diemDen and d.sanBay_id != int(diem_den_id))
        for d in tb.dsDauMucTuyen
    ):
        raise Exception("Tuyến bay đã có chuyến bay hoạt động, chỉ được sửa đơn giá!")

    gia = float(don_gia)
    quy_dinh = QuyDinh.query.first()
    if quy_dinh and quy_dinh.bangDonGiaVe is not None and gia < float(quy_dinh.bangDonGiaVe):
        raise Exception(f"Đơn giá tuyến bay không được thấp hơn đơn giá tối thiểu ({int(quy_dinh.bangDonGiaVe):,} VNĐ)!")

    tb.donGia = gia
    for dmt in tb.dsDauMucTuyen:
        if not dmt.diemDen:
            dmt.sanBay_id = int(diem_di_id)
        else:
            dmt.sanBay_id = int(diem_den_id)
    db.session.commit()

def load_lich_bay():
    ds_cb = ChuyenBay.query.order_by(ChuyenBay.id.desc()).all()
    ket_qua = []

    for cb in ds_cb:
        ten_di, ten_den = '', ''
        for dmt in cb.tuyenBay.dsDauMucTuyen:
            if not dmt.diemDen:
                ten_di = f"{dmt.sanBay.thanhPho} ({dmt.sanBay.tenSanBay})"
            else:
                ten_den = f"{dmt.sanBay.thanhPho} ({dmt.sanBay.tenSanBay})"

        # Bỏ qua nếu chuyến bay không có đủ cả điểm đi và điểm đến
        if not ten_di or not ten_den:
            continue

        ghe_hang_1, ghe_hang_2 = 0, 0
        for ct in cb.dsChiTietHangVe:
            if ct.hangVe_id == 1:
                ghe_hang_1 = f"{ct.gheTrong}/{ct.tongGhe}"
            elif ct.hangVe_id == 2:
                ghe_hang_2 = f"{ct.gheTrong}/{ct.tongGhe}"

        ket_qua.append({
            'ma_cb': f"VNJET0{cb.id}",
            'diem_di': ten_di,
            'diem_den': ten_den,
            'ngay_bay': cb.khoiHanh.strftime('%d/%m/%Y'),
            'gio_bay': cb.khoiHanh.strftime('%H:%M'),
            'thoi_gian_bay': cb.thoiGianBay,
            'ghe_hang_1': ghe_hang_1,
            'ghe_hang_2': ghe_hang_2
        })

    return ket_qua

def them_lich_bay(diem_di_id, diem_den_id, ngay_bay, gio_khoi_hanh,
                  thoi_gian_bay, ghe_hang_1, ghe_hang_2,
                  ds_sbtg=None, ds_tgd=None, nhan_vien_id=None):
    if diem_di_id == diem_den_id:
        raise Exception("Điểm đi và điểm đến không được trùng nhau!")

    quy_dinh = QuyDinh.query.first()
    tg_bay = int(thoi_gian_bay)

    # 1. Kiểm tra quy định thời gian bay tối thiểu
    if quy_dinh and quy_dinh.thoiGianBayToiThieu and tg_bay < quy_dinh.thoiGianBayToiThieu:
        raise Exception(f"Thời gian bay tối thiểu phải từ {quy_dinh.thoiGianBayToiThieu} phút trở lên!")

    # Lọc các dòng sân bay trung gian hợp lệ
    ds_trung_gian_hop_le = []
    if ds_sbtg and ds_tgd:
        for sb_id, tgd in zip(ds_sbtg, ds_tgd):
            if sb_id and tgd:
                ds_trung_gian_hop_le.append((int(sb_id), int(tgd)))

    # 2. Kiểm tra quy định sân bay trung gian và thời gian dừng
    if quy_dinh:
        if quy_dinh.sanBayTrungGianToiDa is not None and len(ds_trung_gian_hop_le) > quy_dinh.sanBayTrungGianToiDa:
            raise Exception(f"Số sân bay trung gian tối đa chỉ được phép là {quy_dinh.sanBayTrungGianToiDa}!")

        for _, tgd in ds_trung_gian_hop_le:
            if quy_dinh.thoiGianDungToiThieu and tgd < quy_dinh.thoiGianDungToiThieu:
                raise Exception(
                    f"Thời gian dừng tối thiểu tại sân bay trung gian là {quy_dinh.thoiGianDungToiThieu} phút!")
            if quy_dinh.thoiGianDungToiDa and tgd > quy_dinh.thoiGianDungToiDa:
                raise Exception(f"Thời gian dừng tối đa tại sân bay trung gian là {quy_dinh.thoiGianDungToiDa} phút!")

    # 3. Kiểm tra tổng số lượng ghế hạng 1 + hạng 2 so với quy định
    g1 = int(ghe_hang_1)
    g2 = int(ghe_hang_2)
    if g1 < 0 or g2 < 0:
        raise Exception("Số lượng ghế từng hạng không được nhỏ hơn 0!")

    if quy_dinh and quy_dinh.soLuongHangVe is not None:
        tong_quy_dinh = int(quy_dinh.soLuongHangVe)
        if g1 + g2 > tong_quy_dinh:
            raise Exception(f"Chuyến bay chỉ chứa tổng tối đa {tong_quy_dinh} ghế theo quy định!")

    # 4. Tìm tuyến bay tương ứng với điểm đi và điểm đến (chưa có thì tự tạo mới)
    tuyen_bay_id = None
    for tb in TuyenBay.query.all():
        id_di, id_den = None, None
        for dmt in tb.dsDauMucTuyen:
            if not dmt.diemDen:
                id_di = str(dmt.sanBay_id)
            else:
                id_den = str(dmt.sanBay_id)
        if id_di == str(diem_di_id) and id_den == str(diem_den_id):
            tuyen_bay_id = tb.id
            break

    if not tuyen_bay_id:
        gia_mac_dinh = float(quy_dinh.bangDonGiaVe) if (quy_dinh and quy_dinh.bangDonGiaVe) else 1000000
        tb_moi = TuyenBay(donGia=gia_mac_dinh)
        db.session.add(tb_moi)
        db.session.flush()

        db.session.add(DauMucTuyen(tuyenBay_id=tb_moi.id, sanBay_id=int(diem_di_id), diemDen=False))
        db.session.add(DauMucTuyen(tuyenBay_id=tb_moi.id, sanBay_id=int(diem_den_id), diemDen=True))
        tuyen_bay_id = tb_moi.id

    # 5. Tạo chuyến bay mới
    khoi_hanh = datetime.strptime(f"{ngay_bay} {gio_khoi_hanh}", "%Y-%m-%d %H:%M")
    cb_moi = ChuyenBay(
        khoiHanh=khoi_hanh,
        thoiGianBay=tg_bay,
        tuyenBay_id=tuyen_bay_id,
        nhanVien_id=nhan_vien_id
    )
    db.session.add(cb_moi)
    db.session.flush()

    # 6. Thêm chi tiết ghế hạng 1 và hạng 2
    db.session.add(ChiTietHangVe(chuyenBay_id=cb_moi.id, hangVe_id=1, tongGhe=g1, gheTrong=g1))
    db.session.add(ChiTietHangVe(chuyenBay_id=cb_moi.id, hangVe_id=2, tongGhe=g2, gheTrong=g2))

    # 7. Thêm danh sách sân bay trung gian (nếu có)
    da_chon = {int(diem_di_id), int(diem_den_id)}
    for sb_id, tgd in ds_trung_gian_hop_le:
        if sb_id in da_chon:
            raise Exception("Sân bay trung gian không được trùng điểm đi, điểm đến hoặc lặp lại!")
        da_chon.add(sb_id)
        db.session.add(SanBayTrungGian(
            chuyenBay_id=cb_moi.id,
            sanBay_id=sb_id,
            thoiGianDung=tgd
        ))

    db.session.commit()
    return cb_moi

def load_quy_dinh():
    return QuyDinh.query.first()

def cap_nhat_quy_dinh(tg_bay_toi_thieu, so_sb_trung_gian_toi_da,
                      tg_dung_toi_thieu, tg_dung_toi_da,
                      tg_dat_ve_cham_nhat, tg_ban_ve_cham_nhat,
                      so_luong_hang_ve, don_gia_ve):
    tg_dung_min = int(tg_dung_toi_thieu)
    tg_dung_max = int(tg_dung_toi_da)
    if tg_dung_min > tg_dung_max:
        raise Exception("Thời gian dừng tối thiểu không được lớn hơn thời gian dừng tối đa!")

    sl_hang_ve = int(so_luong_hang_ve)
    gia_ve = float(don_gia_ve)
    if sl_hang_ve <= 0 or gia_ve < 0:
        raise Exception("Số lượng hạng vé và đơn giá vé phải hợp lệ!")

    qd = QuyDinh.query.first()
    if not qd:
        qd = QuyDinh(id=1)
        db.session.add(qd)

    qd.thoiGianBayToiThieu = int(tg_bay_toi_thieu)
    qd.sanBayTrungGianToiDa = int(so_sb_trung_gian_toi_da)
    qd.thoiGianDungToiThieu = tg_dung_min
    qd.thoiGianDungToiDa = tg_dung_max
    qd.soGioDatTruoc = int(tg_dat_ve_cham_nhat)
    qd.soGioBanTruoc = int(tg_ban_ve_cham_nhat)
    qd.soLuongHangVe = sl_hang_ve
    qd.bangDonGiaVe = gia_ve

    db.session.commit()
    return qd

def cap_nhat_san_bay(ds_id, ds_thanh_pho, ds_ten_san_bay, ds_quoc_gia):
    ds_hien_tai = {str(sb.id): sb for sb in SanBay.query.all()}
    ids_giu_lai = set()

    # 1. Cập nhật sân bay cũ hoặc thêm sân bay mới
    for sb_id, tp, ten, qg in zip(ds_id, ds_thanh_pho, ds_ten_san_bay, ds_quoc_gia):
        tp = tp.strip()
        ten = ten.strip()
        qg = qg.strip()
        if not tp or not ten or not qg:
            continue

        if sb_id and sb_id in ds_hien_tai:
            sb = ds_hien_tai[sb_id]
            sb.thanhPho = tp
            sb.tenSanBay = ten
            sb.quocGia = qg
            ids_giu_lai.add(sb_id)
        else:
            db.session.add(SanBay(thanhPho=tp, tenSanBay=ten, quocGia=qg))

    # 2. Xóa thẳng các sân bay đã bấm Xóa trên giao diện
    for sb_id, sb in ds_hien_tai.items():
        if sb_id not in ids_giu_lai:
            DauMucTuyen.query.filter_by(sanBay_id=sb.id).delete()
            SanBayTrungGian.query.filter_by(sanBay_id=sb.id).delete()
            db.session.delete(sb)

    db.session.commit()
    return "Cập nhật danh sách sân bay thành công!"

def thong_ke_doanh_thu(thang=None, nam=None):
    ds_tb = TuyenBay.query.all()
    ket_qua = []
    tong_doanh_thu_chung = 0

    for tb in ds_tb:
        # 1. Lấy tên điểm đi & điểm đến
        ten_di, ten_den = '', ''
        for dmt in tb.dsDauMucTuyen:
            if not dmt.diemDen:
                ten_di = f"{dmt.sanBay.thanhPho} ({dmt.sanBay.tenSanBay})"
            else:
                ten_den = f"{dmt.sanBay.thanhPho} ({dmt.sanBay.tenSanBay})"

        # 2. Lọc chuyến bay thuộc tháng/năm được chọn
        doanh_thu_tuyen = 0
        so_luot_bay = 0

        for cb in tb.dsChuyenBay:
            if thang and cb.khoiHanh.month != int(thang):
                continue
            if nam and cb.khoiHanh.year != int(nam):
                continue

            so_luot_bay += 1
            for v in cb.dsVe:
                doanh_thu_tuyen += float(v.giaVe)

        tong_doanh_thu_chung += doanh_thu_tuyen
        ket_qua.append({
            'tuyen_bay': f"{ten_di} - {ten_den}",
            'doanh_thu': int(doanh_thu_tuyen),
            'so_luot_bay': so_luot_bay
        })

    # 3. Tính tỷ lệ (%) doanh thu
    for item in ket_qua:
        if tong_doanh_thu_chung > 0:
            item['ty_le'] = round((item['doanh_thu'] / tong_doanh_thu_chung) * 100, 2)
        else:
            item['ty_le'] = 0

    return ket_qua, int(tong_doanh_thu_chung)



import json
from datetime import datetime
from flask import render_template, request, redirect, url_for
from flask_login import login_user, current_user
from eapp import app, login_manager
import dao

@app.route('/login', methods=['GET', 'POST'])
def login():
    err_msg = None
    if request.method == 'POST':
        phone = request.form.get('phone')
        user = dao.check_login(phone)

        if user:
            login_user(user)
            if user.vaiTro == 'Khách Hàng':
                return redirect(url_for('customers_index'))
            elif user.vaiTro == 'Nhân viên bán vé':
                return redirect(url_for('employees_banve'))
            elif user.vaiTro == 'Nhân viên lập lịch':
                return redirect(url_for('employees_laplich'))
            elif user.vaiTro == 'Người quản trị':
                return redirect(url_for('admin_thayquydinh'))
        else:
            err_msg = 'Số điện thoại không tồn tại trong hệ thống!'

    return render_template('login.html', err_msg=err_msg)

@login_manager.user_loader
def load_user(user_id):
    return dao.get_taikhoan_by_id(user_id)
@app.route('/')
def notlogin_index():
    san_bays = dao.load_san_bay()
    msg = request.args.get('msg')
    return render_template('notlogin_index.html', san_bays=san_bays, msg=msg)

@app.route('/tracuuve')
def notlogin_tracuuve():
    diem_di = request.args.get('diem_di')
    diem_den = request.args.get('diem_den')
    ngay_di = request.args.get('ngaydi')

    ds_ve = dao.tim_ve(diem_di, diem_den, ngay_di)
    return render_template('notlogin_tracuuve.html',
                           ds_ve=ds_ve)

@app.route('/datve', methods=['GET', 'POST'])
def notlogin_datve():
    chuyen_bay_id = request.values.get('chuyen_bay_id')
    hang_ve_id = request.values.get('hang_ve_id')

    thong_tin_ve = None
    if chuyen_bay_id and hang_ve_id:
        thong_tin_ve = dao.get_thong_tin_ve(chuyen_bay_id, hang_ve_id)

    if request.method == 'POST':
        khach_hang = {
            'hoten': request.form.get('hoten'),
            'gioitinh': request.form.get('gioitinh'),
            'ngaysinh': request.form.get('ngaysinh'),
            'cccd': request.form.get('cccd'),
            'sdt': '',
            'email': request.form.get('email'),
            'phuongthuc': request.form.get('phuongthuc')
        }
        return render_template('thanhtoan.html',
                               ve=thong_tin_ve,
                               kh=khach_hang,
                               nguon='notlogin')

    return render_template('notlogin_datve.html', ve=thong_tin_ve)

@app.route('/customers')
def customers_index():
    san_bays = dao.load_san_bay()
    msg = request.args.get('msg')
    return render_template('customers_index.html', san_bays=san_bays, msg=msg)

@app.route('/customers/tracuuve')
def customers_tracuuve():
    diem_di = request.args.get('diem_di')
    diem_den = request.args.get('diem_den')
    ngay_di = request.args.get('ngaydi')

    ds_ve = dao.tim_ve(diem_di, diem_den, ngay_di)
    return render_template('customers_tracuuve.html',
                           ds_ve=ds_ve)

@app.route('/customers/datve', methods=['GET', 'POST'])
def customers_datve():
    chuyen_bay_id = request.values.get('chuyen_bay_id')
    hang_ve_id = request.values.get('hang_ve_id')

    thong_tin_ve = None
    if chuyen_bay_id and hang_ve_id:
        thong_tin_ve = dao.get_thong_tin_ve(chuyen_bay_id, hang_ve_id)

    if request.method == 'POST':
        khach_hang = {
            'hoten': request.form.get('hoten'),
            'gioitinh': request.form.get('gioitinh'),
            'ngaysinh': request.form.get('ngaysinh'),
            'cccd': request.form.get('cccd'),
            'sdt': current_user.soDT if current_user.is_authenticated else '',
            'email': request.form.get('email'),
            'phuongthuc': request.form.get('phuongthuc')
        }
        return render_template('thanhtoan.html',
                               ve=thong_tin_ve,
                               kh=khach_hang,
                               nguon='customers')

    return render_template('customers_datve.html', ve=thong_tin_ve)

@app.route('/employees/banve', methods=['GET', 'POST'])
def employees_banve():
    msg = None
    err_msg = None

    if request.method == 'POST':
        try:
            ho_ten = request.form.get('hoten')
            ngay_sinh = request.form.get('ngaysinh')
            cccd = request.form.get('cccd')
            sdt = request.form.get('sdt')
            chuyen_bay_id = request.form.get('chuyen_bay_id')
            hang_ve_id = request.form.get('hang_ve_id')

            nhan_vien_id = current_user.nhanVien_id if current_user.is_authenticated else None

            dao.xuat_ve(ho_ten, ngay_sinh, cccd, sdt, chuyen_bay_id, hang_ve_id, nhan_vien_id)
            msg = 'Xuất vé thành công!'
        except Exception as ex:
            err_msg = f'Lỗi xuất vé: {str(ex)}'

    diem_di = request.args.get('diemdi', '')
    diem_den = request.args.get('diemden', '')
    gio_khoi_hanh = request.args.get('giokhoihanh', '')

    san_bays = dao.load_san_bay()
    hang_ves = dao.load_hang_ve()

    hang_ghe = request.args.get('hangghe')
    if not hang_ghe and hang_ves:
        hang_ghe = str(hang_ves[0].id)

    ds_cb = dao.tim_chuyen_bay(diem_di, diem_den, hang_ghe, gio_khoi_hanh)

    return render_template('employees_banve.html',
                           san_bays=san_bays,
                           hang_ves=hang_ves,
                           ds_cb=ds_cb,
                           diem_di=diem_di,
                           diem_den=diem_den,
                           hang_ghe=hang_ghe,
                           gio_khoi_hanh=gio_khoi_hanh,
                           msg=msg,
                           err_msg=err_msg)

@app.route('/employees/laplich', methods=['GET', 'POST'])
def employees_laplich():
    msg = None
    err_msg = None

    if request.method == 'POST':
        try:
            diem_di = request.form.get('diem_di')
            diem_den = request.form.get('diem_den')
            ngay_bay = request.form.get('ngay_bay')
            gio_khoi_hanh = request.form.get('gio_khoi_hanh')
            thoi_gian_bay = request.form.get('thoi_gian_bay')
            ghe_hang_1 = request.form.get('ghe_hang_1')
            ghe_hang_2 = request.form.get('ghe_hang_2')
            ds_sbtg = request.form.getlist('san_bay_trung_gian[]')
            ds_tgd = request.form.getlist('thoi_gian_dung[]')

            nhan_vien_id = current_user.nhanVien_id if current_user.is_authenticated else None

            dao.them_lich_bay(diem_di, diem_den, ngay_bay, gio_khoi_hanh,
                              thoi_gian_bay, ghe_hang_1, ghe_hang_2,
                              ds_sbtg, ds_tgd, nhan_vien_id)
            msg = 'Lưu lịch bay thành công!'
        except Exception as ex:
            err_msg = f'Lỗi: {str(ex)}'

    san_bays = dao.load_san_bay()
    ds_cb = dao.load_lich_bay()

    return render_template('employees_laplich.html',
                           san_bays=san_bays,
                           ds_cb=ds_cb,
                           msg=msg,
                           err_msg=err_msg)

@app.route('/admin/quanlychuyenbay', methods=['GET', 'POST'])
def admin_quanlychuyenbay():
    msg, err_msg = None, None

    if request.method == 'POST':
        cb_id = request.form.get('selected_id')
        try:
            dao.xoa_chuyen_bay(cb_id)
            msg = 'Xóa chuyến bay thành công!'
        except Exception as ex:
            err_msg = str(ex)

    kw = request.args.get('kw', '').strip()
    ds_cb = dao.tim_kiem_chuyen_bay(kw) if kw else dao.nap_ds_chuyen_bay()
    return render_template('admin_quanlychuyenbay.html', ds_cb=ds_cb, kw=kw, msg=msg, err_msg=err_msg)

@app.route('/admin/themchuyenbay', methods=['GET', 'POST'])
def admin_themchuyenbay():
    err_msg = None
    hang_ves = dao.load_hang_ve()

    if request.method == 'POST':
        try:
            ds_ghe = {hv.id: int(request.form.get(f'tong_ghe_{hv.id}', 0)) for hv in hang_ves}
            ds_sb_tg = request.form.getlist('san_bay_trung_gian[]')
            ds_tg_dung = request.form.getlist('thoi_gian_dung[]')

            dao.them_chuyen_bay(
                tuyen_bay_id=request.form.get('tuyen_bay_id'),
                khoi_hanh_str=request.form.get('khoi_hanh'),
                thoi_gian_bay=request.form.get('thoi_gian_bay'),
                ds_ghe=ds_ghe,
                ds_sbtg=list(zip(ds_sb_tg, ds_tg_dung))
            )
            return redirect(url_for('admin_quanlychuyenbay'))
        except Exception as ex:
            err_msg = str(ex)

    ds_tb = dao.nap_ds_tuyen_bay()
    san_bays = dao.load_san_bay()
    return render_template('admin_themchuyenbay.html', ds_tb=ds_tb, hang_ves=hang_ves, san_bays=san_bays, err_msg=err_msg)

@app.route('/admin/capnhatchuyenbay/<int:cb_id>', methods=['GET', 'POST'])
def admin_capnhatchuyenbay(cb_id):
    err_msg = None
    hang_ves = dao.load_hang_ve()

    if request.method == 'POST':
        try:
            ds_ghe_moi = {hv.id: int(request.form.get(f'tong_ghe_{hv.id}', 0)) for hv in hang_ves}
            ds_sb_tg = request.form.getlist('san_bay_trung_gian[]')
            ds_tg_dung = request.form.getlist('thoi_gian_dung[]')

            dao.cap_nhat_chuyen_bay(
                cb_id=cb_id,
                tuyen_bay_id=request.form.get('tuyen_bay_id'),
                khoi_hanh_str=request.form.get('khoi_hanh'),
                thoi_gian_bay=request.form.get('thoi_gian_bay'),
                ds_ghe_moi=ds_ghe_moi,
                ds_sbtg=list(zip(ds_sb_tg, ds_tg_dung))
            )
            return redirect(url_for('admin_quanlychuyenbay'))
        except Exception as ex:
            err_msg = str(ex)

    cb = dao.get_chuyen_bay_by_id(cb_id)
    ds_tb = dao.nap_ds_tuyen_bay()
    san_bays = dao.load_san_bay()
    return render_template('admin_capnhatchuyenbay.html', cb=cb, ds_tb=ds_tb, hang_ves=hang_ves, san_bays=san_bays, err_msg=err_msg)

@app.route('/admin/quanlytuyenbay', methods=['GET', 'POST'])
def admin_quanlytuyenbay():
    msg, err_msg = None, None

    if request.method == 'POST':
        tb_id = request.form.get('selected_id')
        try:
            dao.xoa_tuyen_bay(tb_id)
            msg = 'Xóa tuyến bay thành công!'
        except Exception as ex:
            err_msg = str(ex)

    kw = request.args.get('kw', '').strip()
    ds_tb = dao.tim_kiem_tuyen_bay(kw) if kw else dao.nap_ds_tuyen_bay()
    return render_template('admin_quanlytuyenbay.html', ds_tb=ds_tb, kw=kw, msg=msg, err_msg=err_msg)

@app.route('/admin/themtuyenbay', methods=['GET', 'POST'])
def admin_themtuyenbay():
    err_msg = None
    if request.method == 'POST':
        try:
            dao.them_tuyen_bay(
                diem_di_id=request.form.get('diem_di_id'),
                diem_den_id=request.form.get('diem_den_id'),
                don_gia=request.form.get('don_gia')
            )
            return redirect(url_for('admin_quanlytuyenbay'))
        except Exception as ex:
            err_msg = str(ex)

    san_bays = dao.load_san_bay()
    return render_template('admin_themtuyenbay.html', san_bays=san_bays, err_msg=err_msg)

@app.route('/admin/capnhattuyenbay/<int:tb_id>', methods=['GET', 'POST'])
def admin_capnhattuyenbay(tb_id):
    err_msg = None
    if request.method == 'POST':
        try:
            dao.cap_nhat_tuyen_bay(
                tb_id=tb_id,
                diem_di_id=request.form.get('diem_di_id'),
                diem_den_id=request.form.get('diem_den_id'),
                don_gia=request.form.get('don_gia')
            )
            return redirect(url_for('admin_quanlytuyenbay'))
        except Exception as ex:
            err_msg = str(ex)

    tb = dao.get_tuyen_bay_by_id(tb_id)
    san_bays = dao.load_san_bay()
    return render_template('admin_capnhattuyenbay.html', tb=tb, san_bays=san_bays, err_msg=err_msg)

@app.route('/admin/thayquydinh', methods=['GET', 'POST'])
def admin_thayquydinh():
    msg = None
    err_msg = None

    if request.method == 'POST':
        action = request.form.get('action')
        try:
            if action == 'quy_dinh_chung':
                dao.cap_nhat_quy_dinh(
                    request.form.get('tg_bay_toi_thieu'),
                    request.form.get('so_sb_trung_gian_toi_da'),
                    request.form.get('tg_dung_toi_thieu'),
                    request.form.get('tg_dung_toi_da'),
                    request.form.get('tg_dat_ve_cham_nhat'),
                    request.form.get('tg_ban_ve_cham_nhat'),
                    request.form.get('so_luong_hang_ve'),
                    request.form.get('don_gia_ve')
                )
                msg = 'Cập nhật quy định chung thành công!'


            elif action == 'cap_nhat_san_bay':
                ds_id = request.form.getlist('san_bay_id[]')
                ds_thanh_pho = request.form.getlist('thanh_pho[]')
                ds_ten_san_bay = request.form.getlist('ten_san_bay[]')
                ds_quoc_gia = request.form.getlist('quoc_gia[]')
                msg = dao.cap_nhat_san_bay(ds_id, ds_thanh_pho, ds_ten_san_bay, ds_quoc_gia)
        except Exception as ex:
            err_msg = f'Lỗi: {str(ex)}'

    quy_dinh = dao.load_quy_dinh()
    san_bays = dao.load_san_bay()
    return render_template('admin_thayquydinh.html',
                           quy_dinh=quy_dinh,
                           san_bays=san_bays,
                           msg=msg,
                           err_msg=err_msg)

@app.route('/admin/xembang', methods=['GET', 'POST'])
def admin_xembang():
    now = datetime.now()
    thang = request.form.get('thang', now.month)
    nam = request.form.get('nam', now.year)

    ds_thong_ke = []
    tong_doanh_thu = 0

    if request.method == 'POST':
        ds_thong_ke, tong_doanh_thu = dao.thong_ke_doanh_thu(thang=thang, nam=nam)

    return render_template('admin_xembang.html',
                           ds_thong_ke=ds_thong_ke,
                           tong_doanh_thu=tong_doanh_thu,
                           thang=int(thang),
                           nam=int(nam))

@app.route('/admin/xembieudo', methods=['GET', 'POST'])
def admin_xembieudo():
    now = datetime.now()
    thang = int(request.form.get('thang', now.month))
    nam = int(request.form.get('nam', now.year))
    hinh_dang = request.form.get('hinh_dang', 'bar')       # 'bar' (cột) hoặc 'pie' (tròn)
    dang_so_lieu = request.form.get('dang_so_lieu', 'vnd') # 'vnd' hoặc 'percent'

    ds_thong_ke = []
    if request.method == 'POST':
        ds_thong_ke, _ = dao.thong_ke_doanh_thu(thang=thang, nam=nam)

    # Tách dữ liệu thành các mảng đơn giản để đưa vào Chart.js
    labels = [item['tuyen_bay'] for item in ds_thong_ke]
    data_values = [
        item['doanh_thu'] if dang_so_lieu == 'vnd' else item['ty_le']
        for item in ds_thong_ke
    ]

    return render_template('admin_xembieudo.html',
                           thang=thang,
                           nam=nam,
                           hinh_dang=hinh_dang,
                           dang_so_lieu=dang_so_lieu,
                           labels_json=json.dumps(labels),
                           data_json=json.dumps(data_values),
                           da_ve=(request.method == 'POST'))

@app.route('/customers/giove')
def customers_giove():
    if not current_user.is_authenticated:
        return redirect(url_for('login'))

    ds_ve = dao.load_ve_khach_hang(current_user)
    return render_template('customers_giove.html', ds_ve=ds_ve)

@app.route('/xacnhanthanhtoan', methods=['POST'])
def xacnhanthanhtoan():
    nguon = request.form.get('nguon', 'customers')

    # 1. Chưa đăng nhập: không lưu database, thông báo kiểm tra email và quay về notlogin_index
    if nguon == 'notlogin':
        return redirect(url_for('notlogin_index',
                                msg='Mua vé thành công hãy kiểm tra email'))

    # 2. Khách hàng đã đăng nhập: lưu vào bảng khachhang, ve và quay về customers_index
    chuyen_bay_id = request.form.get('chuyen_bay_id')
    hang_ve_id = request.form.get('hang_ve_id')
    ho_ten = request.form.get('hoten')
    ngay_sinh = request.form.get('ngaysinh')
    cccd = request.form.get('cccd')
    sdt = request.form.get('sdt', '')
    email = request.form.get('email', '')

    try:
        dao.dat_ve_online(ho_ten, ngay_sinh, cccd, sdt, email, chuyen_bay_id, hang_ve_id)
        return redirect(url_for('customers_index',
                                msg='Mua vé thành công!'))
    except Exception as ex:
        thong_tin_ve = dao.get_thong_tin_ve(chuyen_bay_id, hang_ve_id)
        khach_hang = {
            'hoten': ho_ten,
            'gioitinh': request.form.get('gioitinh'),
            'ngaysinh': ngay_sinh,
            'cccd': cccd,
            'sdt': sdt,
            'email': email,
            'phuongthuc': request.form.get('phuongthuc')
        }
        return render_template('thanhtoan.html',
                               ve=thong_tin_ve,
                               kh=khach_hang,
                               nguon=nguon,
                               err_msg=f'Lỗi thanh toán: {str(ex)}')

if __name__ == '__main__':
    with app.app_context():
        app.run(debug=True)
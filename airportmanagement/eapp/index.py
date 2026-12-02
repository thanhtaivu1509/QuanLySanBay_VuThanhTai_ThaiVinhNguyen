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
    return render_template('notlogin_index.html', san_bays=san_bays)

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
    chuyen_bay_id = request.args.get('chuyen_bay_id')
    hang_ve_id = request.args.get('hang_ve_id')

    thong_tin_ve = None
    if chuyen_bay_id and hang_ve_id:
        thong_tin_ve = dao.get_thong_tin_ve(chuyen_bay_id, hang_ve_id)

    return render_template('notlogin_datve.html', ve=thong_tin_ve)

@app.route('/customers')
def customers_index():
    san_bays = dao.load_san_bay()
    return render_template('customers_index.html', san_bays=san_bays)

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
    chuyen_bay_id = request.args.get('chuyen_bay_id')
    hang_ve_id = request.args.get('hang_ve_id')

    thong_tin_ve = None
    if chuyen_bay_id and hang_ve_id:
        thong_tin_ve = dao.get_thong_tin_ve(chuyen_bay_id, hang_ve_id)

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

@app.route('/employees/laplich')
def employees_laplich():
    return render_template('employees_laplich.html')

@app.route('/admin/xembieudo')
def admin_xembieudo():
     return render_template('admin_xembieudo.html')

@app.route('/admin/xembang')
def admin_xembang():
     return render_template('admin_xembang.html')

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

@app.route('/admin/thayquydinh')
def admin_thayquydinh():
     return render_template('admin_thayquydinh.html')

if __name__ == '__main__':
    with app.app_context():
        app.run(debug=True)
from flask import render_template, request, redirect, url_for
from flask_login import login_user, current_user
from eapp import app, login_manager
import dao


@login_manager.user_loader
def load_user(user_id):
    return dao.get_taikhoan_by_id(user_id)
@app.route('/')
def notlogin_index():
    san_bays = dao.load_san_bay()
    return render_template('notlogin_index.html', san_bays=san_bays)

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

# @app.route('/datve')
# def notlogin_datve():
#     return render_template('notlogin_datve.html')
#
@app.route('/tracuuve')
def notlogin_tracuuve():
    return render_template('notlogin_tracuuve.html')

# @app.route('/customers/datve')
# def customers_datve():
#     return render_template('customers_datve.html')
#
@app.route('/customers')
def customers_index():
    san_bays = dao.load_san_bay()
    return render_template('customers_index.html', san_bays=san_bays)

@app.route('/customers/tracuuve')
def customers_tracuuve():
    return render_template('customers_tracuuve.html')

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

@app.route('/admin/quanlychuyenbay')
def admin_quanlychuyenbay():
     return render_template('admin_quanlychuyenbay.html')

@app.route('/admin/thayquydinh')
def admin_thayquydinh():
     return render_template('admin_thayquydinh.html')

@app.route('/admin/quanlytuyenbay')
def admin_quanlytuyenbay():
     return render_template('admin_quanlytuyenbay.html')

if __name__ == '__main__':
    with app.app_context():
        app.run(debug=True)
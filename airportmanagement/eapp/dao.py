from models import SanBay, TaiKhoan

def load_san_bay():
    return SanBay.query.all()

def get_taikhoan_by_id(user_id):
    return TaiKhoan.query.get(int(user_id))

def check_login(so_dt):
    if not so_dt:
        return None
    return TaiKhoan.query.filter(TaiKhoan.soDT == so_dt.strip()).first()
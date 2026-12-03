from sqlalchemy import Column, Integer, String, Boolean, Date, DateTime, ForeignKey, DECIMAL, CheckConstraint
from sqlalchemy.dialects.mysql import TINYINT, DOUBLE
from sqlalchemy.orm import relationship
from flask_login import UserMixin
from __init__ import db


class BaseModel(db.Model):
    __abstract__ = True
    id = Column(Integer, primary_key=True, autoincrement=True)


class KhachHang(BaseModel):
    __tablename__ = 'khachhang'
    hoTen = Column(String(150), nullable=False)
    soDienThoai = Column(String(20))
    email = Column(String(255))
    cccd = Column(String(20))
    ngaySinh = Column(Date)

    taiKhoan = relationship('TaiKhoan', backref='khachHang', uselist=False)
    dsVe = relationship('Ve', backref='khachHang')


class NhanVien(BaseModel):
    __tablename__ = 'nhanvien'
    hoTen = Column(String(150), nullable=False)

    taiKhoan = relationship('TaiKhoan', backref='nhanVien', uselist=False)
    dsChuyenBay = relationship('ChuyenBay', backref='nhanVien')
    dsVe = relationship('Ve', backref='nhanVien')


class TaiKhoan(BaseModel, UserMixin):
    __tablename__ = 'taikhoan'
    soDT = Column(String(20), nullable=False, unique=True)
    vaiTro = Column(String(50), nullable=False)
    khachHang_id = Column(Integer, ForeignKey('khachhang.id'), unique=True, nullable=True)
    nhanVien_id = Column(Integer, ForeignKey('nhanvien.id'), unique=True, nullable=True)

    __table_args__ = (
        CheckConstraint('(khachHang_id IS NULL OR nhanVien_id IS NULL)', name='chk_taikhoan_doi_tuong'),
    )


class HangVe(BaseModel):
    __tablename__ = 'hangve'
    tenHangVe = Column(String(100), nullable=False)
    heSo = Column(DOUBLE, nullable=False)

    dsVe = relationship('Ve', backref='hangVe')
    dsChiTietHangVe = relationship('ChiTietHangVe', backref='hangVe')


class SanBay(BaseModel):
    __tablename__ = 'sanbay'
    thanhPho = Column(String(100))
    quocGia = Column(String(100))
    tenSanBay = Column(String(150), nullable=False)

    dsDauMucTuyen = relationship('DauMucTuyen', backref='sanBay')
    dsSanBayTrungGian = relationship('SanBayTrungGian', backref='sanBay')


class TuyenBay(BaseModel):
    __tablename__ = 'tuyenbay'
    donGia = Column(DOUBLE, nullable=False)

    dsDauMucTuyen = relationship('DauMucTuyen', backref='tuyenBay')
    dsChuyenBay = relationship('ChuyenBay', backref='tuyenBay')


class DauMucTuyen(db.Model):
    __tablename__ = 'daumuctuyen'
    tuyenBay_id = Column(Integer, ForeignKey('tuyenbay.id'), primary_key=True)
    sanBay_id = Column(Integer, ForeignKey('sanbay.id'), primary_key=True)
    diemDen = Column(Boolean, nullable=False)


class ChuyenBay(BaseModel):
    __tablename__ = 'chuyenbay'
    khoiHanh = Column(DateTime, nullable=False)
    thoiGianBay = Column(Integer)
    tuyenBay_id = Column(Integer, ForeignKey('tuyenbay.id'), nullable=False)
    nhanVien_id = Column(Integer, ForeignKey('nhanvien.id'), nullable=True)

    dsSanBayTrungGian = relationship('SanBayTrungGian', backref='chuyenBay')
    dsChiTietHangVe = relationship('ChiTietHangVe', backref='chuyenBay')
    dsVe = relationship('Ve', backref='chuyenBay')


class SanBayTrungGian(db.Model):
    __tablename__ = 'sanbaytrunggian'
    chuyenBay_id = Column(Integer, ForeignKey('chuyenbay.id'), primary_key=True)
    sanBay_id = Column(Integer, ForeignKey('sanbay.id'), primary_key=True)
    thoiGianDung = Column(Integer, nullable=False)


class ChiTietHangVe(db.Model):
    __tablename__ = 'chitiethangve'
    chuyenBay_id = Column(Integer, ForeignKey('chuyenbay.id'), primary_key=True)
    hangVe_id = Column(Integer, ForeignKey('hangve.id'), primary_key=True)
    tongGhe = Column(Integer, nullable=False)
    gheTrong = Column(Integer, nullable=False)

    __table_args__ = (
        CheckConstraint('tongGhe >= 0 AND gheTrong >= 0 AND gheTrong <= tongGhe', name='chk_chitiethangve_ghe'),
    )


class Ve(BaseModel):
    __tablename__ = 've'
    giaVe = Column(DECIMAL(12, 2), nullable=False)
    ngayMua = Column(DateTime, nullable=False)
    trangThaiVe = Column(String(50), nullable=False)
    khachHang_id = Column(Integer, ForeignKey('khachhang.id'), nullable=False)
    hangVe_id = Column(Integer, ForeignKey('hangve.id'), nullable=False)
    chuyenBay_id = Column(Integer, ForeignKey('chuyenbay.id'), nullable=False)
    nhanVien_id = Column(Integer, ForeignKey('nhanvien.id'), nullable=True)

    thanhToan = relationship('ThanhToan', backref='ve', uselist=False)


class ThanhToan(BaseModel):
    __tablename__ = 'thanhtoan'
    maGiaoDich = Column(String(100))
    soTien = Column(DECIMAL(12, 2), nullable=False)
    thoiGian = Column(DateTime)
    trangThai = Column(String(50))
    ve_id = Column(Integer, ForeignKey('ve.id'), nullable=False, unique=True)


class QuyDinh(db.Model):
    __tablename__ = 'quydinh'
    id = Column(TINYINT, primary_key=True, default=1)
    sanBayTrungGianToiDa = Column(Integer)
    soLuongSanBay = Column(Integer)
    thoiGianBayToiThieu = Column(Integer)
    thoiGianDungToiThieu = Column(Integer)
    thoiGianDungToiDa = Column(Integer)
    soLuongHangVe = Column(Integer)
    bangDonGiaVe = Column(DOUBLE)
    soGioDatTruoc = Column(Integer)
    soGioBanTruoc = Column(Integer)

    __table_args__ = (
        CheckConstraint('id = 1', name='chk_quydinh_singleton'),
    )
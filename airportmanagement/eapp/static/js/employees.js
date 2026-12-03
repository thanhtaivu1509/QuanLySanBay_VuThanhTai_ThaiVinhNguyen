// --- 1. Chọn chuyến bay khi bán vé (employees_banve) ---
function chonChuyen(theChon, idChuyenBay, giaVe) {
    document.querySelectorAll('.chuyen-bay-item').forEach(el => el.classList.remove('border-primary', 'bg-white'));
    theChon.classList.add('border-primary', 'bg-white');

    document.getElementById('chuyen_bay_id').value = idChuyenBay;
    document.getElementById('gia-ve').innerText = giaVe + ' VNĐ';
}

// --- 2. Thêm / Xóa sân bay trung gian khi lập lịch (employees_laplich) ---
function capNhatSTTLapLich() {
    document.querySelectorAll('#danh-sach-trung-gian tr').forEach((tr, idx) => {
        tr.querySelector('.stt').innerText = idx + 1;
    });
}

function themSanBayLapLich() {
    const mau = document.getElementById('mau-dong-lap-lich').content.cloneNode(true);
    document.getElementById('danh-sach-trung-gian').appendChild(mau);
    capNhatSTTLapLich();
}

function xoaSanBayLapLich(btn) {
    btn.closest('tr').remove();
    capNhatSTTLapLich();
}
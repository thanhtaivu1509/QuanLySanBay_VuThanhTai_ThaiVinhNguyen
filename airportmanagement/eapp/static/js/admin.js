// --- 1. Chọn dòng & điều hướng Thêm / Xóa / Cập nhật (admin_header1) ---
function chonDong(dongTr, id) {
    document.querySelectorAll('tbody tr').forEach(tr => tr.classList.remove('table-warning'));
    dongTr.classList.add('table-warning');
    document.getElementById('selected_id').value = id;
}

function xacNhanXoa() {
    const id = document.getElementById('selected_id').value;
    if (!id) {
        alert('Vui lòng chọn dòng để xóa!');
        return;
    }
    if (confirm('Bạn chắc chắn muốn xóa?')) {
        document.getElementById('form-xoa').submit();
    }
}

function diToiTrangCapNhat() {
    const id = document.getElementById('selected_id').value;
    if (!id) {
        alert('Vui lòng bấm chọn 1 dòng trong danh sách trước khi cập nhật!');
        return;
    }

    if (window.location.pathname.includes('quanlytuyenbay')) {
        window.location.href = '/admin/capnhattuyenbay/' + id;
    } else if (window.location.pathname.includes('quanlychuyenbay')) {
        window.location.href = '/admin/capnhatchuyenbay/' + id;
    }
}

function diToiTrangThem() {
    if (window.location.pathname.includes('quanlytuyenbay')) {
        window.location.href = '/admin/themtuyenbay';
    } else if (window.location.pathname.includes('quanlychuyenbay')) {
        window.location.href = '/admin/themchuyenbay';
    }
}

// --- 2. Thêm / Xóa sân bay trung gian (Thêm & Cập nhật chuyến bay) ---
function capNhatSTTBang(idTbody) {
    document.querySelectorAll('#' + idTbody + ' tr').forEach((tr, idx) => {
        tr.querySelector('.stt').innerText = idx + 1;
    });
}

function themSanBayTrungGian() {
    const mau = document.getElementById('mau-dong-trung-gian').content.cloneNode(true);
    document.getElementById('danh-sach-trung-gian').appendChild(mau);
    capNhatSTTBang('danh-sach-trung-gian');
}

function xoaSanBayTrungGian(btn) {
    btn.closest('tr').remove();
    capNhatSTTBang('danh-sach-trung-gian');
}

// --- 3. Thêm / Xóa sân bay (Thay đổi quy định) ---
function themSanBayQuyDinh() {
    const mau = document.getElementById('mau-dong-san-bay').content.cloneNode(true);
    document.getElementById('bang-san-bay').appendChild(mau);
    capNhatSTTBang('bang-san-bay');
}

function xoaSanBayQuyDinh(btn) {
    btn.closest('tr').remove();
    capNhatSTTBang('bang-san-bay');
}
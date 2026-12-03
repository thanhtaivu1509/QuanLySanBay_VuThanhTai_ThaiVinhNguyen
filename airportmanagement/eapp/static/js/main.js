document.addEventListener('DOMContentLoaded', function () {
    const msgEl = document.getElementById('flash-msg');
    if (msgEl && msgEl.dataset.text) {
        alert(msgEl.dataset.text);
    }

    const errEl = document.getElementById('flash-err');
    if (errEl && errEl.dataset.text) {
        alert(errEl.dataset.text);
    }
});

function guiOTP() {
    const sdt = document.getElementById('username').value.trim();
    if (sdt === '') {
        alert('Vui lòng nhập số điện thoại');
        return;
    }
    document.getElementById('sdtHienThi').innerText = sdt;
    new bootstrap.Modal(document.getElementById('otpModal')).show();
}
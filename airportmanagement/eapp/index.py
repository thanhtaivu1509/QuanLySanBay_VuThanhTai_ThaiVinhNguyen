from flask import Flask, render_template

app = Flask(__name__)
@app.route('/')
def notlogin_index():
    return render_template('notlogin_index.html')

@app.route('/datve')
def notlogin_datve():
    return render_template('notlogin_datve.html')

@app.route('/tracuuve')
def notlogin_tracuuve():
    return render_template('notlogin_tracuuve.html')

@app.route('/login')
def login():
     return render_template('login.html')

@app.route('/customers/datve')
def customers_datve():
    return render_template('customers_datve.html')

@app.route('/customers')
def customers_index():
     return render_template('customers_index.html')

@app.route('/customers/tracuuve')
def customers_tracuuve():
    return render_template('customers_tracuuve.html')

@app.route('/employees/banve')
def employees_banve():
    return render_template('employees_banve.html')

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
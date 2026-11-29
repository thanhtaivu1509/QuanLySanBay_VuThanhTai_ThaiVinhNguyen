from flask import Flask, render_template

app = Flask(__name__)
# @app.route('/')
# def index():
#     return render_template('notlogin_index.html')

# @app.route('/')
# def ban_ve():
#     return render_template('employees_banve.html')

# @app.route('/')
# def ban_ve():
#     return render_template('employees_laplich.html')

# @app.route('/')
# def ban_ve():
#     return render_template('customers_datve.html')

# @app.route('/')
# def admin():
#      return render_template('admin_xembieudo.html')

# @app.route('/')
# def admin():
#      return render_template('admin_xembang.html')

# @app.route('/')
# def admin():
#      return render_template('admin_quanlychuyenbay.html')

# @app.route('/')
# def admin():
#      return render_template('admin_thayquydinh.html')


# @app.route('/')
# def admin():
#      return render_template('admin_quanlytuyenbay.html')

@app.route('/')
def admin():
     return render_template('login.html')

# @app.route('/')
# def admin():
#      return render_template('customers_index.html')

# @app.route('/')
# def ban_ve():
#     return render_template('customers_tracuuve.html')

# @app.route('/')
# def ban_ve():
#     return render_template('notlogin_tracuuve.html')

# @app.route('/')
# def ban_ve():
#     return render_template('notlogin_datve.html')

if __name__ == '__main__':
    with app.app_context():
        app.run(debug=True)
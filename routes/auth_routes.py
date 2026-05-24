from flask import render_template, request, redirect, url_for, flash
from werkzeug.security import check_password_hash
from flask_login import login_user, logout_user

from app import app
from extensions import db

from models.user_model import User


@app.route('/', methods=['GET', 'POST'])
def login():

    if request.method == 'POST':

        email = request.form.get('email')
        password = request.form.get('password')

        user = User.query.filter_by(email=email).first()

        if user and check_password_hash(user.password_hash, password):

            login_user(user)

            if user.is_admin:
                return redirect(url_for('admin_helpdesk'))

            return redirect(url_for('invoices'))

        flash('Credenciais inválidas', 'danger')

    return render_template('login.html')


@app.route('/logout')
def logout():

    logout_user()

    return redirect(url_for('login'))

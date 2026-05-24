from flask import render_template

from flask_login import login_required
from flask_login import current_user

from app import app


@app.route('/perfil')
@login_required
def profile():

    return render_template(
        'profile.html',
        user=current_user,
        is_admin=current_user.is_admin
    )

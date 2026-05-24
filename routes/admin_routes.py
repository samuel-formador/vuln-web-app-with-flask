from flask import render_template
from flask import request
from flask import redirect
from flask import url_for
from flask import abort

from flask_login import login_required
from flask_login import current_user

from app import app
from extensions import db

from models.helpdesk_model import HelpdeskTicket
from models.helpdesk_model import HelpdeskMessage


@app.route('/admin/helpdesk')
@login_required
def admin_helpdesk():

    if not current_user.is_admin:
        abort(403)

    tickets = HelpdeskTicket.query.all()
    messages = HelpdeskMessage.query.options(
        db.joinedload(HelpdeskMessage.user)
    ).all()

    return render_template(
        'admin_helpdesk.html',
        tickets=tickets,
        messages=messages,
        is_admin=True
    )


@app.route('/admin/helpdesk/<int:ticket_id>', methods=['POST'])
@login_required
def admin_reply(ticket_id):

    if not current_user.is_admin:
        abort(403)

    message = request.form.get('message')

    helpdesk_message = HelpdeskMessage(
        ticket_id=ticket_id,
        sender_id=current_user.id,
        message=message
    )

    db.session.add(helpdesk_message)
    db.session.commit()

    return redirect(url_for('admin_helpdesk'))

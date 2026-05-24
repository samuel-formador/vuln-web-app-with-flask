from flask import render_template
from flask import request
from flask import redirect
from flask import url_for

from flask_login import login_required
from flask_login import current_user

from app import app
from extensions import db

from models.helpdesk_model import HelpdeskTicket
from models.helpdesk_model import HelpdeskMessage


@app.route('/ajuda', methods=['GET', 'POST'])
@login_required
def helpdesk():

    if request.method == 'POST':

        subject = request.form.get('subject')
        message = request.form.get('message')

        ticket = HelpdeskTicket(
            user_id=current_user.id,
            subject=subject
        )

        db.session.add(ticket)
        db.session.commit()

        helpdesk_message = HelpdeskMessage(
            ticket_id=ticket.id,
            sender_id=current_user.id,
            message=message
        )

        db.session.add(helpdesk_message)
        db.session.commit()

        return redirect(url_for('helpdesk'))

    tickets = HelpdeskTicket.query.filter_by(
        user_id=current_user.id
    ).all()

    messages = HelpdeskMessage.query.options(
        db.joinedload(HelpdeskMessage.user)
    ).all()

    return render_template(
        'helpdesk.html',
        tickets=tickets,
        messages=messages,
        is_admin=current_user.is_admin
    )
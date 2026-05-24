from datetime import datetime

from extensions import db

from models.user_model import User


class HelpdeskTicket(db.Model):

    __tablename__ = 'helpdesk_ticket'

    id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(
        db.Integer,
        db.ForeignKey('users.id')
    )

    subject = db.Column(db.String(255))

    status = db.Column(db.String(20), default='OPEN')


class HelpdeskMessage(db.Model):

    __tablename__ = 'helpdesk_message'

    id = db.Column(db.Integer, primary_key=True)

    ticket_id = db.Column(
        db.Integer,
        db.ForeignKey('helpdesk_ticket.id')
    )

    sender_id = db.Column(
        db.Integer,
        db.ForeignKey('users.id')
    )
    user = db.relationship('User', foreign_keys=[sender_id])

    message = db.Column(db.Text)

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

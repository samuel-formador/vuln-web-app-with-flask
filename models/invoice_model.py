from datetime import datetime

from extensions import db

class Invoice(db.Model):

    __tablename__ = 'invoices'

    id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(
        db.Integer,
        db.ForeignKey('users.id'),
        nullable=False
    )

    invoice_number = db.Column(db.String(50))
    customer_name = db.Column(db.String(150))
    customer_nif = db.Column(db.String(20))
    description = db.Column(db.Text)
    amount = db.Column(db.Float)
    
    status = db.Column(db.String(20), default='ATIVA')

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

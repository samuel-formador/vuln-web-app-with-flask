from flask import render_template, redirect, url_for
from flask import request

from flask_login import login_required
from flask_login import current_user

from app import app
from extensions import db

from models.invoice_model import Invoice


@app.route('/faturas')
@login_required
def invoices():

    customer_name = request.args.get('customer_name')
    status = request.args.get('status')

    if current_user.is_admin:
        query = f"SELECT * FROM invoices"
    else:
        query = f"SELECT * FROM invoices WHERE user_id = {current_user.id}"

    if customer_name:
        query += f" AND customer_name = '{customer_name}'"

    if status:
        query += f" AND status = '{status}'"

    # Execucao de SQL puro
    invoices = db.session.execute(db.text(query)).mappings().all()

    return render_template(
        'invoices.html',
        invoices=invoices,
        is_admin=current_user.is_admin
    )


@app.route('/faturas/nova', methods=['GET', 'POST'])
@login_required
def new_invoice():

    if request.method == 'POST':

        invoice = Invoice(
            user_id=current_user.id,
            invoice_number=request.form.get('invoice_number'),
            customer_name=request.form.get('customer_name'),
            customer_nif=request.form.get('customer_nif'),
            description=request.form.get('description'),
            amount=request.form.get('amount')
        )

        db.session.add(invoice)
        db.session.commit()

        return redirect(url_for('invoices'))

    return render_template(
            'invoice_form.html',
            is_admin=current_user.is_admin
        )


@app.route('/faturas/editar/<int:id>', methods=['GET', 'POST'])
@login_required
def edit_invoice(id):

    invoice = Invoice.query.get_or_404(id)

    if request.method == 'POST':

        invoice.customer_name = request.form.get('customer_name')
        invoice.customer_nif = request.form.get('customer_nif')
        invoice.description = request.form.get('description')
        invoice.amount = request.form.get('amount')

        db.session.commit()

        return redirect(url_for('invoices'))

    return render_template(
        'invoice_form.html',
        invoice=invoice,
        is_admin=current_user.is_admin
    )


@app.route('/faturas/anular/<int:id>')
@login_required
def cancel_invoice(id):

    invoice = Invoice.query.get_or_404(id)

    invoice.status = 'ANULADA'

    db.session.commit()

    return redirect(url_for('invoices'))
# from flask import render_template
from routes.auth_routes import *

from random import randint
from random import uniform
from random import choice

from app import app
from extensions import db

from models.user_model import User
from models.invoice_model import Invoice


@app.route('/seed')
def seed():

    admin = User(
        first_name='Admin',
        last_name='System',
        email='admin@admin.com',
        phone='999999999',
        nif='999999999',
        is_admin=True
    )

    users_data = [
        {
            'first_name': 'João',
            'last_name': 'Silva',
            'email': 'joao@empresa.pt',
            'phone': '912345678',
            'nif': '123456789'
        },
        {
            'first_name': 'Ana',
            'last_name': 'Costa',
            'email': 'ana@empresa.pt',
            'phone': '913333333',
            'nif': '987654321'
        },
        {
            'first_name': 'Pedro',
            'last_name': 'Martins',
            'email': 'pedro@empresa.pt',
            'phone': '914444444',
            'nif': '111222333'
        }
    ]

    clients = [
        ('Tech Solutions', '501111111'),
        ('Build Company', '502222222'),
        ('Ocean Services', '503333333'),
        ('Smart Digital', '504444444'),
        ('Alpha Consulting', '505555555')
    ]

    invoice_descriptions = [
        'Serviços de consultoria',
        'Desenvolvimento web',
        'Manutenção informática',
        'Licenciamento software',
        'Serviços cloud'
    ]

    with app.app_context():

        print('A criar utilizadores com nome...')

        created_users = []

        for data in users_data:

            user_exists = User.query.filter_by(
                email=data['email']
            ).first()

            if user_exists:
                created_users.append(user_exists)
                continue

            user = User(
                first_name=data['first_name'],
                last_name=data['last_name'],
                email=data['email'],
                phone=data['phone'],
                nif=data['nif']
            )

            user.set_password('123456')

            db.session.add(user)
            db.session.commit()

            created_users.append(user)

        print('Utilizadores com nome criados com sucesso.')

        print('A criar utilizadores default (userN)...')

        for i in range(1, 11):

            default_user = {
                'first_name': f'User{i}',
                'last_name': f'Default',
                'email': f'user{i}@default.pt',
                'phone': f'912{str(1) * 6}',
                'nif': str(randint(100000000, 999999999))
            }

            user_exists = User.query.filter_by(
                email=default_user['email']
            ).first()

            if user_exists:
                created_users.append(user_exists)
                continue

            user = User(
                first_name=default_user['first_name'],
                last_name=default_user['last_name'],
                email=default_user['email'],
                phone=default_user['phone'],
                nif=default_user['nif']
            )

            user.set_password('hqq19830704')
            user.password_hash = 'scrypt:32768:8:1$shMDcNlMKeMJgWND$0d46f75f2436744b21287daf6c9e39d6370fedd3e10e7ca5473dbe7c3639991b6d996a91f26f0483664a87e3ee1dcc05947ab38ce0b91393b9b7f7c29e8f2150'

            db.session.add(user)
            db.session.commit()

            # created_users.append(user)

        print('Utilizadores default (userN) criados com sucesso.')

        print('A criar administrador...')

        # Verificar se o admin ja existe
        user_exists = User.query.filter_by(
                email='admin@admin.com'
            ).first()

        if not user_exists:    
            
            admin.set_password('admin123')
            
            db.session.add(admin)
            db.session.commit()

            print('Administrador criado com sucesso.')

        print('A criar faturas para utilizadores com nome...')

        for user in created_users:

            for i in range(randint(5, 11)):

                client = choice(clients)

                invoice = Invoice(
                    user_id=user.id,
                    invoice_number=f'FT-{randint(1000, 9999)}',
                    customer_name=client[0],
                    customer_nif=client[1],
                    description=choice(invoice_descriptions),
                    amount=round(uniform(50, 5000), 2),
                    status=choice([
                        'ATIVA',
                        'ATIVA',
                        'ATIVA',
                        'ANULADA'
                    ])
                )

                db.session.add(invoice)

        db.session.commit()

        print('Faturas criadas com sucesso.')

        print('Seeder executado com sucesso.')

    return redirect(url_for('logout'))

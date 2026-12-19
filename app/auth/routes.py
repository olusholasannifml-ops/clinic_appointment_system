
from flask import render_template, redirect, url_for, flash, session
from app.auth import auth_bp
from app import db
from app.models import User, Patient
from app.forms import RegistrationForm, LoginForm
from sqlalchemy.exc import IntegrityError


@auth_bp.route('/register', methods=['GET', 'POST'])
def register():

    form = RegistrationForm()

    if form.validate_on_submit():

        email = form.email.data.strip().lower()

        existing_user = User.query.filter_by(email=email).first()
        existing_patient = Patient.query.filter_by(email=email).first()

        if existing_user or existing_patient:
            flash('Registration successful. Please log in.', 'success')

            return redirect(url_for('auth.login'))

        user = User(
            email=email,
            role='patient'
        )

        user.set_password(form.password.data)

        patient = Patient(
            first_name=form.first_name.data.strip(),
            last_name=form.last_name.data.strip(),
            email=email,
            phone=form.phone.data.strip(),
            user=user
        )

        try:
            db.session.add(user)
            db.session.add(patient)
            db.session.commit()

            flash('Registration successful. Please log in.', 'success')

            return redirect(url_for('main.home'))

        except IntegrityError:
            db.session.rollback()
            flash('Registration failed. Please try again.', 'danger')

    return render_template('register.html', form=form)


@auth_bp.route('/login', methods=['GET', 'POST'])
def login():

    dashboard_endpoints = {
        'patient': 'patient.dashboard',
        'doctor': 'doctor.dashboard',
        'admin': 'admin.dashboard'
    }

    user_id = session.get('user_id')

    if user_id:

        user = db.session.get(User, user_id)

        if user and user.role in dashboard_endpoints:
            return redirect(url_for(dashboard_endpoints[user.role]))

        session.clear()

    form = LoginForm()

    if form.validate_on_submit():

        email = form.email.data.strip().lower()

        user = User.query.filter_by(email=email).first()

        if user and user.check_password(form.password.data):

            if user.role in dashboard_endpoints:

                session.clear()
                session['user_id'] = user.id

                flash('Login successful.', 'success')

                return redirect(url_for(dashboard_endpoints[user.role]))

        flash('Invalid email or password.', 'danger')

    return render_template('login.html', form=form)

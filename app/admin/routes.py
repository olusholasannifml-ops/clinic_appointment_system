from flask import render_template, redirect, url_for, flash
from flask import request, Response, current_app
from functools import wraps
from secrets import compare_digest
from app.admin import admin_bp
from app import db
from app.models import Doctor, Specialty
from app.forms import DoctorForm
from sqlalchemy.exc import IntegrityError
from flask import session, abort
from app.models import User


def admin_required(f):

    @wraps(f)
    def decorated_function(*args, **kwargs):

        auth = request.authorization

        username = current_app.config.get('ADMIN_USERNAME')
        password = current_app.config.get('ADMIN_PASSWORD')

        if (
            auth
            and username
            and password
            and compare_digest(
                (auth.username or '').encode(),
                username.encode()
            )
            and compare_digest(
                (auth.password or '').encode(),
                password.encode()
            )
        ):
            return f(*args, **kwargs)

        return Response(
            'Administrator authentication required.',
            401,
            {'WWW-Authenticate': 'Basic realm="Techsan Clinic Admin"'}
        )

    return decorated_function


@admin_bp.route('/doctors')
@admin_required
def admin_doctors():

    doctors_list = Doctor.query.all()

    return render_template(
        'admin_doctors.html',
        doctors=doctors_list
    )


@admin_bp.route('/doctors/add', methods=['GET', 'POST'])
@admin_required
def add_doctor():

    form = DoctorForm()

    form.specialty_id.choices = [
        (specialty.id, specialty.name)
        for specialty in Specialty.query.order_by(Specialty.name).all()
    ]

    if form.validate_on_submit():

        doctor = Doctor(
            first_name=form.first_name.data,
            last_name=form.last_name.data,
            email=form.email.data,
            phone=form.phone.data,
            specialty_id=form.specialty_id.data,
            licence_number=form.licence_number.data,
            availability=form.availability.data
        )

        try:
            db.session.add(doctor)
            db.session.commit()

            flash('Doctor registered successfully!', 'success')

            return redirect(url_for('admin.admin_doctors'))

        except IntegrityError:
            db.session.rollback()

            flash('Email or licence number already exists.', 'danger')

    return render_template(
        'doctor_form.html',
        form=form,
        title='Add Doctor'
    )


@admin_bp.route('/doctors/edit/<int:doctor_id>', methods=['GET', 'POST'])
@admin_required
def edit_doctor(doctor_id):

    doctor = Doctor.query.get_or_404(doctor_id)

    form = DoctorForm(obj=doctor)

    form.specialty_id.choices = [
        (specialty.id, specialty.name)
        for specialty in Specialty.query.order_by(Specialty.name).all()
    ]

    if form.validate_on_submit():

        doctor.first_name = form.first_name.data
        doctor.last_name = form.last_name.data
        doctor.email = form.email.data
        doctor.phone = form.phone.data
        doctor.specialty_id = form.specialty_id.data
        doctor.licence_number = form.licence_number.data
        doctor.availability = form.availability.data

        try:
            db.session.commit()

            flash('Doctor updated successfully!', 'success')

            return redirect(url_for('admin.admin_doctors'))

        except IntegrityError:
            db.session.rollback()

            flash('Email or licence number already exists.', 'danger')

    return render_template(
        'doctor_form.html',
        form=form,
        title='Edit Doctor'
    )


@admin_bp.route('/doctors/delete/<int:doctor_id>', methods=['POST'])
@admin_required
def delete_doctor(doctor_id):

    doctor = Doctor.query.get_or_404(doctor_id)

    try:
        db.session.delete(doctor)
        db.session.commit()

        flash('Doctor deleted successfully!', 'success')

    except IntegrityError:
        db.session.rollback()

        flash(
            'Doctor cannot be deleted because of related records.',
            'danger'
        )

    return redirect(url_for('admin.admin_doctors'))


@admin_bp.route('/dashboard')
def dashboard():

    user_id = session.get('user_id')

    if not user_id:
        return redirect(url_for('auth.login'))

    user = db.session.get(User, user_id)

    if not user:
        session.clear()
        return redirect(url_for('auth.login'))

    if user.role != 'admin':
        abort(403)

    return 'Welcome to the Techsan Clinic Administrator Dashboard!'
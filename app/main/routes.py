from flask import render_template, request
from app.main import main_bp
from app.models import Doctor, Specialty


@main_bp.route('/')
def home():
    return render_template('home.html')


@main_bp.route('/doctors')
def doctors():

    selected_specialty = request.args.get('specialty_id', type=int)
    search = request.args.get('search', '').strip()

    query = Doctor.query

    if selected_specialty:
        query = query.filter_by(specialty_id=selected_specialty)

    if search:
        query = query.filter(
            (Doctor.first_name.ilike(f'%{search}%')) |
            (Doctor.last_name.ilike(f'%{search}%'))
        )

    doctors_list = query.order_by(Doctor.first_name.asc()).all()

    specialties_list = Specialty.query.order_by(
        Specialty.name.asc()
    ).all()

    return render_template(
        'doctors.html',
        doctors=doctors_list,
        specialties=specialties_list,
        selected_specialty=selected_specialty,
        search=search
    )


@main_bp.route('/specialties')
def specialties():

    specialties_list = Specialty.query.all()

    return render_template(
        'specialties.html',
        specialties=specialties_list
    )


@main_bp.route('/contact', strict_slashes=False)
def contact():
    return render_template('contact.html')
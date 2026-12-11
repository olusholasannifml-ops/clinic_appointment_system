from app import create_app, db
from app.models import Specialty, Doctor

app = create_app()

with app.app_context():

    specialties = [
        Specialty(name='Cardiology', description='Heart and cardiovascular care'),
        Specialty(name='Dermatology', description='Skin, hair and nail care'),
        Specialty(name='Paediatrics', description='Medical care for children'),
        Specialty(name='General Medicine', description='General healthcare and consultations'),
        Specialty(name='Orthopaedics', description='Bone, joint and muscle care')
    ]

    for specialty in specialties:
        existing = Specialty.query.filter_by(name=specialty.name).first()

        if not existing:
            db.session.add(specialty)

    db.session.commit()

    print('Specialties created successfully!')

    cardiology = Specialty.query.filter_by(name='Cardiology').first()
    dermatology = Specialty.query.filter_by(name='Dermatology').first()
    paediatrics = Specialty.query.filter_by(name='Paediatrics').first()
    general_medicine = Specialty.query.filter_by(name='General Medicine').first()
    orthopaedics = Specialty.query.filter_by(name='Orthopaedics').first()

    doctors = [
        Doctor(
            first_name='Adewale',
            last_name='Johnson',
            email='adewale@example.com',
            phone='08000000001',
            specialty=cardiology,
            licence_number='TC001',
            availability=True
        ),
        Doctor(
            first_name='Amaka',
            last_name='Okafor',
            email='amaka@example.com',
            phone='08000000002',
            specialty=paediatrics,
            licence_number='TC002',
            availability=True
        ),
        Doctor(
            first_name='Ibrahim',
            last_name='Musa',
            email='ibrahim@example.com',
            phone='08000000003',
            specialty=dermatology,
            licence_number='TC003',
            availability=True
        ),
        Doctor(
            first_name='Tunde',
            last_name='Adeyemi',
            email='tunde@example.com',
            phone='08000000004',
            specialty=cardiology,
            licence_number='TC004',
            availability=False
        ),
        Doctor(
            first_name='Grace',
            last_name='Eze',
            email='grace@example.com',
            phone='08000000005',
            specialty=general_medicine,
            licence_number='TC005',
            availability=True
        ),
        Doctor(
            first_name='Samuel',
            last_name='Bello',
            email='samuel@example.com',
            phone='08000000006',
            specialty=orthopaedics,
            licence_number='TC006',
            availability=True
        ),
        Doctor(
            first_name='Fatima',
            last_name='Abubakar',
            email='fatima@example.com',
            phone='08000000007',
            specialty=dermatology,
            licence_number='TC007',
            availability=False
        ),
        Doctor(
            first_name='Yetunde',
            last_name='Balogun',
            email='yetunde@example.com',
            phone='08000000008',
            specialty=paediatrics,
            licence_number='TC008',
            availability=True
        )
    ]

    for doctor in doctors:
        existing = Doctor.query.filter_by(email=doctor.email).first()

        if not existing:
            db.session.add(doctor)

    db.session.commit()

    print('Doctors created successfully!')
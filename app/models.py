from datetime import datetime, timezone
from app import db


class Specialty(db.Model):

    __tablename__ = 'specialties'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False, unique=True)
    description = db.Column(db.Text, nullable=True)
    created_at = db.Column(db.DateTime, nullable=False, default=lambda: datetime.now(timezone.utc).replace(tzinfo=None))
    doctors = db.relationship('Doctor', back_populates='specialty')

class Doctor(db.Model):

    __tablename__ = 'doctors'

    id = db.Column(db.Integer, primary_key=True)
    first_name = db.Column(db.String(100), nullable=False)
    last_name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(150), nullable=False, unique=True)
    phone = db.Column(db.String(20), nullable=False)
    specialty_id = db.Column(db.Integer, db.ForeignKey('specialties.id'), nullable=False)
    availability = db.Column(db.Boolean, nullable=False, default=True)
    licence_number = db.Column(db.String(50), nullable=False, unique=True)
    consultation_fee = db.Column(db.Numeric(10, 2), nullable=False, server_default='0.00')
    created_at = db.Column(db.DateTime, nullable=False, default=lambda: datetime.now(timezone.utc).replace(tzinfo=None))
    specialty = db.relationship('Specialty', back_populates='doctors')
    appointments = db.relationship('Appointment', back_populates='doctor')

class Patient(db.Model):

    __tablename__ = 'patients'

    id = db.Column(db.Integer, primary_key=True)

    first_name = db.Column(db.String(100), nullable=False)

    last_name = db.Column(db.String(100), nullable=False)

    email = db.Column(db.String(150), nullable=False, unique=True)

    phone = db.Column(db.String(20), nullable=False)

    created_at = db.Column(
        db.DateTime,
        nullable=False,
        default=lambda: datetime.now(timezone.utc).replace(tzinfo=None))
    appointments = db.relationship('Appointment', back_populates='patient')




class Appointment(db.Model):

    __tablename__ = 'appointments'

    id = db.Column(db.Integer, primary_key=True)

    patient_id = db.Column(
        db.Integer,
        db.ForeignKey('patients.id'),
        nullable=False)

    doctor_id = db.Column(
        db.Integer,
        db.ForeignKey('doctors.id'),
        nullable=False)

    appointment_date = db.Column(db.Date, nullable=False)

    appointment_time = db.Column(db.Time, nullable=False)

    reason = db.Column(db.Text, nullable=False)

    status = db.Column(
        db.Enum(
            'Pending',
            'Accepted',
            'Rejected',
            'Cancelled',
            'Completed'
        ),
        nullable=False,
        default='Pending')

    created_at = db.Column(
        db.DateTime,
        nullable=False,
        default=lambda: datetime.now(timezone.utc).replace(tzinfo=None))
    doctor = db.relationship('Doctor', back_populates='appointments')
    patient = db.relationship('Patient', back_populates='appointments')



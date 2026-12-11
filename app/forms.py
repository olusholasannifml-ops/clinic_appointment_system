from flask_wtf import FlaskForm
from wtforms import StringField, SelectField, BooleanField, SubmitField
from wtforms.validators import DataRequired, Length, Email


class DoctorForm(FlaskForm):

    first_name = StringField('First Name', validators=[
        DataRequired(), Length(max=100)
    ])

    last_name = StringField('Last Name', validators=[
        DataRequired(), Length(max=100)
    ])

    email = StringField('Email Address', validators=[
        DataRequired(), Email(), Length(max=150)
    ])

    phone = StringField('Phone Number', validators=[
        DataRequired(), Length(max=20)
    ])

    specialty_id = SelectField('Specialty', coerce=int, validators=[
        DataRequired()
    ])

    licence_number = StringField('Licence Number', validators=[
        DataRequired(), Length(max=50)
    ])

    availability = BooleanField('Available', default=True)

    submit = SubmitField('Save Doctor')
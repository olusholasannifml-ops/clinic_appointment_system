from flask_wtf import FlaskForm

from wtforms import (StringField, SelectField, BooleanField, SubmitField, PasswordField)
from wtforms.validators import (DataRequired, Length, Email, EqualTo)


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


class RegistrationForm(FlaskForm):

    first_name = StringField(
        'First Name',
        validators=[DataRequired(), Length(max=100)]
    )

    last_name = StringField(
        'Last Name',
        validators=[DataRequired(), Length(max=100)]
    )

    email = StringField(
        'Email Address',
        validators=[DataRequired(), Email(), Length(max=150)]
    )

    phone = StringField(
        'Phone Number',
        validators=[DataRequired(), Length(max=20)]
    )

    password = PasswordField(
        'Password',
        validators=[DataRequired(), Length(min=8, max=128)]
    )

    confirm_password = PasswordField(
        'Confirm Password',
        validators=[
            DataRequired(),
            EqualTo('password', message='Passwords must match.')
        ]
    )

    submit = SubmitField('Register')


class LoginForm(FlaskForm):

    email = StringField(
        'Email Address',
        validators=[DataRequired(), Email(), Length(max=150)]
    )

    password = PasswordField(
        'Password',
        validators=[DataRequired(), Length(max=128)]
    )

    submit = SubmitField('Login')

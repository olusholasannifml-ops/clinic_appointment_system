from flask import session, redirect, url_for, abort
from app.patient import patient_bp
from app.models import User
from app import db


@patient_bp.route('/dashboard')
def dashboard():

    user_id = session.get('user_id')

    if not user_id:
        return redirect(url_for('auth.login'))

    user = db.session.get(User, user_id)

    if not user:
        session.clear()
        return redirect(url_for('auth.login'))

    if user.role != 'patient':
        abort(403)

    return 'Welcome to the Techsan Clinic Patient Dashboard!'
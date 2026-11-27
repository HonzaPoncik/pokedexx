from flask import render_template, request, redirect, url_for, session
from . import auth_bp
from .auth_service import AuthService
from .data_uzivatele import uzivatele

auth = AuthService(uzivatele)

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    chyba = None

    if request.method == 'POST':
        email = request.form.get("username", "")
        password = request.form.get("password", "")

        uzivatel = auth.prihlas(email, password)

        if uzivatel is not None:
            session.clear()
            session["uzivatel_id"] = uzivatel.id
            session["uzivatel_jmeno"] = uzivatel.jmeno
            session["uzivatel_role"] = uzivatel.role

            return redirect(url_for('index'))
        chyba = "Nesprávný e-mail nebo heslo"

    return render_template('auth/login.html', chyba=chyba)
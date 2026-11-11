from flask import render_template
from . import auth_bp
from data_uzivatele import uzivatele
from auth_service import AuthService

auth = AuthService(uzivatele)
@auth_bp.route('/login',methods = ['GET','POST'])
def login():
def login():
    return render_template('login.html')
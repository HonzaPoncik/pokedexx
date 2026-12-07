from pathlib import Path
from flask import current_app,

def init_db():
    db.create_all()
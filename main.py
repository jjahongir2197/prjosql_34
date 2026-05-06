from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import CheckConstraint

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///constraint.db'
db = SQLAlchemy(app)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100), unique=True)
    age = db.Column(db.Integer)

    __table_args__ = (
        CheckConstraint('age >= 18', name='age_check'),
    )

with app.app_context():
    db.create_all()

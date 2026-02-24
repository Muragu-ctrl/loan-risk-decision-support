from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from flask_bcrypt import Bcrypt
import re
from datetime import datetime

db = SQLAlchemy()
bcrypt = Bcrypt()

class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(128), nullable=False)
    
    # Relationship: Connects the User to their specific predictions
    # backref='officer' allows us to call prediction.officer.username
    predictions = db.relationship('LoanPrediction', backref='officer', lazy=True)

    def set_password(self, password):
        # Password Requirements:
        if len(password) < 8:
            raise ValueError("Password must be at least 8 characters long.")
        if not re.search(r"[A-Z]", password):
            raise ValueError("Password must contain at least one uppercase letter.")
        if not re.search(r"[0-9]", password):
            raise ValueError("Password must contain at least one number.")
            
        self.password_hash = bcrypt.generate_password_hash(password).decode('utf-8')

    def check_password(self, password):
        return bcrypt.check_password_hash(self.password_hash, password)

class LoanPrediction(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    # Foreign Key: Links this prediction to a specific User ID
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    
    # Data points stored for Analytics
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)
    income = db.Column(db.Float, nullable=False)
    loan_amount = db.Column(db.Float, nullable=False)
    credit_score = db.Column(db.Integer, nullable=False)
    
    # ML Results
    risk_score = db.Column(db.Float, nullable=False)  
    risk_label = db.Column(db.String(100), nullable=False) 
    prediction_binary = db.Column(db.Integer, nullable=False) 
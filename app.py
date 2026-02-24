import os
import joblib
import numpy as np
import pandas as pd
from flask import Flask, render_template, request, redirect, url_for, flash
from flask_login import LoginManager, login_user, logout_user, login_required, current_user

# Internal Imports 
from config import Config
from models.user import db, User, bcrypt, LoanPrediction 

# --- APP INITIALIZATION ---
app = Flask(__name__)
app.config.from_object(Config)

# Ensure the data folder exists for the DB via Config method
Config.init_app(app)

# Initialize Plugins
db.init_app(app)
bcrypt.init_app(app)

login_manager = LoginManager(app)
login_manager.login_view = 'login'
login_manager.login_message_category = 'info'

# Load ML Pipeline
pipeline = joblib.load("loan_default_pipeline.joblib")
X_columns = pipeline.feature_names_in_ 

# AUTHENTICATION HELPERS 
@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

def predict_example(input_dict):
    
    row = pd.DataFrame([input_dict])

    # Align columns with training structure
    for c in X_columns:
        if c not in row.columns:
            row[c] = np.nan
    row = row[X_columns]

    prob = pipeline.predict_proba(row)[0][1]
    pred = pipeline.predict(row)[0]

    if prob >= 0.60:
        label = "Very likely to default — exercise strong caution ⚠️"
    elif prob >= 0.30:
        label = "Likely to default — elevated risk"
    elif prob >= 0.15:
        label = "Moderate risk of default"
    else:
        label = "Unlikely to default — low risk ✅"

    return {
        "prediction_binary": int(pred),
        "probability_of_default": round(float(prob), 4),
        "creative_label": label
    }


@app.route("/login", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('home'))
        
    if request.method == "POST":
        username = request.form.get('username')
        password = request.form.get('password')
        remember = True if request.form.get('remember_me') else False
        
        user = User.query.filter_by(username=username).first()
        
        if user and user.check_password(password):
            login_user(user, remember=remember)
            next_page = request.args.get('next')
            return redirect(next_page) if next_page else redirect(url_for('home'))
        else:
            flash('Login Unsuccessful. Please check username and password.', 'danger')
            
    return render_template("login.html")

@app.route("/logout")
@login_required
def logout():
    logout_user()
    return redirect(url_for('login'))

@app.route("/")
@login_required
def home():
    return render_template("index.html")

@app.route("/predict", methods=["GET", "POST"])
@login_required
def predict():
    if request.method == "GET":
        return render_template("predict.html")
    
    try:
        # Capture Data
        input_data = {
            "Income": float(request.form["Income"]),
            "LoanAmount": float(request.form["LoanAmount"]),
            "CreditScore": float(request.form["CreditScore"]),
            "MonthsEmployed": float(request.form["MonthsEmployed"]),
            "NumCreditLines": float(request.form["NumCreditLines"]),
            "InterestRate": float(request.form["InterestRate"]),
            "LoanTerm": float(request.form["LoanTerm"]),
            "DTIRatio": float(request.form["DTIRatio"]),
            "Education": request.form["Education"],
            "EmploymentType": request.form["EmploymentType"],
            "MaritalStatus": request.form["MaritalStatus"],
            "HasMortgage": request.form["HasMortgage"],
            "HasDependents": request.form["HasDependents"],
            "LoanPurpose": request.form["LoanPurpose"],
            "HasCoSigner": request.form["HasCoSigner"]
        }

        # Run Prediction
        result = predict_example(input_data)

        # --- SAVE TO ANALYTICS ---
        new_prediction = LoanPrediction(
            user_id=current_user.id,
            income=input_data["Income"],
            loan_amount=input_data["LoanAmount"],
            credit_score=int(input_data["CreditScore"]),
            risk_score=result["probability_of_default"],
            risk_label=result["creative_label"],
            prediction_binary=result["prediction_binary"]
        )
        db.session.add(new_prediction)
        db.session.commit()

        return render_template(
            "predict.html",
            risk_label=result["creative_label"],
            prediction_binary=result["prediction_binary"],
            probability=result["probability_of_default"]
        )

    except Exception as e:
        return render_template("predict.html", risk_label=f"Error: {str(e)}")

@app.route("/analytics")
@login_required
def analytics():
    """ Fetches all historical checks for management overview """
    history = LoanPrediction.query.order_by(LoanPrediction.timestamp.desc()).all()
    
    # Calculate simple stats for dashboard cards
    total_checks = len(history)
    high_risk_count = sum(1 for p in history if p.risk_score >= 0.60)
    avg_loan = sum(p.loan_amount for p in history) / total_checks if total_checks > 0 else 0

    return render_template(
        "analytics.html", 
        predictions=history, 
        total=total_checks, 
        high_risk_count=high_risk_count,
        avg_loan=round(avg_loan, 2)
    )

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)
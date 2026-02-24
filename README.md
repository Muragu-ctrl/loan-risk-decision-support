🏦 Loan Default Predictor

Predictive Analytics Meets Financial Security

Loan Default Predictor is a full-stack Flask application that connects machine learning with real-world financial decision-making. It analyzes key applicant information—such as credit score, debt-to-income ratio, and employment history—to generate a risk probability score that helps lenders make smarter, data-driven decisions.

Rather than producing raw technical outputs, the system converts predictions into clear, human-readable risk warnings, making results easy to understand for non-technical users.

🚀 Key Features
🔍 Smart Risk Engine

Powered by a trained Scikit-learn pipeline, the system predicts the likelihood of loan default using 15 different financial and personal attributes.

🧠 Creative Risk Labeling

Instead of displaying simple binary values (0 or 1), predictions are translated into meaningful messages such as:

“Very likely to default — exercise strong caution ⚠️”

🔐 User Management & Security

Includes a complete authentication system with:

Password hashing using Bcrypt

Secure session handling with Flask-Login

📊 Analytics Dashboard

A centralized dashboard tracks:

Total predictions made

High-risk loan cases

Average loan amounts
All metrics are updated dynamically as new predictions are added.

🛡️ Safe Configuration

Sensitive settings such as secret keys are stored in a .env file, keeping them out of version control and aligned with best security practices.

🛠️ Tech Stack

Backend: Python, Flask
Database: SQLAlchemy with SQLite
Machine Learning: Pandas, NumPy, Scikit-learn, Joblib
Frontend: HTML templates with Flask templating logic

💻 Getting Started
1. Clone the Repository
git clone <your-repo-link>
cd FINALPROJCT
2. Set Up a Virtual Environment

Using a virtual environment is recommended:

python -m venv venv

Activate it:

Windows

.\venv\Scripts\activate

Mac/Linux

source venv/bin/activate
3. Install Dependencies
pip install -r requirements.txt
4. Configure Environment Variables

Create a .env file in the project root:

SECRET_KEY=your_super_secret_string_here
REMEMBER_COOKIE_SECURE=False

This ensures your application secrets remain secure and are not pushed to GitHub.

5. Run the Application
python app.py

Open your browser and navigate to:
http://127.0.0.1:5000

📊 Data Model

The prediction engine evaluates applicants using the following categories:

Financial Data

Income

Loan Amount

Interest Rate

Debt-to-Income (DTI) Ratio

Credit History

Credit Score

Number of Credit Lines

Personal Information

Employment Type

Education Level

Marital Status

⚠️ Security Notice

This application is currently configured for local development.

When deploying to production:

Set REMEMBER_COOKIE_SECURE=True in your .env file

Use a production-grade WSGI server such as Gunicorn

Ensure HTTPS is enabled
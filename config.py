import os
from datetime import timedelta

class Config:
    # 1. Essential Security
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'financial-dev-secret-key-12345'
    
    # 2. Database Configuration
    BASE_DIR = os.path.abspath(os.path.dirname(__file__))
    # This points to FINALPROJCT/data/database.db
    SQLALCHEMY_DATABASE_URI = 'sqlite:///' + os.path.join(BASE_DIR, 'data', 'database.db')
    SQLALCHEMY_TRACK_MODIFICATIONS = False

   
    REMEMBER_COOKIE_DURATION = timedelta(seconds=2592000)  # 30 days in seconds
    
    # Set to False so it works on local http://127.0.0.1
    REMEMBER_COOKIE_SECURE = False  
    REMEMBER_COOKIE_HTTPONLY = True # Still prevents JS access (Professional standard)
    
    # 4. Folder protection
    @staticmethod
    def init_app(app):
        data_path = os.path.join(os.path.abspath(os.path.dirname(__file__)), 'data')
        if not os.path.exists(data_path):
            os.makedirs(data_path)
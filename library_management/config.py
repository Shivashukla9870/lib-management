import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

class Config:
    SECRET_KEY = "a8sdf7as9df87a9sdf87a9sdf87a9sd"  # Use a random secret
    SQLALCHEMY_DATABASE_URI = f"sqlite:///{os.path.join(BASE_DIR, 'instance', 'library.db')}"
    SQLALCHEMY_TRACK_MODIFICATIONS = False

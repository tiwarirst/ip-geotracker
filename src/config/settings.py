"""
Configuration settings for the application.
"""

class Config:
    DEBUG = True
    SECRET_KEY = 'your-secret-key-here'  # Change this in production
    
class ProductionConfig(Config):
    DEBUG = False
    
class DevelopmentConfig(Config):
    DEBUG = True
    
class TestingConfig(Config):
    TESTING = True

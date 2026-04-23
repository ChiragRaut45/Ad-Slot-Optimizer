import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    """Base configuration"""
    MONGO_URI = os.getenv('MONGO_URI', 'mongodb://localhost:27017/ad_scheduler')
    SECRET_KEY = os.getenv('SECRET_KEY', 'ad-slot-optimizer-dashboard-v2-secure-key-2024')
    UPLOAD_FOLDER = 'static/uploads'
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB max file size
    
    # Slot configuration
    NUM_SLOTS = 10
    SLOT_WEIGHTS = {i: (10 - i) / 10 for i in range(10)}  # Higher weight for earlier slots

    
class DevelopmentConfig(Config):
    """Development configuration"""
    DEBUG = True
    
class ProductionConfig(Config):
    """Production configuration"""
    DEBUG = False

config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'default': DevelopmentConfig
}

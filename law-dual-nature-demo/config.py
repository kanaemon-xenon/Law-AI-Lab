import os
class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'your-secret-key'
    BOOSTRAP_SERVE_LOCAL = True
class DevelopementConfig(Config):
    DEBUG = True
class ProductionConfig(Config):
    DEBUG = False
config = {
    'development': DevelopementConfig,
    'production': ProductionConfig,
    'default': DevelopementConfig
}

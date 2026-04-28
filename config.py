"""
Configuration de l'application Flask sécurisée.
Implémente les meilleures pratiques de sécurité pour DevSecOps.
"""

import os
from datetime import timedelta

class Config:
    """Configuration de base."""
    
    # Secret key pour sessions et CSRF (doit être fort en production)
    # En production, charger depuis variable d'environnement
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-production'
    
    # Base de données SQLite
    SQLALCHEMY_DATABASE_URI = 'sqlite:///notes_secure.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # Sessions sécurisées
    PERMANENT_SESSION_LIFETIME = timedelta(hours=1)
    SESSION_COOKIE_SECURE = False  # True en production avec HTTPS
    SESSION_COOKIE_HTTPONLY = True  # Empêche accès via JavaScript
    SESSION_COOKIE_SAMESITE = 'Lax'  # Protection CSRF
    
    # Désactiver cache sensible
    SEND_FILE_MAX_AGE_DEFAULT = 0
    
    # Jinja2 Configuration
    TEMPLATES_AUTO_RELOAD = True
    
    # WTForms Configuration
    WTF_CSRF_ENABLED = True
    WTF_CSRF_TIME_LIMIT = None  # Sans limite de temps pour la session
    WTF_CSRF_SSL_STRICT = False  # Mettre à True en production HTTPS
    
    # Upload de fichiers
    MAX_CONTENT_LENGTH = 10 * 1024 * 1024  # 10 MB limite de taille
    
    # Limites de validation
    MAX_USERNAME_LENGTH = 50
    MIN_USERNAME_LENGTH = 3
    MAX_EMAIL_LENGTH = 120
    MIN_PASSWORD_LENGTH = 8
    MAX_NOTE_TITLE_LENGTH = 200
    MAX_NOTE_CONTENT_LENGTH = 5000


class DevelopmentConfig(Config):
    """Configuration de développement."""
    DEBUG = True
    TESTING = False


class ProductionConfig(Config):
    """Configuration de production."""
    DEBUG = False
    TESTING = False
    # En production : 
    # SESSION_COOKIE_SECURE = True
    # WTF_CSRF_SSL_STRICT = True


class TestingConfig(Config):
    """Configuration de test."""
    DEBUG = True
    TESTING = True
    SQLALCHEMY_DATABASE_URI = 'sqlite:///:memory:'
    WTF_CSRF_ENABLED = False


# Sélectionner config selon environnement
config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'testing': TestingConfig,
    'default': DevelopmentConfig
}

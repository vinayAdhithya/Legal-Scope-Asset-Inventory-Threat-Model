"""
config.py — Application configuration for the Cybersecurity Training Lab Dashboard.
All network binding is restricted to 127.0.0.1 (localhost only).
"""

import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))


class Config:
    """Base configuration."""
    SECRET_KEY = os.environ.get("SECRET_KEY", "cyberlab-local-training-key-2024-do-not-use-in-production")
    SQLALCHEMY_DATABASE_URI = f"sqlite:///{os.path.join(BASE_DIR, 'database', 'cybersec_lab.db')}"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    DEBUG = False
    TESTING = False
    # Strictly localhost — never expose to external network
    HOST = "127.0.0.1"
    PORT = 5000
    # Lab metadata
    LAB_NAME = "CyberSec Training Lab"
    LAB_VERSION = "1.0.0"
    LAB_ENVIRONMENT = "LOCAL TRAINING ONLY"
    DISCLAIMER = (
        "This application is an intentionally vulnerable cybersecurity training environment. "
        "It is designed for educational use ONLY on localhost. "
        "Do NOT deploy on public networks. All data is synthetic and fictional."
    )


class DevelopmentConfig(Config):
    DEBUG = True


class TestingConfig(Config):
    TESTING = True
    SQLALCHEMY_DATABASE_URI = "sqlite:///:memory:"
    WTF_CSRF_ENABLED = False


config_map = {
    "development": DevelopmentConfig,
    "testing": TestingConfig,
    "default": DevelopmentConfig,
}

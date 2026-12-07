"""
app.py — Flask application factory for the CyberSec Training Lab Dashboard.

IMPORTANT: This application binds EXCLUSIVELY to 127.0.0.1 (localhost).
It is an intentionally vulnerable training environment — DO NOT deploy on
public networks or production systems.
"""

import os
from flask import Flask
from config import config_map
from models import db


def create_app(config_name: str = "default") -> Flask:
    """Application factory."""
    app = Flask(__name__, template_folder="templates", static_folder="static")
    app.config.from_object(config_map[config_name])

    # Jinja test filters
    app.jinja_env.tests["contains"] = lambda val, item: (str(item) in str(val)) if val is not None else False

    # Ensure the database directory exists
    db_dir = os.path.join(os.path.dirname(__file__), "database")
    os.makedirs(db_dir, exist_ok=True)

    # Initialise extensions
    db.init_app(app)

    # Register blueprints
    from routes.dashboard import dashboard_bp
    from routes.assets import assets_bp
    from routes.threats import threats_bp
    from routes.rules import rules_bp
    from routes.tests import tests_bp
    from routes.evidence import evidence_bp
    from routes.reports import reports_bp
    from routes.vuln_lab import vuln_lab_bp

    app.register_blueprint(dashboard_bp)
    app.register_blueprint(assets_bp, url_prefix="/assets")
    app.register_blueprint(threats_bp, url_prefix="/threats")
    app.register_blueprint(rules_bp, url_prefix="/rules")
    app.register_blueprint(tests_bp, url_prefix="/tests")
    app.register_blueprint(evidence_bp, url_prefix="/evidence")
    app.register_blueprint(reports_bp, url_prefix="/reports")
    app.register_blueprint(vuln_lab_bp, url_prefix="/vuln-lab")

    # Create tables (no-op if they exist)
    with app.app_context():
        db.create_all()

    return app


if __name__ == "__main__":
    env = os.environ.get("FLASK_ENV", "development")
    application = create_app(env)

    print("=" * 65)
    print("  CyberSec Training Lab Dashboard")
    print("  Environment : LOCAL TRAINING ONLY")
    print("  Binding     : http://127.0.0.1:5000")
    print("  WARNING     : Intentionally vulnerable — localhost only")
    print("=" * 65)

    # Auto-seed the database on first launch
    with application.app_context():
        from models.asset import Asset
        if Asset.query.count() == 0:
            from database.init_db import seed_database
            seed_database(application)

    application.run(host="127.0.0.1", port=5000, debug=True)

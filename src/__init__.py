from flask import Flask
from .routes import routes
from .database import db
import os

def create_app():
    app = Flask(__name__)
    pg_uri = os.environ.get('DATABASE_URL') or 'postgresql://resume_ai_vpnk_user:c5l3eADxjYrcIUyhw8t3seetjmDssDci@dpg-cut0cnggph6c73au868g-a.singapore-postgres.render.com/resume_ai_vpnk'

    # Helper to check if remote PostgreSQL is reachable
    def is_postgres_reachable(uri):
        if not uri.startswith('postgresql'):
            return False
        try:
            import psycopg2
            # Use a short timeout of 3 seconds to avoid blocking startup
            conn = psycopg2.connect(uri, connect_timeout=3)
            conn.close()
            return True
        except Exception:
            return False

    if is_postgres_reachable(pg_uri):
        app.config['SQLALCHEMY_DATABASE_URI'] = pg_uri
    else:
        print("Remote PostgreSQL is unreachable. Falling back to local SQLite (sqlite:///resume_ai.db)...")
        app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///resume_ai.db'

    app.config['SECRET_KEY'] = 'c5l3eADxjYrcIUyhw8t3seetjmDssDci'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    db.init_app(app)

    app.register_blueprint(routes)

    return app
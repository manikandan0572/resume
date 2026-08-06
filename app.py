from flask import Flask
from src.database import db
from src.routes import routes
import os

app = Flask(__name__)

pg_uri = os.environ.get('DATABASE_URL')     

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

app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY")
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)
app.register_blueprint(routes)

with app.app_context():
    db.create_all()

if __name__ == '__main__':
    app.run(debug=True)

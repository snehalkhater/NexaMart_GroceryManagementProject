
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_login import LoginManager
from flask_bcrypt import Bcrypt
from sqlalchemy import text
from app.models import User 

@login_manager.user_loader
def load_user(user_id):
    return db.session.get(User, int(user_id))
# Initialize extensions
db = SQLAlchemy()
migrate = Migrate()
login_manager = LoginManager()
bcrypt = Bcrypt()


def create_app():

    app = Flask(__name__)

    # Load configuration
    app.config.from_object("config.Config")

    # Initialize extensions
    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)
    bcrypt.init_app(app)

    login_manager.login_view = "auth.login"

    # Home page
    @app.route("/")
    def home():
        return "Welcome to NexaMart!"

    # Test MySQL connection
    @app.route("/test-db")
    def test_db():

        try:
            with db.engine.connect() as connection:
                connection.execute(text("SELECT 1"))

            return "NexaMart MySQL Database Connected Successfully!"

        except Exception as e:
            return f"Database Connection Failed: {e}", 500

    return app

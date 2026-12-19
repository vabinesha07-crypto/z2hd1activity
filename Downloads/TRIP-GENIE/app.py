from flask import Flask, render_template
from config import Config
from database.db import init_db
from routes.trip_routes import trip_bp
from routes.chat_routes import chat_bp


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # Activate Flask application context
    with app.app_context():
        init_db()

    app.register_blueprint(trip_bp)
    app.register_blueprint(chat_bp)

    @app.route("/")
    def home():
        return render_template("index.html")

    return app


app = create_app()

if __name__ == "__main__":
    app.run(debug=True)
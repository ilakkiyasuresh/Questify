from flask import Flask
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
from config import Config  # import Config

db = SQLAlchemy()

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)  # use Config from config.py

    db.init_app(app)
    CORS(app)

    # Import routes after db initialization
    from routes import api
    app.register_blueprint(api, url_prefix='/api')

    @app.route('/')
    def home():
        return {"message": "Questify API running"}

    return app

if __name__ == "__main__":
    app = create_app()
    with app.app_context():
        db.create_all()  # creates tables if they don't exist
    app.run(debug=True)





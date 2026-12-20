from flask import Flask
from flask_mongoengine import MongoEngine
from flask_pymongo import PyMongo
from flask_mail import Mail
from flask_socketio import SocketIO
from mongoengine import connect
from extension import socketio
db = MongoEngine()
mail = Mail()
def create_app():
    app = Flask(__name__)
    app.secret_key = "ad2e7948de1fe6128ab21b291b8f7d8d"

    # MongoDB Connection
    app.config["MONGODB_SETTINGS"] = {
        "db": "ride",
        "host": "localhost",
        "port": 27017
    }
    #connect(db="ride", host="localhost", port=27017)

    db.init_app(app)
 # Mail configuration
    app.config['MAIL_SERVER'] = 'smtp.gmail.com'
    app.config['MAIL_PORT'] = 587
    app.config['MAIL_USE_TLS'] = True
    app.config['MAIL_USERNAME'] = 'your_email@gmail.com'
    app.config['MAIL_PASSWORD'] = 'your_app_password'  # generate app password in Gmail

    mail.init_app(app)


    import razorpay

    # RAZORPAY_KEY_ID = "your_razorpay_key_id"
    # RAZORPAY_KEY_SECRET = "your_razorpay_key_secret"

    # razorpay_client = razorpay.Client(auth=(RAZORPAY_KEY_ID, RAZORPAY_KEY_SECRET))

# SocketIO setup
    #socketio = SocketIO(app, cors_allowed_origins="*", async_mode='eventlet')
    socketio.init_app(app)

    # Import blueprints AFTER db is initialized
    from core.route import website_bp
    from passenger.route import passenger_bp   # 👈 fixed
    from driver.route import driver_bp
    app.register_blueprint(website_bp)
    app.register_blueprint(passenger_bp)
    app.register_blueprint(driver_bp)
    return app

if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)

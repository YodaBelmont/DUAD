from flask import Flask
from api.user_api import user_bp
from api.fruit_api import fruit_bp

app = Flask(__name__)

app.register_blueprint(user_bp)
app.register_blueprint(fruit_bp)

if __name__ == "__main__":
    app.run(debug=True)
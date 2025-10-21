from flask import Flask
from api.routes import api_bp

app = Flask(__name__)

# Register blueprint with all routes
app.register_blueprint(api_bp)


if __name__ == '__main__':
    app.run(port=9000, debug=True)

from flask import Flask

from config import Config

from routes.recommendation_routes import (
    recommendation_bp
)

from routes.analytics_routes import (
    analytics_bp
)

from routes.upload_routes import (
    upload_bp
)

app = Flask(__name__)

app.config.from_object(Config)

app.register_blueprint(
    recommendation_bp
)

app.register_blueprint(
    analytics_bp
)

app.register_blueprint(
    upload_bp
)


if __name__ == '__main__':

    app.run(debug=True)
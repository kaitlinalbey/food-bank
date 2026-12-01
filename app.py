import os

from flask import Flask, jsonify
from werkzeug.exceptions import HTTPException

import db
from errors import APIError


def create_app(db_path=None):
    app = Flask(__name__)
    if db_path is None:
        db_path = os.environ.get("FOOD_BANK_DB_PATH") or db.DEFAULT_DB
    app.config["DB_PATH"] = str(db_path)

    db.init_app(app)

    if os.environ.get("FOOD_BANK_DEMO_MODE", "").strip().lower() in ("1", "true", "yes", "on"):
        from seed import seed
        seed(db_path)

    from api.auth_routes import bp as auth_bp
    from api.exchange_routes import bp as exchanges_bp
    from api.inventory_routes import bp as inventory_bp
    from api.notification_routes import bp as notifications_bp

    for bp in (auth_bp, inventory_bp, exchanges_bp, notifications_bp):
        app.register_blueprint(bp)

    @app.errorhandler(APIError)
    def handle_api_error(e):
        return jsonify(error=str(e)), e.status

    @app.errorhandler(HTTPException)
    def handle_http_error(e):
        return jsonify(error=e.description), e.code

    @app.errorhandler(Exception)
    def handle_unexpected(e):
        app.logger.exception("Unhandled error")
        return jsonify(error="internal server error"), 500

    return app
from flask import Flask, jsonify, send_from_directory
from dotenv import load_dotenv
import os
from datetime import datetime

from extensions import db, cors

# Load environment variables
load_dotenv()


def create_app():
    app = Flask(__name__, static_folder='.', static_url_path='')
    app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL', 'sqlite:///hungry.db')
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024

    # Initialize extensions
    db.init_app(app)
    cors.init_app(app)

    with app.app_context():
        # Import models to register them with SQLAlchemy
        import models  # noqa: F401

        # Import and register blueprints
        from route import bp as auth_bp
        from menuroutes import bp as menu_bp
        from cartroutes import bp as cart_bp
        from orderroutes import bp as order_bp
        from paymentroutes import bp as payment_bp

        app.register_blueprint(auth_bp)
        app.register_blueprint(menu_bp)
        app.register_blueprint(cart_bp)
        app.register_blueprint(order_bp)
        app.register_blueprint(payment_bp)

        # Create all tables
        db.create_all()

        # Seed menu items if empty
        from models import MenuItem
        if not MenuItem.query.first():
            from seed import seed_menu_items
            seed_menu_items(db)

    # Serve HTML pages
    @app.route('/')
    def index():
        return send_from_directory('.', 'index.html')

    @app.route('/dashboard')
    def dashboard_page():
        return send_from_directory('.', 'dashboard.html')

    @app.route('/cart')
    def cart_page():
        return send_from_directory('.', 'cart.html')

    @app.route('/checkout')
    def checkout_page():
        return send_from_directory('.', 'checkout.html')

    # Health check
    @app.route('/api/health', methods=['GET'])
    def health():
        return jsonify({
            'status': 'OK',
            'message': '🍔 HUNGRY Server is running',
            'timestamp': datetime.now().isoformat()
        }), 200

    # Error handlers
    @app.errorhandler(404)
    def not_found(error):
        return jsonify({'success': False, 'message': 'Resource not found'}), 404

    @app.errorhandler(500)
    def internal_error(error):
        db.session.rollback()
        return jsonify({'success': False, 'message': 'Internal server error'}), 500

    return app


app = create_app()

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)

from flask import Flask, jsonify


def create_app():
    app = Flask(__name__)

    @app.route('/')
    def index():
        return jsonify(message='Hello, World!')

    @app.route('/health')
    def health():
        return jsonify(status='ok')

    return app


app = create_app()


if __name__ == '__main__':
    # Local development server
    app.run(host='0.0.0.0', port=5000, debug=True)

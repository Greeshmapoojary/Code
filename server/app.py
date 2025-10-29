from flask import Flask, jsonify, render_template


def create_app():
    app = Flask(__name__, template_folder='templates', static_folder='static')

    @app.route('/api/hello')
    def hello():
        """Return a small JSON payload for API clients."""
        return jsonify(message='Hello from Flask')

    @app.route('/')
    def index():
        """Render a simple page that fetches the API and displays the message."""
        return render_template('index.html', message='Hello from Flask')

    return app


if __name__ == '__main__':
    app = create_app()
    # For development only. In production, use a WSGI server (gunicorn/uWSGI).
    app.run(host='0.0.0.0', port=5000, debug=True)

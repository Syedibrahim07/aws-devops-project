from flask import Flask, jsonify, Response
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST

app = Flask(__name__)

# Prometheus is Metrics
REQUEST_COUNT = Counter(
    'flask_http_requests_total',
    'Total number of HTTP requests'
)

@app.before_request
def count_requests():
    REQUEST_COUNT.inc()


# Home Route
@app.route('/')
def home():
    return jsonify({
        "message": "Flask DevOps CI/CD Application",
        "status": "Running",
        "version": "1.0"
    })


# Health Check
@app.route('/health')
def health():
    return jsonify({
        "status": "healthy"
    }), 200


# Webhook Test
@app.route('/webhook-test')
def webhook_test():
    return jsonify({
        "message": "GitHub Webhook Working!",
        "status": "success"
    })


# Prometheus is Metrics
@app.route('/metrics')
def metrics():
    return Response(
        generate_latest(),
        mimetype=CONTENT_TYPE_LATEST
    )


# Application Entry Point
if __name__ == '__main__':
    app.run(
        host='0.0.0.0',
        port=5000,
        debug=False
    )

from flask import Flask
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST

app = Flask(__name__)
VISITS = Counter('app_visits_total', 'Total des visites')

@app.route("/")
def home():
    VISITS.inc()
    return "Hello DevOps — CI/CD Jenkins sur EC2 + Monitoring Prom/Grafana"

@app.route("/metrics")
def metrics():
    return generate_latest(), 200, {'Content-Type': CONTENT_TYPE_LATEST}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)


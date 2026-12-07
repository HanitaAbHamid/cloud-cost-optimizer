import os
from flask import Flask, jsonify, render_template_string

app = Flask(__name__)

CLOUD_SERVERS = [
    {"name": "production-db-01", "env": "Prod", "status": "running"},
    {"name": "development-web-app", "env": "Dev", "status": "running"},
    {"name": "testing-api-service", "env": "Test", "status": "running"},
    {"name": "staging-analytics", "env": "Staging", "status": "stopped"},
    {"name": "dev-sandbox-hanita", "env": "Dev", "status": "running"},
]

def run_cost_audit():
    results = []
    servers_to_stop = 0
    for server in CLOUD_SERVERS:
        if server["env"] in ("Dev", "Test") and server["status"] == "running":
            servers_to_stop += 1
            results.append({
                **server,
                "action": "ALERT - Flagged to STOP (after hours)",
                "flagged": True
            })
        else:
            results.append({
                **server,
                "action": "SAFE - No modifications needed",
                "flagged": False
            })
    return {
        "results": results,
        "servers_to_stop": servers_to_stop,
        "daily_savings_sgd": servers_to_stop * 10
    }

HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>Cloud Cost Optimizer</title>
    <style>
        body { font-family: Arial, sans-serif; background: #0f172a; color: #f8fafc; padding: 40px; }
        .container { max-width: 720px; margin: auto; background: #1e293b; padding: 28px; border-radius: 12px; }
        table { width: 100%; border-collapse: collapse; margin-top: 16px; }
        th, td { padding: 10px; border-bottom: 1px solid #334155; text-align: left; }
        .alert { color: #f87171; font-weight: bold; }
        .safe { color: #34d399; }
        .summary { margin-top: 20px; padding: 16px; background: #0f172a; border-radius: 8px; }
    </style>
</head>
<body>
    <div class="container">
        <h2>Cloud Environment Cost Audit</h2>
        <table>
            <tr><th>Server Name</th><th>Env</th><th>Status</th><th>Audit Action</th></tr>
            {% for s in audit.results %}
            <tr>
                <td>{{ s.name }}</td>
                <td>{{ s.env }}</td>
                <td>{{ s.status }}</td>
                <td class="{{ 'alert' if s.flagged else 'safe' }}">{{ s.action }}</td>
            </tr>
            {% endfor %}
        </table>
        <div class="summary">
            <p><strong>Total servers flagged for stopping:</strong> {{ audit.servers_to_stop }}</p>
            <p><strong>Estimated daily cost savings:</strong> ${{ audit.daily_savings_sgd }} SGD</p>
        </div>
    </div>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML_TEMPLATE, audit=run_cost_audit())

@app.route("/health")
def health():
    return jsonify({"status": "ok", "servers_flagged": run_cost_audit()["servers_to_stop"]}), 200

if __name__ == "__main__":
    port = int(os.getenv("PORT", 8080))
    app.run(host="0.0.0.0", port=port)
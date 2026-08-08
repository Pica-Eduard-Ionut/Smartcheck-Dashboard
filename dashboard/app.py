from flask import Flask, render_template, jsonify, request
import requests
import urllib3

app = Flask(__name__)

SMART_API = "http://homelab-smartcheck-api:8000/logs"

# ignoring the internal certificate verification.
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

@app.route("/")
def dashboard():
    return render_template("dashboard.html")

@app.route("/api/logs")
def logs():
    try:
        limit = request.args.get("limit", default=7, type=int)

        if limit not in (7, 30):
            limit = 7

        response = requests.get(
            SMART_API, params={"limit": limit}, timeout=10, verify=False
        )

        response.raise_for_status()
        return jsonify(response.json())

    except requests.RequestException as e:
        print(f"SMART API error: {e}")
        return jsonify({"error": str(e)}), 502

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)

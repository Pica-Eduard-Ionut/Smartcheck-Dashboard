from flask import Flask, render_template, jsonify, request
import requests

app = Flask(__name__)

SMART_API = "http://homelab-smartcheck-api:5555/logs"

@app.route("/")
def dashboard():
    return render_template("dashboard.html")

@app.route("/api/logs")
def logs():
    try:
        limit_param = request.args.get("limit", "7").strip().lower()

        # Support ALL
        if limit_param in ("all", "0"):
            limit = 0

        else:
            try:
                limit = int(limit_param)
            except ValueError:
                limit = 7

            # Only allow 7, 30 or ALL
            if limit not in (7, 30):
                limit = 7

        response = requests.get(
            SMART_API,
            params={"limit": limit},
            timeout=30
        )

        response.raise_for_status()

        return jsonify(response.json())

    except requests.RequestException as e:
        app.logger.error("SMART API error: %s", e)
        return jsonify({"error": str(e)}), 502

    except ValueError as e:
        app.logger.error("Invalid API response: %s", e)
        return jsonify({"error": "Invalid API response"}), 502


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)

from flask import Flask, request, jsonify
from new import fetch_pan

app = Flask(__name__)


@app.route("/", methods=["GET"])
def home():
    aadhaar = request.args.get("aadhaar", "").strip()
    if not aadhaar:
        return jsonify({
            "status": "ok",
            "developer": "@cyberrax",
            "message": "Provide ?aadhaar=<12-digit-aadhaar> to fetch PAN details"
        }), 200
    try:
        result = fetch_pan(aadhaar)
        return jsonify({"status": "success", "developer": "@cyberrax", "data": result}), 200
    except Exception as e:
        return jsonify({"status": "error", "developer": "@cyberrax", "message": str(e)}), 500


if __name__ == "__main__":
    app.run(debug=True)

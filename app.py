from flask import Flask, jsonify
from cobol_sim import get_customer_info

app = Flask(__name__)

@app.route("/api/customers/<customer_id>", methods=["GET"])
def get_customer(customer_id):
    result, status_code = get_customer_info(customer_id)
    return jsonify(result), status_code

if __name__ == "__main__":
    app.run(debug=True)

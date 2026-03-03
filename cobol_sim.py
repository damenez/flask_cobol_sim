import json

# Simulates a COBOL program reading DB2 data
def get_customer_info(customer_id):
    # with open('data/customer_db.json') as f:
    with open('customer_db.json') as f:

        db = json.load(f)

    customer = db.get(customer_id)

    if not customer:
        return { "error": "Customer not found" }, 404

    return {
        "customer_id": customer_id,
        "name": customer["name"],
        "balance": customer["balance"]
    }, 200

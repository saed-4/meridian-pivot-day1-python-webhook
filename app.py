from flask import Flask, request, jsonify

app = Flask(__name__)

# Simple temporary inventory storage.
# This is enough for our prototype.
inventory = {
    "SKU-1001": 10,
    "SKU-1002": 5,
    "SKU-1003": 0
}


@app.route("/")
def home():
    return "Northstar Inventory Webhook is running."


@app.route("/webhook/inventory", methods=["POST"])
def inventory_webhook():
    data = request.get_json()

    if not data:
        return jsonify({
            "success": False,
            "message": "No JSON data received."
        }), 400

    sku = data.get("sku")
    quantity = data.get("quantity")

    if not sku or quantity is None:
        return jsonify({
            "success": False,
            "message": "SKU and quantity are required."
        }), 400

    inventory[sku] = quantity

    return jsonify({
        "success": True,
        "message": "Inventory updated successfully.",
        "inventory": {
            "sku": sku,
            "quantity": quantity
        }
    }), 200


@app.route("/inventory/<sku>", methods=["GET"])
def get_inventory(sku):
    if sku not in inventory:
        return jsonify({
            "success": False,
            "message": "SKU not found."
        }), 404

    return jsonify({
        "success": True,
        "inventory": {
            "sku": sku,
            "quantity": inventory[sku]
        }
    }), 200


if __name__ == "__main__":
    app.run(debug=True)
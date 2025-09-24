from flask import Flask, request, jsonify, render_template
from DBwrapper import DBWrapper

app = Flask(__name__, template_folder="templates", static_folder="static")
db = DBWrapper("store.db")
db.create_table()

# ========== API CRUD ==========

@app.route("/api/products", methods=["POST"])
def add_product():
    data = request.json
    db.add_product(data["name"], data["price"], data["stock"])
    return jsonify({"message": "Product added!"})

@app.route("/api/products", methods=["GET"])
def get_products():
    products = db.get_products()
    return jsonify([
        {"id": p[0], "name": p[1], "price": p[2], "stock": p[3]} for p in products
    ])

@app.route("/api/products/<int:product_id>", methods=["PUT"])
def update_product(product_id):
    data = request.json
    db.update_product(product_id, data["name"], data["price"], data["stock"])
    return jsonify({"message": "Product updated!"})

@app.route("/api/products/<int:product_id>", methods=["DELETE"])
def delete_product(product_id):
    db.delete_product(product_id)
    return jsonify({"message": "Product deleted!"})

# ========== WEB PAGE ==========

@app.route("/products")
def products_page():
    return render_template("products.html")

@app.route("/admin")
def admin_page():
    return render_template("admin.html")

if __name__ == "__main__":
    app.run(debug=True)
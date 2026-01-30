from flask import Flask, render_template, jsonify

app = Flask(__name__)

# Menu data
cakes = [
    {"id": 1, "name": "Chocolate Cake", "emoji": "🍰", "price": "$25.99", "description": "Rich chocolate cake with creamy frosting"},
    {"id": 2, "name": "Birthday Cake", "emoji": "🎂", "price": "$35.99", "description": "Custom birthday cake with colorful decorations"},
    {"id": 3, "name": "Strawberry Cake", "emoji": "🍓", "price": "$28.99", "description": "Fresh strawberry cake with whipped cream"},
    {"id": 4, "name": "Carrot Cake", "emoji": "🥕", "price": "$24.99", "description": "Moist carrot cake with cream cheese frosting"},
    {"id": 5, "name": "Lemon Cake", "emoji": "🍋", "price": "$26.99", "description": "Zesty lemon cake with citrus glaze"},
    {"id": 6, "name": "Red Velvet Cake", "emoji": "🧁", "price": "$32.99", "description": "Classic red velvet with cream cheese frosting"}
]

pastries = [
    {"id": 7, "name": "Croissants", "emoji": "🥐", "price": "$3.99", "description": "Buttery, flaky French croissants"},
    {"id": 8, "name": "Danish Pastry", "emoji": "🧈", "price": "$4.50", "description": "Sweet Danish with fruit filling"},
    {"id": 9, "name": "Apple Pie", "emoji": "🥧", "price": "$18.99", "description": "Traditional apple pie with cinnamon"},
    {"id": 10, "name": "Donuts", "emoji": "🍩", "price": "$2.99", "description": "Glazed donuts, fresh daily"},
    {"id": 11, "name": "Pretzels", "emoji": "🥨", "price": "$3.50", "description": "Soft pretzels with sea salt"},
    {"id": 12, "name": "Cookies", "emoji": "🍪", "price": "$1.99", "description": "Chocolate chip cookies, warm and chewy"},
    {"id": 13, "name": "Waffles", "emoji": "🧇", "price": "$6.99", "description": "Belgian waffles with syrup"},
    {"id": 14, "name": "Muffins", "emoji": "🥮", "price": "$4.99", "description": "Blueberry muffins, baked fresh"}
]

@app.route('/')
def home():
    return render_template('index.html', cakes=cakes, pastries=pastries)

@app.route('/api/menu')
def get_menu():
    return jsonify({"cakes": cakes, "pastries": pastries})

@app.route('/product/<int:product_id>')
def product_detail(product_id):
    all_items = cakes + pastries
    product = next((item for item in all_items if item['id'] == product_id), None)
    if product:
        return render_template('product.html', product=product)
    return "Product not found", 404

if __name__ == '__main__':
    app.run(debug=True, port=5000)
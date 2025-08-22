from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Sample data for GIF products
GIFS = [
    {"id": 1, "name": "Funny Cat", "price": 5, "url": "https://media.giphy.com/media/JIX9t2j0ZTN9S/giphy.gif"},
    {"id": 2, "name": "Dancing Baby", "price": 8, "url": "https://media.giphy.com/media/3oEjI6SIIHBdRxXI40/giphy.gif"},
    {"id": 3, "name": "Excited Dog", "price": 7, "url": "https://media.giphy.com/media/26ufdipQqU2lhNA4g/giphy.gif"}
]

cart = []

@app.route('/')
def index():
    return render_template('index.html', gifs=GIFS)

@app.route('/product/<int:gif_id>')
def product(gif_id):
    gif = next((g for g in GIFS if g['id'] == gif_id), None)
    if not gif:
        return "Product not found", 404
    return render_template('product.html', gif=gif)

@app.route('/add_to_cart/<int:gif_id>', methods=['POST'])
def add_to_cart(gif_id):
    gif = next((g for g in GIFS if g['id'] == gif_id), None)
    if gif:
        cart.append(gif)
    return redirect(url_for('index'))

@app.route('/cart')
def show_cart():
    total = sum(item['price'] for item in cart)
    return render_template('cart.html', cart=cart, total=total)

if __name__ == '__main__':
    # host='0.0.0.0' makes it public
    app.run(host='0.0.0.0', port=5000, debug=True)

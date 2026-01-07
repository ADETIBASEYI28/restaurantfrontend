from flask import Flask, render_template

app = Flask(__name__)

# Mock database: A list of dictionaries for your menu
menu_items = [
    {"name": "Margherita Pizza", "price": "$12", "description": "Fresh tomato sauce, mozzarella, and basil."},
    {"name": "Truffle Pasta", "price": "$18", "description": "Creamy fettuccine with black truffle oil."},
    {"name": "Classic Burger", "price": "$15", "description": "Juicy beef patty with cheddar and secret sauce."}
]

@app.route('/')
def home():
    return render_template('index.html', menu=menu_items)

if __name__ == '__main__':
    app.run(debug=True)
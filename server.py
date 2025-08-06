from flask import Flask, render_template, request, redirect

app = Flask(__name__)

opinions = []
orders = []

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/product/<name>')
def product(name):
    return render_template('product.html', name=name)

@app.route('/submit_opinion', methods=['POST'])
def submit_opinion():
    name = request.form['name']
    opinion = request.form['opinion']
    opinions.append({'name': name, 'opinion': opinion})
    return redirect('/thanks')

@app.route('/submit_order', methods=['POST'])
def submit_order():
    product = request.form['product']
    name = request.form['name']
    delivery = request.form['delivery']
    orders.append({'product': product, 'name': name, 'delivery': delivery})
    return redirect('/thanks')

@app.route('/admin')
def admin():
    return render_template('admin.html', orders=orders, opinions=opinions)

@app.route('/thanks')
def thanks():
    return render_template('thanks.html')

if __name__ == '__main__':
    app.run(debug=True)

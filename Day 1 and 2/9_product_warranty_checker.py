from flask import Flask, request, redirect, url_for, jsonify

app = Flask(__name__)
warranties = {
    'WidgetA': '2 years',
    'WidgetB': '1 year'
}
checked = []

@app.route('/check-warranty', methods=['GET'])
def check_form():
    return '''<form method="POST" action="/check-warranty/submit">
                Product Serial: <input name="serial"><br>
                Product Name: <input name="product"><br>
                <button type="submit">Check</button>
              </form>'''

@app.route('/check-warranty/submit', methods=['POST'])
def check_submit():
    serial = request.form.get('serial', '')
    product = request.form.get('product', 'Unknown')
    checked.append({'serial': serial, 'product': product})
    return redirect(url_for('result') + f"?serial={serial}")

@app.route('/result')
def result():
    serial = request.args.get('serial')
    entry = next((e for e in checked if e['serial'] == serial), None)
    if entry:
        product = entry.get('product')
        warranty = warranties.get(product, 'No warranty info')
        return jsonify({'serial': serial, 'product': product, 'warranty': warranty})
    return jsonify({'error': 'Not found'})

@app.route('/warranty/<product>')
def warranty_for_product(product):
    return jsonify({'product': product, 'warranty': warranties.get(product, 'No warranty info')})

if __name__ == '__main__':
    app.run(debug=True)

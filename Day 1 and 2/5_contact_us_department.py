from flask import Flask, request, redirect, url_for, flash, get_flashed_messages, jsonify

app = Flask(__name__)
app.secret_key = 'dev-secret'  # needed for flash to work in this small demo
contacts = []

@app.route('/contact', methods=['GET'])
def contact_form():
    return '''<form method="POST" action="/submit">
                Name: <input name="name"><br>
                Email: <input name="email"><br>
                Department: <input name="department"><br>
                Message: <textarea name="message"></textarea><br>
                <button type="submit">Send</button>
              </form>'''

@app.route('/submit', methods=['POST'])
def submit():
    name = request.form.get('name', 'Anonymous')
    email = request.form.get('email', '')
    department = request.form.get('department', 'general')
    message = request.form.get('message', '')
    source = request.args.get('source')
    contacts.append({'name': name, 'email': email, 'department': department, 'message': message, 'source': source})
    flash('Your message was submitted successfully!')
    return redirect(url_for('contact_thank_you'))

@app.route('/contact/thank-you')
def contact_thank_you():
    messages = get_flashed_messages()
    return {'messages': messages, 'submitted': contacts[-1] if contacts else {}}

@app.route('/contact/<department>')
def contact_department(department):
    return jsonify([c for c in contacts if c.get('department') == department])

if __name__ == '__main__':
    app.run(debug=True)

from flask import Flask, request, redirect, url_for, jsonify

app = Flask(__name__)
applications = []

@app.route('/apply', methods=['GET'])
def apply():
    return '''<form method="POST" action="/submit-application">
                Name: <input name="name"><br>
                Email: <input name="email"><br>
                Position: <input name="position"><br>
                <button type="submit">Apply</button>
              </form>'''

@app.route('/submit-application', methods=['POST'])
def submit_application():
    name = request.form.get('name', 'Anonymous')
    email = request.form.get('email', '')
    position = request.form.get('position', '')
    applications.append({'name': name, 'email': email, 'position': position})
    return redirect(url_for('application_status'))

@app.route('/application-status')
def application_status():
    return "Your application has been received."

@app.route('/applications')
def filter_applications():
    position = request.args.get('position')
    if position:
        filtered = [a for a in applications if a['position'].lower() == position.lower()]
        return jsonify(filtered)
    return jsonify(applications)

@app.route('/applicant/<name>')
def applicant_details(name):
    return jsonify([a for a in applications if a['name'] == name])

if __name__ == '__main__':
    app.run(debug=True)

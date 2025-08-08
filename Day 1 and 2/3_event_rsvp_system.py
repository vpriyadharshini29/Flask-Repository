from flask import Flask, request, redirect, url_for, jsonify

app = Flask(__name__)
guests = []

@app.route('/rsvp', methods=['GET'])
def rsvp_form():
    return '''<form method="POST" action="/rsvp-confirm">
                Name: <input name="name"><br>
                Email: <input name="email"><br>
                Attending: 
                  <select name="attending">
                    <option value="yes">Yes</option>
                    <option value="no">No</option>
                  </select><br>
                <button type="submit">Submit</button>
              </form>'''

@app.route('/rsvp-confirm', methods=['POST'])
def rsvp_confirm():
    name = request.form.get('name', 'Guest')
    email = request.form.get('email', '')
    attending = request.form.get('attending', 'no')
    guests.append({'name': name, 'email': email, 'attending': attending})
    return redirect(url_for('thank_you_guest', name=name))

@app.route('/thank-you/<name>')
def thank_you_guest(name):
    return f"Thank you, {name}, for your RSVP!"

@app.route('/guests')
def list_guests():
    attending = request.args.get('attending')
    if attending:
        filtered = [g for g in guests if g['attending'].lower() == attending.lower()]
        return jsonify(filtered)
    return jsonify(guests)

if __name__ == '__main__':
    app.run(debug=True)

from flask import Flask, request, redirect, url_for, jsonify
from datetime import datetime

app = Flask(__name__)
bookings = []

@app.route('/booking', methods=['GET'])
def booking_form():
    return '''<form method="POST" action="/booking/submit">
                Name: <input name="name"><br>
                Destination: <input name="destination"><br>
                Travel Date: <input name="travel_date" placeholder="YYYY-MM-DD"><br>
                <button type="submit">Book Enquiry</button>
              </form>'''

@app.route('/booking/submit', methods=['POST'])
def booking_submit():
    name = request.form.get('name', 'Guest')
    destination = request.form.get('destination', '')
    travel_date = request.form.get('travel_date', '')
    # naive date parse
    try:
        travel_date_parsed = datetime.strptime(travel_date, '%Y-%m-%d').date()
    except Exception:
        travel_date_parsed = None
    bookings.append({'name': name, 'destination': destination, 'travel_date': str(travel_date_parsed)})
    return redirect(url_for('booking_confirm', name=name))

@app.route('/booking/confirm/<name>')
def booking_confirm(name):
    return f"Booking enquiry received for {name}."

@app.route('/deals')
def deals():
    destination = request.args.get('destination')
    if destination:
        filtered = [b for b in bookings if b.get('destination','').lower() == destination.lower()]
        return jsonify(filtered)
    return jsonify(bookings)

if __name__ == '__main__':
    app.run(debug=True)

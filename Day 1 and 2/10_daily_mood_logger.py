from flask import Flask, request, redirect, url_for, jsonify

app = Flask(__name__)
logs = []

@app.route('/log-mood', methods=['GET'])
def log_form():
    return '''<form method="POST" action="/mood-result">
                Name: <input name="name"><br>
                Mood: <input name="mood"><br>
                Reason: <textarea name="reason"></textarea><br>
                <button type="submit">Submit</button>
              </form>'''

@app.route('/mood-result', methods=['POST'])
def mood_result():
    name = request.form.get('name', 'Anonymous')
    mood = request.form.get('mood', 'neutral')
    reason = request.form.get('reason', '')
    logs.append({'name': name, 'mood': mood, 'reason': reason})
    return redirect(url_for('thank_you', name=name))

@app.route('/thank-you/<name>')
def thank_you(name):
    return f"Thanks {name}, your mood was recorded."

@app.route('/logs')
def filter_logs():
    mood = request.args.get('mood')
    if mood:
        return jsonify([l for l in logs if l['mood'].lower() == mood.lower()])
    return jsonify(logs)

if __name__ == '__main__':
    app.run(debug=True)

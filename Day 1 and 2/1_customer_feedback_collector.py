from flask import Flask, request, redirect, url_for, jsonify

app = Flask(__name__)
feedbacks = []

@app.route('/feedback-form', methods=['GET'])
def feedback_form():
    return '''<form method="POST" action="/submit-feedback">
                Name: <input name="name"><br>
                Email: <input name="email"><br>
                Message: <textarea name="message"></textarea><br>
                <button type="submit">Submit</button>
              </form>'''

@app.route('/submit-feedback', methods=['POST'])
def submit_feedback():
    name = request.form.get('name', 'Anonymous')
    email = request.form.get('email', '')
    message = request.form.get('message', '')
    feedbacks.append({'name': name, 'email': email, 'message': message})
    return redirect(url_for('thank_you'))

@app.route('/thank-you')
def thank_you():
    return "Thank you for your feedback!"

@app.route('/feedbacks')
def view_feedbacks():
    user = request.args.get('user')
    if user:
        filtered = [f for f in feedbacks if f['name'] == user]
        return jsonify(filtered)
    return jsonify(feedbacks)

@app.route('/user/<username>')
def user_feedback(username):
    return jsonify([f for f in feedbacks if f['name'] == username])

if __name__ == '__main__':
    app.run(debug=True)

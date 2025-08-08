from flask import Flask, request, redirect, url_for, jsonify

app = Flask(__name__)
votes = {'A': 0, 'B': 0, 'C': 0}
voters = {}  # name -> choice

@app.route('/poll', methods=['GET'])
def poll_form():
    return '''<form method="POST" action="/vote">
                Name: <input name="name"><br>
                Vote: 
                  <select name="option">
                    <option value="A">A</option>
                    <option value="B">B</option>
                    <option value="C">C</option>
                  </select><br>
                <button type="submit">Vote</button>
              </form>'''

@app.route('/vote', methods=['POST'])
def vote():
    name = request.form.get('name', 'Anonymous')
    option = request.form.get('option')
    if option in votes:
        votes[option] += 1
        voters[name] = option
    return redirect(url_for('result'))

@app.route('/result')
def result():
    option = request.args.get('option')
    if option and option in votes:
        return jsonify({option: votes[option]})
    return jsonify(votes)

@app.route('/voter/<name>')
def voter_choice(name):
    return jsonify({'name': name, 'vote': voters.get(name, None)})

if __name__ == '__main__':
    app.run(debug=True)

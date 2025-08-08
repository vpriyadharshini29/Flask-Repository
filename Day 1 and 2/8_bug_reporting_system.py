from flask import Flask, request, redirect, url_for, jsonify

app = Flask(__name__)
bugs = []
next_id = 1

@app.route('/report', methods=['GET'])
def report_form():
    return '''<form method="POST" action="/submit-report">
                Title: <input name="title"><br>
                Description: <textarea name="description"></textarea><br>
                Priority: <select name="priority">
                            <option value="low">low</option>
                            <option value="medium">medium</option>
                            <option value="high">high</option>
                          </select><br>
                <button type="submit">Report</button>
              </form>'''

@app.route('/submit-report', methods=['POST'])
def submit_report():
    global next_id
    title = request.form.get('title', 'No title')
    description = request.form.get('description', '')
    priority = request.form.get('priority', 'low')
    bug = {'id': next_id, 'title': title, 'description': description, 'priority': priority}
    bugs.append(bug)
    next_id += 1
    return redirect(url_for('report_confirm'))

@app.route('/report-confirm')
def report_confirm():
    return "Bug report submitted."

@app.route('/bugs')
def list_bugs():
    priority = request.args.get('priority')
    if priority:
        return jsonify([b for b in bugs if b['priority'].lower() == priority.lower()])
    return jsonify(bugs)

@app.route('/bug/<int:id>')
def bug_detail(id):
    found = next((b for b in bugs if b['id'] == id), None)
    return jsonify(found or {'error': 'Not found'})

if __name__ == '__main__':
    app.run(debug=True)

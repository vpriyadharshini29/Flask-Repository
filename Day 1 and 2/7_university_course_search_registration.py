from flask import Flask, request, redirect, url_for, jsonify

app = Flask(__name__)
courses = [
    {'code': 'CS101', 'title': 'Intro to CS', 'dept': 'CS'},
    {'code': 'CS102', 'title': 'Algorithms', 'dept': 'CS'},
    {'code': 'EE101', 'title': 'Circuits', 'dept': 'EE'},
]
registrations = []

@app.route('/courses')
def list_courses():
    dept = request.args.get('dept')
    if dept:
        return jsonify([c for c in courses if c['dept'].lower() == dept.lower()])
    return jsonify(courses)

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'GET':
        return '''<form method="POST" action="/register">
                    Student Name: <input name="student"><br>
                    Course Code: <input name="course_code"><br>
                    <button type="submit">Register</button>
                  </form>'''
    student = request.form.get('student', 'Student')
    course_code = request.form.get('course_code', '')
    registrations.append({'student': student, 'course_code': course_code})
    return redirect(url_for('confirm_registration', name=student))

@app.route('/confirm-registration/<name>')
def confirm_registration(name):
    return f"Registration confirmed for {name}."

if __name__ == '__main__':
    app.run(debug=True)

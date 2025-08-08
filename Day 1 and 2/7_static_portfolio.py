from flask import Flask
app = Flask(__name__)

@app.route("/portfolio/<name>")
def portfolio_home(name):
    return f"<h1>{name.title()}'s Portfolio</h1><p>Welcome to my portfolio page.</p>"

@app.route("/portfolio/<name>/skills")
def portfolio_skills(name):
    skills = ["Python", "JavaScript", "React", "Flask"]
    return f"<h3>Skills:</h3><ul>{''.join(f'<li>{s}</li>' for s in skills)}</ul>"

@app.route("/portfolio/<name>/projects")
def portfolio_projects(name):
    projects = ["Website Design", "E-commerce App", "Data Dashboard"]
    return f"<h3>Projects:</h3><table border=1>{''.join(f'<tr><td>{p}</td></tr>' for p in projects)}</table>"

if __name__ == "__main__":
    app.run(debug=True)

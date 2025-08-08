from flask import Flask
app = Flask(__name__)

@app.route("/")
def home():
    return "<h1>Priya NSV</h1><p>Profession: Web Developer</p><p>Contact: priya@example.com | +91-9876543210</p>"

@app.route("/about")
def about():
    return "<p>I am a passionate web developer with experience in React, Flask, and UI design.</p>"

@app.route("/skills/<name>")
def skills(name):
    skills_dict = {
        "priya": ["Python", "Flask", "React", "TailwindCSS"],
        "john": ["Java", "Spring Boot", "SQL"]
    }
    person_skills = skills_dict.get(name.lower(), ["No skills found"])
    return f"<h3>Skills for {name.title()}:</h3><ul>" + "".join(f"<li>{s}</li>" for s in person_skills) + "</ul>"

if __name__ == "__main__":
    app.run(debug=True)

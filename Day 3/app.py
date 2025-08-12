from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('home.html', title='Portfolio', name='John Doe', skills=['Python', 'Flask', 'HTML'], projects=['Project A', 'Project B'], available=True)

@app.route('/books')
def books():
    books_list = [{'name': 'Book One', 'author': 'Author A'}, {'name': 'Book Two', 'author': 'Author B'}]
    return render_template('books.html', title='Books', books=books_list)

@app.route('/result')
def result():
    subjects = [{'name': 'Math', 'marks': 90}, {'name': 'Science', 'marks': 80}]
    return render_template('result.html', title='Result', student_name='Alice', grade='A', subjects=subjects)

@app.route('/weather')
def weather():
    return render_template('weather.html', title='Weather', temperature=32, condition='Sunny')

@app.route('/jobs')
def jobs():
    jobs_list = [{'title': 'Developer', 'company': 'TechCorp', 'remote': True}, {'title': 'Designer', 'company': 'ArtStudio', 'remote': False}]
    return render_template('jobs.html', title='Jobs', jobs=jobs_list)

@app.route('/movies')
def movies():
    movies_list = [{'title': 'Movie A', 'new': True}, {'title': 'Movie B', 'new': False}]
    return render_template('movies.html', title='Movies', movies=movies_list)

@app.route('/menu')
def menu():
    menu_data = {'Starters': [{'name': 'Soup', 'available': True}], 'Main': [{'name': 'Steak', 'available': False}]}
    return render_template('menu.html', title='Menu', menu=menu_data)

@app.route('/blogs')
def blogs():
    blogs_list = [{'title': 'Flask Tips', 'author': 'Admin', 'snippet': 'Learn Flask...', 'featured': True}]
    return render_template('blogs.html', title='Blogs', blogs=blogs_list)

@app.route('/team')
def team():
    team_members = [{'name': 'Bob', 'role': 'Team Lead'}, {'name': 'Alice', 'role': 'Developer'}]
    return render_template('team.html', title='Team', team=team_members)

@app.route('/products')
def products():
    product_list = [{'name': 'Laptop', 'price': 999, 'in_stock': True}, {'name': 'Mouse', 'price': 25, 'in_stock': False}]
    return render_template('products.html', title='Products', products=product_list)

if __name__ == '__main__':
    app.run(debug=True)

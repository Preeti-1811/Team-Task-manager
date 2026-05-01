from flask import Flask, render_template, request, redirect, url_for, session
from models import db, User, Project, Task

app = Flask(__name__)
app.secret_key = "secret123"
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

# Create DB
with app.app_context():
    db.create_all()

# HOME
@app.route('/')
def home():
    return redirect(url_for('login'))

# SIGNUP
@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        user = User(
            name=request.form['name'],
            email=request.form['email'],
            password=request.form['password'],
            role=request.form['role']
        )
        db.session.add(user)
        db.session.commit()
        return redirect('/login')

    return render_template('signup.html')

# LOGIN
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        user = User.query.filter_by(
            email=request.form['email'],
            password=request.form['password']
        ).first()

        if user:
            session['user_id'] = user.id
            session['role'] = user.role
            return redirect('/dashboard')

        return "Invalid credentials ❌"

    return render_template('login.html')

# DASHBOARD
@app.route('/dashboard')
def dashboard():
    if 'user_id' not in session:
        return redirect('/login')

    tasks = Task.query.all()
    return render_template('dashboard.html', tasks=tasks)


# PROJECTS
@app.route('/projects', methods=['GET', 'POST'])
def projects():
    if 'user_id' not in session:
        return redirect('/login')

    if request.method == 'POST':
        if session['role'] != 'admin':
            return "Access Denied ❌"

        project = Project(name=request.form['name'], created_by=session['user_id'])
        db.session.add(project)
        db.session.commit()

    all_projects = Project.query.all()
    return render_template('projects.html', projects=all_projects)


# TASKS
@app.route('/tasks', methods=['GET', 'POST'])
def tasks():
    if 'user_id' not in session:
        return redirect('/login')

    if request.method == 'POST':
        task = Task(
            title=request.form['title'],
            status="pending",
            project_id=request.form['project_id'],
            assigned_to=session['user_id']
        )
        db.session.add(task)
        db.session.commit()

    all_tasks = Task.query.all()
    projects = Project.query.all()
    return render_template('tasks.html', tasks=all_tasks, projects=projects)

# COMPLETE TASK
@app.route('/complete_task/<int:id>')
def complete_task(id):
    task = Task.query.get(id)
    task.status = "completed"
    db.session.commit()
    return redirect('/tasks')

# LOGOUT
@app.route('/logout')
def logout():
    session.clear()
    return redirect('/login')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)

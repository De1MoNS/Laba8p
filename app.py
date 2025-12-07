from flask import Flask, render_template, request, redirect, url_for
from models import User, Jobs, Department
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

app = Flask(__name__)
engine = create_engine('sqlite:///mars_explorer.db')
Session = sessionmaker(bind=engine)

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        session_db = Session()
        user = User(
            surname=request.form['surname'],
            name=request.form['name'],
            age=int(request.form['age']),
            position=request.form['position'],
            speciality=request.form['speciality'],
            address=request.form['address'],
            email=request.form['email'],
            hashed_password=request.form['password']
        )
        session_db.add(user)
        session_db.commit()
        session_db.close()
        return redirect('/register')
    return render_template('register.html')

@app.route('/add_job', methods=['GET', 'POST'])
def add_job():
    if request.method == 'POST':
        session_db = Session()
        job = Jobs(
            team_leader=int(request.form['team_leader']),
            job=request.form['job'],
            work_size=int(request.form['work_size']),
            collaborators=request.form['collaborators'],
            is_finished='is_finished' in request.form
        )
        session_db.add(job)
        session_db.commit()
        session_db.close()
        return redirect('/add_job')
    return render_template('add_job.html')

@app.route('/add_department', methods=['GET', 'POST'])
def add_department():
    if request.method == 'POST':
        session_db = Session()
        dept = Department(
            title=request.form['title'],
            chief=int(request.form['chief']),
            members=request.form['members'],
            email=request.form['email']
        )
        session_db.add(dept)
        session_db.commit()
        session_db.close()
        return redirect('/add_department')
    return render_template('add_department.html')

if __name__ == '__main__':
    app.run(debug=True)
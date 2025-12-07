from models import User, Jobs, Department
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
import sys

db_name = sys.argv[1]
engine = create_engine(f'sqlite:///{db_name}')
Session = sessionmaker(bind=engine)
session = Session()

dept = session.query(Department).filter(Department.id == 1).first()
if not dept:
    exit()

members = set(int(x.strip()) for x in dept.members.split(',') if x.strip())

hours = {}
for job in session.query(Jobs).all():
    ids = [job.team_leader]
    if job.collaborators:
        ids.extend(int(x.strip()) for x in job.collaborators.split(',') if x.strip())
    for uid in ids:
        if uid in members:
            hours[uid] = hours.get(uid, 0) + job.work_size

for uid, h in hours.items():
    if h > 25:
        u = session.query(User).filter(User.id == uid).first()
        if u:
            print(u.surname, u.name)

session.close()
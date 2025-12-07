from models import Jobs, User
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
import sys

db_name = sys.argv[1]
engine = create_engine(f'sqlite:///{db_name}')
Session = sessionmaker(bind=engine)
session = Session()

jobs = session.query(Jobs).all()

for i, job in enumerate(jobs, 1):
    leader = session.query(User).filter(User.id == job.team_leader).first()
    leader_name = f"{leader.surname} {leader.name}" if leader else "Unknown"
    collaborators = job.collaborators if job.collaborators else ""
    finished = "is not finished" if not job.is_finished else "is finished"

    print(f"Action #{i}")
    print("-" * 80)
    print(f"Title of activity: {job.job}")
    print(f"Team leader: {leader_name}")
    print(f"Duration: {job.work_size} hours")
    print(f"List of collaborators: {collaborators}")
    print(f"Is finished: {finished}")
    print()

session.close()
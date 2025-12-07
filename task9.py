from models import Jobs, User
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
import sys

db_name = sys.argv[1]
engine = create_engine(f'sqlite:///{db_name}')
Session = sessionmaker(bind=engine)
session = Session()

jobs = session.query(Jobs).all()
if not jobs:
    exit()

sizes = []
for j in jobs:
    size = len(j.collaborators.split(',')) if j.collaborators else 0
    sizes.append(size)

max_size = max(sizes) if sizes else 0

leaders = set()
for i, size in enumerate(sizes):
    if size == max_size:
        leaders.add(jobs[i].team_leader)

for lid in leaders:
    u = session.query(User).filter(User.id == lid).first()
    if u:
        print(u.surname, u.name)

session.close()
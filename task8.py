from models import Jobs
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
import sys

db_name = sys.argv[1]
engine = create_engine(f'sqlite:///{db_name}')
Session = sessionmaker(bind=engine)
session = Session()

for j in session.query(Jobs).filter(Jobs.work_size < 20, Jobs.is_finished == False):
    print(j)

session.close()
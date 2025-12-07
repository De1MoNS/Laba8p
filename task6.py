from models import User
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
import sys

db_name = sys.argv[1]
engine = create_engine(f'sqlite:///{db_name}')
Session = sessionmaker(bind=engine)
session = Session()

for u in session.query(User).filter(User.age < 18):
    print(f"{u} ({u.age} years old)")

session.close()
from models import User
from sqlalchemy import create_engine, or_
from sqlalchemy.orm import sessionmaker
import sys

db_name = sys.argv[1]
engine = create_engine(f'sqlite:///{db_name}')
Session = sessionmaker(bind=engine)
session = Session()

for u in session.query(User).filter(or_(
    User.position.contains('chief'),
    User.position.contains('middle')
)):
    print(u)

session.close()
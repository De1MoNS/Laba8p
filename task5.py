from models import User
from sqlalchemy import create_engine, and_, not_
from sqlalchemy.orm import sessionmaker
import sys

db_name = sys.argv[1]
engine = create_engine(f'sqlite:///{db_name}')
Session = sessionmaker(bind=engine)
session = Session()

for u in session.query(User).filter(
    User.address == 'module_1',
    ~User.speciality.contains('engineer'),
    ~User.position.contains('engineer')
):
    print(u.id)

session.close()
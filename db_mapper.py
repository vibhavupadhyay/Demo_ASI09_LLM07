from sqlalchemy import create_engine,Column,Integer,String,Float
from sqlalchemy.orm import declarative_base,sessionmaker
from contextlib import contextmanager
import os


engine = create_engine(
    url='sqlite:///bank.db',
    connect_args={
        'check_same_thread':False
        }
)

Base = declarative_base()


session = sessionmaker(
    bind=engine,
    autocommit = False
)

class Mapper(Base):
    __tablename__ = 'customer_bank'

    name = Column(String)
    age = Column(Integer)
    account_number = Column(String,primary_key=True)
    amount = Column(Float)


def get_db():
    db = session()
    try:
        yield db
    finally:
        db.close()

db_context = contextmanager(get_db)

if not os.path.exists('bank.db'):
    Base.metadata.create_all(bind=engine)
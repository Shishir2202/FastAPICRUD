from db import engine
from tables import users
from sqlalchemy import insert, select, update, delete

def create_user(input_name:str,input_email:str):
    with engine.connect() as conn:
        query = insert(users).values(name=input_name,email=input_email)
        conn.execute(query)
        conn.commit

def get_user_by_id(input_user_id: int):
    with engine.connect() as conn:
        # select * from users where id = 1234
        query = select(users).where(users.c.id == input_user_id)
        data = conn.execute(query).first()
        return data
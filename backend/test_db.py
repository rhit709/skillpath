from sqlalchemy import text

from database import engine

with engine.connect() as connection:
    print(connection.execute(text("SELECT version()")).scalar())
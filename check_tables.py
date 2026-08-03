from database import engine
from sqlalchemy import inspect

inspetor = inspect(engine)
print(inspetor.get_table_names())
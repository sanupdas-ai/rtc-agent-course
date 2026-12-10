import os
 
import psycopg
 
'''
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://app:app@localhost:5432/contextdb",
)
'''

DATABASE_URL = "postgresql://app:app@localhost:5432/contextdb"
 
def connect():
    return psycopg.connect(DATABASE_URL)

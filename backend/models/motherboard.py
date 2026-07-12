import psycopg2
import os
from dotenv import load_dotenv

# ======================
# ENVIRONMENT VARIABLES 
# ======================
load_dotenv()

DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")

def connection():
    conn = psycopg2.connect(
        database=DB_NAME, 
        user=DB_USER, 
        password=DB_PASSWORD, 
        host=DB_HOST, 
        port=DB_PORT
    )
    return conn

def insert_motherboard_data(brand, model, socket, form_factor, ram_slots, max_ram, color, currency, price):
    conn = connection()
    cur = conn.cursor()
    try:
        query = """INSERT INTO motherboard(brand, model, socket, form_factor, ram_slots, max_ram, color, currency, price)
                   VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)"""

        cur.execute(query, (brand, model, socket, form_factor, ram_slots, max_ram, color, currency, price))
        conn.commit()
        print(f"Inserted motherboard {brand} {model} into Database.")
    
    except Exception as e:
        print(f"Error inserting data: {e}")
        conn.rollback()
    
    finally:
        conn.close()
        cur.close()

def get_motherboard_data():
    conn = connection()
    cur = conn.cursor()

    try:
        cur.execute("SELECT * FROM motherboard;")
        records = cur.fetchall()
        return records
    
    except Exception as e:
        print(f"Failed to fetch Motherboard data: {e}")

    finally:
        cur.close()
        conn.close()
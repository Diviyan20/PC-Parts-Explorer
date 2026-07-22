import psycopg2
from psycopg2.extras import RealDictCursor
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

def format_motheboard_row(row):
    return {
        "id": row["id"],
        "brand": row["brand"],
        "model": row["model"],
        "socket": row["socket"],
        "form_factor": row["form_factor"],
        "ram_slots": row["ram_slots"],
        "max_ram": row["max_ram"],
        "color": row["color"],
        "currency": row["currency"],
        "price": row["price"]
    }

def get_motherboard_by_brand(brand):
    conn = connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)

    try:
        cur.execute("SELECT * FROM motherboard WHERE brand ILIKE %s;", (brand,))
        rows = cur.fetchall()

        return list(rows)

    except Exception as e:
        print(f"Failed to fetch motherboard data by brand: {e}")
    
    finally:
        cur.close()
        conn.close()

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
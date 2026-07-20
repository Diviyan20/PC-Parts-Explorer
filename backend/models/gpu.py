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

def insert_gpu_data(brand, model, chipset, vram, core_clock, boost_clock, color, length, currency, price):
    conn = connection()
    cur = conn.cursor()
    
    try:
        query = """INSERT INTO gpu(brand,model,chipset,vram,core_clock,boost_clock,color,length,currency,price)
                   VALUES(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s);"""
        
        cur.execute(query, (brand, model, chipset, vram, core_clock, boost_clock, color, length, currency, price))
        conn.commit()
        
        print(f"Inserted GPU {brand} {model} into Database.")
    
    except Exception as e:
        print(f"Failed to insert data: {e}")
        conn.rollback()
    
    finally:
        conn.close()
        cur.close()

def format_gpu_row(row):
    return{
        "id": row["id"],
        "brand": row["brand"],
        "model": row["model"],
        "chipset": row["chipset"],
        "vram": row["vram"],
        "core_clock": row["core_clock"],
        "boost_clock": row["boost_clock"],
        "color": row["color"],
        "length": row["length"],
        "currency": row["currency"],
        "price": row["price"]

    }

def get_gpu_data():
    conn = connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    
    try:
        cur.execute("SELECT * FROM gpu;")
        records = cur.fetchall()
        return records
    
    except Exception as e:
        print(f"Failed to fetch GPU data: {e}")
    
    finally:
        cur.close()
        conn.close()
    
def get_gpu_by_brand(brand):
    conn = connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)

    try:
        cur.execute("SELECT * FROM gpu WHERE brand ILIKE %s", (brand, ))
        rows = cur.fetchall()

        return list(rows)

    except Exception as e:
        print(f"Failed to fetch GPU data by brand: {e}")
        
    finally:
        cur.close()
        conn.close()

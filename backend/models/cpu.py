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

def insert_cpu_data(brand, model, cores, tdp, base_clock, boost_clock, integrated_graphics, multithreading, currency, price):
    conn = connection()
    cur = conn.cursor()

    try:
        query = """INSERT INTO cpu(brand,model,cores,tdp,base_clock,boost_clock,integrated_graphics,multithreading,currency,price)
                   VALUES(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s);"""
        
        cur.execute(query, (brand, model, cores, tdp, base_clock, boost_clock, integrated_graphics, multithreading, currency, price))
        conn.commit()
        print("Successfully inserted Data into Database.")
    
    except Exception as e:
        print(f"Failed to insert data: {e}")
        conn.rollback()
    
    finally:
        cur.close()
        conn.close()

def get_cpu_data():
    conn = connection()
    cur = conn.cursor()
    
    try:
        cur.execute("SELECT * FROM cpu;")
        records = cur.fetchall()

        result = []
        for row in records:
            result.append({
                "id":                   str(row[0]),
                "brand":                row[1],
                "model":                row[2],
                "cores":                row[3],
                "base_clock":           float(row[4]) if row[4] else None,
                "boost_clock":          float(row[5]) if row[5] else None,
                "tdp":                  row[6],
                "integrated_graphics":  row[7],
                "multithreading":       row[8],
                "currency":             row[9],
                "price":                float(row[10]) if row[10] else None
            })
        
        return result
    
    except Exception as e:
        print(f"Failed to fetch Data: {e}")
    
    finally:
        cur.close()
        conn.close()
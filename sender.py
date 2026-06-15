import serial
import psycopg2
import re
from datetime import datetime

# ⚠️ Change COM4 par ton vrai port
ser = serial.Serial('COM4', 9600, timeout=2)

conn = psycopg2.connect(
    host="TON_HOST_RAILWAY",
    port=5432,
    database="railway",
    user="postgres",
    password="TON_MOT_DE_PASSE"
)
cur = conn.cursor()
print("✅ Connecté à la BDD")

temp = None
hum  = None

while True:
    line = ser.readline().decode('utf-8', errors='ignore').strip()
    if not line:
        continue
    print(line)

    if line.startswith("Temp"):
        temp = float(re.search(r"[\d.]+", line).group())
    elif line.startswith("Hum"):
        hum = float(re.search(r"[\d.]+", line).group())

    if temp is not None and hum is not None:
        cur.execute("""
            INSERT INTO captures (capteur_id, valeur, timestamp)
            VALUES (%s, %s, %s)
        """, (1, temp, datetime.now()))
        cur.execute("""
            INSERT INTO captures (capteur_id, valeur, timestamp)
            VALUES (%s, %s, %s)
        """, (2, hum, datetime.now()))
        conn.commit()
        print(f"✅ Inséré — Temp: {temp}°C | Hum: {hum}%")
        temp = None
        hum  = None
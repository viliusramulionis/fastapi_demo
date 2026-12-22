from turtle import st

from fastapi import FastAPI
import sqlite3

# Prisijungimas prie duomenų bazės
con = sqlite3.connect('parduotuve_2.db', check_same_thread=False)
cur = con.cursor()

# Sukuriamas FastAPI objektas
app = FastAPI()

# Nurodomas kelias (endpoint), pagrindinis URL
# Visų prekių išvedimas
@app.get("/")
def read_root():
    res = cur.execute("SELECT * FROM prekes")
    return res.fetchall()

@app.post("/ikelti-preke")
def create_item(item: dict):
    cur.execute("INSERT INTO prekes (pavadinimas, iprastine_kaina, pakuote) VALUES (?, ?, ?)", (item["pavadinimas"], item["iprastine_kaina"], item["pakuote"]))
    con.commit()
    return {"message": "Prekė sėkmingai sukurta"}

@app.put("/atnaujinti-preke/{prekes_id}")
def update_item(prekes_id: str, item: dict):
    cur.execute("UPDATE prekes SET pavadinimas=?, iprastine_kaina=?, pakuote=? WHERE prekes_id=?", (item["pavadinimas"], item["iprastine_kaina"], item["pakuote"], prekes_id))
    con.commit()
    return {"message": "Prekė sėkmingai atnaujinta"}

@app.delete("/istrinti-preke/{prekes_id}")
def delete_item(prekes_id: str):
    cur.execute("DELETE FROM prekes WHERE prekes_id=?", (prekes_id,))
    con.commit()
    return {"message": "Prekė sėkmingai ištrinta"}

# Kelias (route)
@app.get("/items/{item_id}")
def read_item(item_id: int, labas: str | None = None):
    return {"item_id": item_id, "zinute": labas}


# CRUD -
# CREATE - POST
# READ - GET
# UPDATE - PUT
# DELETE - DELETE


# URL - https://google.com:8000/api/v1/?s=Pasaulis&locale=lt_LT

# https:// - protokolas
# google.com - domenas
# :8000 - portas
# /api/v1 - endpoint
# ? - query parametrų pradžia
# & - sekančio parametro prijungimas

# parametrai: 
# s - Pasaulis
# locale - lt_LT
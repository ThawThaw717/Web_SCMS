from fastapi import FastAPI
from database import get_connection
from pydantic import BaseModel 

app = FastAPI()

#@ = decorator // fun တစ်ခုရဲ့အထဲမှာ နောက် fun တစ်ခုခေါ်သုံး //  
#@ က app.get("/") << https request ခေါ် >> + home() နှစ်ခုလုံးကိုခေါ်
# / ==> endpoint

# @app.get("/") 
# def home():
#     return {"message": "Clinic API is working"}


# def home():
#     return {"message": "Clinic API is working"}
# home = app.get("/")(home)


@app.get("/")
def home():
    return {"message" : "Welcome to our clinic"}

@app.get("/api/health")
def health():
    return {"message": "Backend is connected"}

@app.get("/api/db-health")
def db_health():
    conn = get_connection()
    cursor = conn.cursor() # sql တွေကို နားလည်အောင်လို့
    cursor.execute("SELECT DATABASE()")
    name = cursor.fetchone()[0]
    conn.close()
    return {"message": f"Connected to {name}"}

@app.get("/api/patients")
def list_patients():
    conn = get_connection()
    try:
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT id, full_name, gender, phone FROM patients ORDER BY id")
        return cursor.fetchall()
    finally:
        conn.close()

# python -m fastapi dev main.py


# ================================================================



class PatientCreate(BaseModel):
    full_name: str
    gender: str | None = None
    phone: str | None = None

@app.post("/api/patients", status_code=201) # Created(a new patient is saved)
def create_patient(patient: PatientCreate):
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO patients (full_name, gender, phone) VALUES (%s, %s, %s) ",
            (patient.full_name, patient.gender, patient.phone),
        )
        conn.commit() #saved
        return {"id": cursor.lastrowid, "message": "Patient saved"}
    finally:
        conn.close()
        
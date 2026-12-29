from fastapi import FastAPI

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

@app.get("/patients")  # get patients' data
def get_patients():
    return {"patients" : ["John", "Mary", "David"]}

@app.post("/patients")
def create_patient():
    return {"message" : "Patient created"}

@app.delete("/patients")
def delete_patient():
    return {"message" : "Patient deleted"}


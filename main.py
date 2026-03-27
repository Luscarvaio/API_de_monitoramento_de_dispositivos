from fastapi import FastAPI


app = FastAPI()

data_store = [ ]

@app.get("/data")
def home():
    return {"Status": "Api is working"}

@app.post("/devices/{device_id}/data")
def receive_data(device_id: int, data: dict):
    data['device_id'] = device_id
    data_store.append(data)
    return {'status': 'ok'}

@app.get("/devices/{device_id}/data")
def get_data(device_id: int):
    return [d for d in data_store if d['device_id'] == device_id]



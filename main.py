from fastapi import FastAPI, HTTPException
app = FastAPI()

@app.get("/")
def main():
    return {"message": "Hello World"}

@app.get("/growth")
def growth(old: float, new: float):
    if old == 0:
        raise HTTPException(status_code=400, detail="Growth from zero is undefined")

    change = new - old
    percent = change / old * 100
    return {"change": change, "percent": percent}
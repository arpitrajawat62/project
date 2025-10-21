import pandas as pd
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from .database import Base, engine, get_db
from . import models, schemas

# Create tables in the database
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Trading API")

# Data ingestion function
def insert_data():
    db = next(get_db())
    df = pd.read_excel(r"C:\Users\arpit\Downloads\FastAPI_Trading_Data.xlsx")

    for index, row in df.iterrows():
        # Check if this datetime already exists
        exists = db.query(models.TickerData).filter(models.TickerData.datetime == row['datetime']).first()
        if exists:
            continue

        # Create new TickerData entry
        new_entry = models.TickerData(
            datetime=row['datetime'],
            open=row['open'],
            high=row['high'],
            low=row['low'],
            close=row['close'],
            volume=row['volume']
        )

        db.add(new_entry)

    db.commit()  # Commit all new rows at once
    print("Data ingestion completed!")

# Call the function when the app starts
insert_data()

# Root endpoint
@app.get("/", tags=["Root"])
def root():
    return {"message": "FastAPI Trading App is running!"}

# Get all ticker data
@app.get("/data", response_model=List[schemas.TickerDataResponse], tags=["Data"])
def get_all_data(db: Session = Depends(get_db)):
    return db.query(models.TickerData).all()

# Create new ticker data
@app.post("/data", response_model=schemas.TickerDataResponse, tags=["Data"])
def create_data(item: schemas.TickerDataCreate, db: Session = Depends(get_db)):
    new_entry = models.TickerData(**item.dict())
    db.add(new_entry)
    db.commit()
    db.refresh(new_entry)
    return new_entry

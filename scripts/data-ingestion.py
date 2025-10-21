# from schemas import TickerDataBase
# from typing import List

from app import database
# "C:\Users\arpit\Downloads\FastAPI_Trading_Data.xlsx"

# def insert_data_frames(data_frames: List[TickerDataBase]):

db = next(database.get_db())

print(db)



from sqlalchemy import create_engine, Column, Integer, String, DateTime, select
from sqlalchemy.orm import declarative_base, Session
from datetime import datetime
from zoneinfo import ZoneInfo
from dotenv import load_dotenv
import os

load_dotenv()
base = declarative_base()

print(f"INI HOSTNYA DARI .ENV: {os.getenv('DB_HOST')} \n INI PWNYA DARI .ENV: {os.getenv('DB_PW')} \n INI NAMA DBNYA: {os.getenv('DB_NAME')} \n INI PORTNYA: {os.getenv('DB_PORT')} \n DAN INI USERNAMENYA DARI .ENV: {os.getenv('DB_USERNAME')}")
db_path = f'postgresql://{os.getenv('DB_USERNAME')}:{os.getenv('DB_PW')}@{os.getenv('DB_HOST')}:{os.getenv('DB_PORT')}/{os.getenv('DB_NAME')}'
if db_path :
    print(db_path)

else :
    print("db_path not defined")

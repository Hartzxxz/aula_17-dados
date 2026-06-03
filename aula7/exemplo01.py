#pip install sqlalchemy pymysql
#pip install python-dotenv 
from sqlalchemy import create_engine
# necessario para 
import pandas as pd 
import os
from dotenv import load_dotenv


local_dotenv()

host = os.getenv('DB_HOST')
user = os.getenv('DB_USER')
password = os.getenv('DB_PASSWORD')
database = os.getenv('DB_DATABASE')

from dotenv import load_dotenv, dotenv_values
import os

load_dotenv()

config = dotenv_values(".env")
DATABASE_PATH = config['DATABASE_PATH']
LOG_LEVEL = config['LOG_LEVEL']
LOG_FILE = config['LOG_FILE']

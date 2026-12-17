import os 
from dotenv import load_dotenv

load_dotenv()

BASE_URL = os.getenv("BASE_URL","https://automationexercise.com")

TEST_USER_EMAIL = os.environ["TEST_USER_EMAIL"]
TEST_USER_PASSWORD = os.environ["TEST_USER_PASSWORD"]
NEW_USER_PASSWORD = os.environ["TEST_USER_NAME"]
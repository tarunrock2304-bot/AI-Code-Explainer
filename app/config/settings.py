from pathlib import Path
from dotenv import load_dotenv
import os

BASE_DIR = Path(__file__).resolve().parents[2]
load_dotenv(BASE_DIR / '.env')

OPENAI_API_KEY = os.getenv('OPENAI_API_KEY', '')
if not OPENAI_API_KEY:
    raise RuntimeError('OPENAI_API_KEY must be set in backend/.env')

OPENAI_MODEL = os.getenv('OPENAI_MODEL', 'gpt-3.5-turbo')
DATABASE_URL = os.getenv('DATABASE_URL', f'sqlite:///{BASE_DIR / "app.db"}')

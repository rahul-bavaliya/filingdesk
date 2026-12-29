from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from core.config import Settings

engine = create_engine(Settings().database_url)
SessionLocal = sessionmaker(engine)
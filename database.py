from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from sqlalchemy.ext.declarative import declarative_base
from config import settings

engine = create_async_engine(settings.DB_URL)

session_local = async_sessionmaker(bind=engine, expire_on_commit=False)



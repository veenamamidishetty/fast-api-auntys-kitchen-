from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

db_url = "postgresql://mamidishettyveena:Veena%402005@localhost/auntys_kitchen"

engine = create_engine(db_url)

sessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)
# sessionLocal()  # this will create a new session for us to interact with the database
#engine ante manum diff type of database use chestham eh engine use chesinm ani define cheyali and then sessionLocal() create cheyali to interact with the database
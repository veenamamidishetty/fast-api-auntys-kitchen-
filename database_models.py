#sqlalchemy ki class define cheyali  
from sqlalchemy import Column, Integer, String
from sqlalchemy.ext.declarative import declarative_base

__tablename__ = "items"  # this will be the name of the table in the database
Base = declarative_base()  # this will create a base class for us to define our models
class Item(Base):
    __tablename__ = "items"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    ingredients = Column(String)
    price = Column(Integer)
    quality = Column(String)
    actions = Column(String)

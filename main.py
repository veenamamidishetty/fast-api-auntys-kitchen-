from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from models import  Item
from database import sessionLocal,engine
import database_models
from sqlalchemy.orm import Session

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
) 

database_models.Base.metadata.create_all(bind=engine)  # this will create the table in the postgreadim 4 database if it does not exist already

@app.get("/")
def greet():
    return " Aunty's Kitchen welcomes you! Explore our delicious menu and order your favorite dishes today!"

greet()
###### this all done in the memory list, but in the real world we dont use the memoery lsit 
##we use the database to store the data and perform the crud operations. but for the sake of simplicity we are using the memory list here.


def get_db():
    db = sessionLocal()                                 # this will create a new session for us to interact with the database
    try:
        yield db
    finally:
        db.close()                                        # this will close the session after we are done with it 

def init_db():                                           # edhi fucntion ni create chesthundhi
    db = sessionLocal()                                  # indhaka manak table create chesinam kani data ni fetch cheyali so urike add cheyakunda direct ga add cheyadaniki
    count = db.query(database_models.Item).count()       #"Item table lo enni rows unnayi?" ani adugutundhi. 
    if count == 0:                                       #"count zero aa?" ani check chesthundhi.Database empty ga undha?
     for item in items:                                  # items list lo unna prathi item ni database lo add cheyali ante manam loop chesi prathi item ni add cheyali
      db.add(database_models.Item(**item.model_dump()))  ## this is the main logic endi ante we are adding the data which is mapped to the sqlalchemy ante em map ie undhi database_models.items lo undhi...
                                                         ## so models.py lo una item Meeru cheppinattu models.py lo Pydantic models use chesthunav
                                                        ## Pydantic object ni dictionary ga convert cheyadaniki model_dump() method use chesthunav and then ** use chesthunav to unpack the dictionary.
    db.commit()    
init_db()                                                # this will commit the changes to the database and save the datainit_db() # edhi function ni call chesthundhi

@app.get("/items")
def get_all_items(db: Session = Depends(get_db)):        # dependenceny injection ante Manam object create cheyakunda vere vallatho create cheyinchi manaki ivvadam 
    db_items = db.query(database_models.Item).all()
    return db_items

#@app.get("/items")
#def all_items():
    #return items

#@app.get("/items")
#def get_all_items(db: Session = Depends(get_db)):
     #db_items = db.query(database_models.Item).all()  

     #return db_items

#@app.get("/item")
#def all_items_by_id():
    #return items[0]

#@app.get("/items/{id}")
#def get_item_by_id (id: int): 
    #for item in items:
        #if item.id == id:
             #return item

    #return {"message": "Item not found"}

@app.get("/items/{id}")
def get_item_by_id(id: int, db : Session = Depends(get_db)):
    db_items = db.query(database_models.Item).filter(database_models.Item.id == id).first()
    if db_items:
        return db_items
    return {"message": "Item not found"}
    

#@app.post("/item")
#def add_item(item: Item):
   #items.append(item)
   #return item

@app.post("/items")
def add_item(item: Item, db: Session = Depends(get_db)):
    db.add(database_models.Item(**item.model_dump())) 
    db.commit()
    return item 

#@app.put("/item")
#def update_item(id: int, item: Item):
   # for i in range(len(items)):
     #   if items[i].id == id:
     #       items[i] = item
      #      return "Item updated successfully"
        
    #return {"message": "Item not found"}

@app.put("/items/{id}")
def update_item(id: int, item: Item, db: Session = Depends(get_db)):
    db_item = db.query(database_models.Item).filter(database_models.Item.id == id).first()
    if db_item:
        db_item.name = item.name
        db_item.ingredients = item.ingredients
        db_item.price = item.price
        db_item.quality = item.quality
        db_item.actions = item.actions
        db.commit()
        return "Item updated successfully"
    else:
        return {"message": "Item not found"}
   
#@app.delete("/item")
#def delete_item(id: int):
    #for i in range(len(items)):
       # if items[id] == id:
        #    del items[i]
         #   return "Item deleted successfully"
        
        #return {"message": "Item not found"}

@app.delete("/items/{id}")
def delete_item(id: int, db: Session = Depends(get_db)):
    db_item = db.query(database_models.Item).filter(database_models.Item.id == id).first()
    if db_item:
        db.delete(db_item)
        db.commit()
        return "Item deleted successfully"
    else:
        return {"message": "Item not found"}        
    

 

     
#####upto here

###now we need to store the data in the database , what we done crud operations should be done through the database 
# and database like RDBMS(mysql, postgresql, mongodb etc) this can be done through sqlalchemy
# what is sqlalchemy?
#(means eppudu sqlalchemy provides object relational mapping (ORM)
#object = row -----> sql query = table ( each object represents row  ee row ni rayalia nte manak sql query ryali
#urike update ki delete fetch cheyali ante manam sql query rayali but with sqlalchemy we can do all these operations with the help of python code only)
# edhi mana project lo use cheyali ante manam sqlalchemy ni install chesukovali and aslo along with the driver for yhe database we use
##"pip install sqlalchemy psycopg2")
# (db tho connection cheyali and then query ryali , db tho connection cheyali ante database.py file create cheyali 
# and then connection string ni define cheyali and then engine create cheyali and then session create cheyali)


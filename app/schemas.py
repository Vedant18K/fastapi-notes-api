from pydantic import BaseModel , ConfigDict
from typing import Optional
from datetime import datetime

class NoteCreate(BaseModel):
    title : str
    content : str
    
class NoteUpdate(BaseModel):
    title : Optional[str] = None
    content : Optional[str] = None
    
    
class Note(BaseModel):
    id : int
    title : str
    content : str
    created_at : datetime
    
    model_config = ConfigDict(from_attributes=True)
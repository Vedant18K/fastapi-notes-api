from fastapi import APIRouter , Depends , HTTPException
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app import models , schemas

router = APIRouter(prefix="/notes")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally: 
        db.close()
        
        
@router.post("/" , response_model=schemas.Note)
def create_note(note:schemas.NoteCreate , db: Session = Depends(get_db)):
    new_note = models.Note(title = note.title , content = note.content)
    db.add(new_note)
    db.commit()
    db.refresh(new_note)
    
    return new_note

@router.get("/", response_model=list[schemas.Note])
def get_all_notes(db:Session = Depends(get_db)):
    return db.query(models.Note).all()

@router.get("/{note_id}" , response_model=schemas.Note)
def get_note(note_id:int , db : Session = Depends(get_db)):
    note = db.query(models.Note).filter(models.Note.id == note_id).first()
    
    if not note:
        raise HTTPException(status_code=404 , detail="Note Not Found")
    
    return note

# Update Note 
@router.put("/{note_id}", response_model=schemas.Note)
def update_note(note_id:int , note : schemas.NoteUpdate , db :Session = Depends(get_db)):
    db_note = db.query(models.Note).filter(models.Note.id==note_id).first()
    if not db_note:
        raise HTTPException(status_code=400 , detail="Note Not Found")
    
    if note.title is not None:
        db_note.title = note.title
        
    if note.content is not None:
        db_note.content = note.content
        
    db.commit()
    db.refresh(db_note)
    
    return db_note

# Delete Note 
@router.delete("/{note_id}")
def delete_note(note_id:int, db : Session = Depends(get_db)):
    db_note = db.query(models.Note).filter(models.Note.id == note_id).first()
    
    if not db_note:
        raise HTTPException(status_code=400 , detail="Note Not Found")
    
    db.delete(db_note)
    db.commit()
    
    
    return {"message": "Note deleted"}
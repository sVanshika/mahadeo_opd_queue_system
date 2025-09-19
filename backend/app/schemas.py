from pydantic import BaseModel

class PatientCreate(BaseModel):
    name: str
    opd_assigned: str

class PatientOut(BaseModel):
    id: int
    name: str
    token: str
    status: str
    opd_assigned: str
    
    class Config:
        orm_mode = True

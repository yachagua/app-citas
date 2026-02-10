from pydantic import BaseModel
from datetime import date


class CitaBase(BaseModel):
    nombre: str
    email: str
    fecha: date
    hora: str
    servicio: str


class CitaCreate(CitaBase):
    pass


class Cita(CitaBase):
    id: int

    class Config:
        from_attributes = True
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from .. import crud, schemas
from ..database import get_db

router = APIRouter(
    prefix="/citas",
    tags=["Citas"]
)


@router.post("/", response_model=schemas.Cita)
def crear_cita(cita: schemas.CitaCreate, db: Session = Depends(get_db)):
    return crud.crear_cita(db, cita)


@router.get("/{fecha}", response_model=list[schemas.Cita])
def listar_citas(fecha: str, db: Session = Depends(get_db)):
    return crud.obtener_citas_por_fecha(db, fecha)
from sqlalchemy.orm import Session
from . import models, schemas


def crear_cita(db: Session, cita: schemas.CitaCreate):
    nueva_cita = models.Cita(
        nombre=cita.nombre,
        email=cita.email,
        fecha=cita.fecha,
        hora=cita.hora,
        servicio=cita.servicio
    )
    db.add(nueva_cita)
    db.commit()
    db.refresh(nueva_cita)
    return nueva_cita


def obtener_citas_por_fecha(db: Session, fecha):
    return db.query(models.Cita).filter(models.Cita.fecha == fecha).all()
from sqlalchemy import String, Text, Table, Column, ForeignKey, Integer , Float
from sqlalchemy.dialects.postgresql import JSON
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship
from datetime import datetime

class Base(DeclarativeBase):
    pass
db = SQLAlchemy(model_class=Base)

Candidature = Table(
    "Candidature",
    db.metadata,
    Column("candidat_id", ForeignKey('candidats.id'), primary_key=True),
    Column("offre_emploi_id", ForeignKey('offresEmplois.id'), primary_key=True),
    Column('date_depot', db.DateTime, default=datetime.utcnow)
)

class Candidat(db.Model):
    __tablename__= "candidats"
    id: Mapped[int] = mapped_column(primary_key=True)
    nom: Mapped[str] = mapped_column(String(100))
    email: Mapped[str] = mapped_column(String, unique=True, nullable=False)
    parcours : Mapped[str] = mapped_column(Text)
    diplome_eleve: Mapped[str] = mapped_column(String(100))
    offres_emplois: Mapped[list["OffreEmploi"]] = relationship(secondary=Candidature, back_populates="candidats")

class OffreEmploi(db.Model) :
    __tablename__= "offresEmplois"
    id: Mapped[int] = mapped_column(primary_key=True)
    titre: Mapped[str] = mapped_column(String(100), nullable=False)
    description : Mapped[str] = mapped_column(Text)
    competences: Mapped[list] = mapped_column(JSON)
    salaire:Mapped[float]=mapped_column(Float)
    candidats: Mapped[list["Candidat"]] = relationship(secondary=Candidature, back_populates="offres_emplois")
 


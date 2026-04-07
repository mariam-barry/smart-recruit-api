from flask_marshmallow import Marshmallow
from marshmallow.exceptions import ValidationError
from marshmallow import fields

ma = Marshmallow()

def is_isi_email(value: str):
    if not value.endswith("@gmail.com"):
        raise ValidationError("Cette adresse n'est pas une adresse valide pour cette application")

# Schéma d'entrée : Données candidat
class CandidatInSchema(ma.Schema):
    nom = fields.Str(required=True)
    email = fields.Email(required=True, validate=is_isi_email)
    parcours = fields.Str(required=True)
    diplome_eleve = fields.Str(required=True)

# Schéma d'entrée : Données offreEmploi
class OffreEmploiInSchema(ma.Schema):
    titre= fields.Str(required=True)
    description = fields.Str(required=True)
    competences = fields.List(fields.Str(), required=True) 
    salaire = fields.Float(required=True)

# Schéma de sortie : Représentation de la ressource candidat
class CandidatOutSchema(ma.Schema):
    id = fields.Int()
    nom = fields.Str()
    email = fields.Email()
    parcours = fields.Str()
    diplome_eleve = fields.Str()

# Schéma de sortie : Représentation de la ressource candidat
class OffreEmploiOutSchema(ma.Schema):
    id = fields.Int()
    titre= fields.Str()
    description = fields.Str()
    competences = fields.List(fields.Str())
    salaire = fields.Float()
    candidats = fields.List(fields.Nested(CandidatOutSchema))


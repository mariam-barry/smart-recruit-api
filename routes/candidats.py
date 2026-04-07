from flask import Blueprint, request, jsonify, abort
from extensions.models import db, Candidat ,OffreEmploi 
from extensions.schemas import CandidatInSchema , CandidatOutSchema
from marshmallow.exceptions import ValidationError
from sqlalchemy.exc import IntegrityError, NoResultFound
from sqlalchemy import func

candidats_bp = Blueprint('candidats', __name__)

# Endpoint permettant de créer un candidat
@candidats_bp.route('/candidates', methods=['POST'])
def create_candidat():
    # récupère les informations du candidat
    data = request.json
    # initialisation du schéma d'entrée (pour validation)
    candidat_in_schema = CandidatInSchema()
    # vérification des données par rapport aux contraintes définies sur le schéma
    try:
        validated_data = candidat_in_schema.load(data)
    except ValidationError as e:
        return jsonify({"erreur": f"L'erreur suivante s'est produite {e}"}), 400
    
    # création de l'objet
    candidat = Candidat(**validated_data)
    # persistance de l'objet en base
    try:
        db.session.add(candidat)
        db.session.commit()
    except IntegrityError as e:
        return jsonify({"erreur": f"Ce compte existe déjà"}), 409

    # initialisation du schéma de sortie (pour représentation)
    candidat_out_schema = CandidatOutSchema()
    return candidat_out_schema.dump(candidat), 201









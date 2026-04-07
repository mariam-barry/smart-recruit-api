from flask import Blueprint, request, jsonify, abort
from extensions.models import db, Candidature , OffreEmploi ,Candidat
from marshmallow.exceptions import ValidationError
from sqlalchemy.exc import IntegrityError, NoResultFound
from datetime import datetime



candidature_bp = Blueprint('candidature', __name__)
# Endpoint permettant de créer une candidature 
@candidature_bp.route('/apply', methods=['POST'])
def create_candidature():
    data = request.json
    candidat_id = data.get("candidat_id")
    offre_emploi_id = data.get("offre_emploi_id")
    try:
     candidat = db.session.get_one(Candidat, candidat_id)
    except NoResultFound:
        raise abort(404, description="Candidat does not exist") 
    try:
     offre_emploi =db.session.get_one(OffreEmploi, offre_emploi_id)
    except NoResultFound:
        raise abort(404, description="OffreEmploi does not exist")
    
    if offre_emploi in candidat.offres_emplois:
     return {"erreur": "Vous avez déjà postulé à cette offre"}, 409
        
    candidature= Candidature.insert().values(
        candidat_id = candidat.id,
        offre_emploi_id = offre_emploi.id,
        date_depot=datetime.utcnow()
        )
    db.session.execute(candidature)
    db.session.commit()
    return jsonify({"message": "Candidature créée avec succès"}), 201

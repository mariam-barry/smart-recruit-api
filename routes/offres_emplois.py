from flask import Blueprint, request, jsonify, abort
from extensions.models import db, OffreEmploi
from extensions.schemas import OffreEmploiInSchema , OffreEmploiOutSchema , CandidatOutSchema
from marshmallow.exceptions import ValidationError
from sqlalchemy.exc import IntegrityError , NoResultFound
from services.ai_service import analyze_match

offres_emplois_bp = Blueprint('offres_emplois', __name__)

@offres_emplois_bp.route('/offers', methods=['POST'])
def create_candidat():
    # récupère les informations de l offre
    data = request.json
    # initialisation du schéma d'entrée (pour validation)
    offre_in_schema = OffreEmploiInSchema()
    # vérification des données par rapport aux contraintes définies sur le schéma
    try:
        validated_data =  offre_in_schema.load(data)
    except ValidationError as e:
        return jsonify({"erreur": f"L'erreur suivante s'est produite {e}"}), 400
    
    # création de l'objet
    offre = OffreEmploi(**validated_data)
    # persistance de l'objet en base
    try:
        db.session.add(offre)
        db.session.commit()
    except IntegrityError as e:
        return jsonify({"erreur": f"cette offre existe déjà"}), 409

    # initialisation du schéma de sortie (pour représentation)
    candidat_out_schema = OffreEmploiOutSchema()
    return candidat_out_schema.dump(offre), 201

## la liste des candidats d une offre
@offres_emplois_bp.route('/offers/<int:id>/candidates', methods = ['GET'])
def get_candidats_offer(id):
    try:
        offer = db.session.get_one(OffreEmploi, id)
    except NoResultFound:
        raise abort(404, description="OffreEmploi does not exist")
    
    candidats = offer.candidats  

    candidat_out_schema = CandidatOutSchema(many=True)
    return candidat_out_schema.dump(candidats), 200

#partie gemini
@offres_emplois_bp.route("/offers/<int:id>/analyze-match", methods=["POST"])
def analyze_offer_match(id):
    # recuperation de l offre
    try:
        offer = db.session.get_one(OffreEmploi, id)
    except NoResultFound:
        raise abort(404, description="OffreEmploi does not exist")
    # recuperation du parcous bio
    data = request.json
    parcours = data.get('parcours')
    if not parcours :
       return jsonify({"error": "parcours du candidat manquant"}), 400
    
    try:
        result = analyze_match(offer.description, parcours)
        return jsonify(result), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

    


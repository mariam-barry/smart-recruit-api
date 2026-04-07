import json
from flask import Flask, render_template, jsonify
from extensions.models import db
from extensions.migrations import migrate
from extensions.schemas import ma
from routes.candidats import candidats_bp
from routes.offres_emplois import offres_emplois_bp
from routes.candidature import candidature_bp
from dotenv import load_dotenv
import os

# création de l'application depuis la classe Flask
app = Flask(__name__)
load_dotenv()
app.config['SQLALCHEMY_DATABASE_URI'] = (
    f"postgresql+psycopg2://{os.getenv('DB_USER')}:{os.getenv('DB_PASSWORD')}"
    f"@{os.getenv('DB_HOST')}:{os.getenv('DB_PORT')}/{os.getenv('DB_NAME')}"
)
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False



# initialisation des extensions
db.init_app(app)
migrate.init_app(app, db)
ma.init_app(app)

# enregistrement des blueprints et disponibilité des routes associées à la ressource candidat
app.register_blueprint(candidats_bp)
app.register_blueprint(offres_emplois_bp)
app.register_blueprint(candidature_bp)

# définition de la route de base /
@app.route("/")
def index():
    return render_template("index.html")

# Gestion d'exceptions
# ressource non trouvée
@app.errorhandler(404)
def not_found_handler(error):
    return jsonify({
        "status": 404,
        "message": str(error)
    }), 404

# erreur serveur
@app.errorhandler(500)
def internal_error_handler(error):
    return jsonify({
        "status": 500,
        "message": str(error)
    }), 500

# service indisponible
@app.errorhandler(503)
def internal_server_error_handler(error):
    return jsonify({
        "status": 503,
        "message": str(error)
    }), 503




# elle vérifie si l'application est lancée en tant que module / script
if __name__ == '__main__':
    app.run("0.0.0.0", 5000, debug=True)




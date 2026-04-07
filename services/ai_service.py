
import os
import json
import requests
from dotenv import load_dotenv

load_dotenv()



def analyze_match(offer_description: str, candidate_bio: str):
    api_key = os.getenv("AI_MATCHING_SERVICE")
    
    if not api_key:
        return {"error": "Clé API introuvable dans le .env"}, 500

    model_url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent"

    prompt = f"""
    Analyse la compatibilité entre cette offre d'emploi et ce candidat.
    
    OFFRE : {offer_description}
    CANDIDAT : {candidate_bio}
    
    Réponds EXCLUSIVEMENT sous forme d'un objet JSON valide avec les clés :
      - 'score' (nombre entre 0 et 100)
      - 'justification' (texte explicatif)
    """

    payload = {
        "contents": [{"parts": [{"text": prompt}]}]
    }

    try:
        response = requests.post(
            f"{model_url}?key={api_key}",
            headers={"Content-Type": "application/json"},
            json=payload,
            timeout=15
        )

        if response.status_code != 200:
            return {
                "error": f"Erreur API ({response.status_code})",
                "details": response.text
            }

        data = response.json()
        raw_text = data["candidates"][0]["content"]["parts"][0]["text"].strip()

        if "```json" in raw_text:
            raw_text = raw_text.split("```json")[1].split("```")[0].strip()
        elif "```" in raw_text:
            raw_text = raw_text.split("```")[1].split("```")[0].strip()

        return json.loads(raw_text)

    except json.JSONDecodeError:
        return {"error": "Impossible de décoder la réponse JSON du modèle", "raw_text": raw_text}
    except Exception as e:
        return {"error": f"Erreur technique : {str(e)}"}



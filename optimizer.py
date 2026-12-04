import google.generativeai as genai
import os 
from dotenv import load_dotenv

load_dotenv()
api_key=os.getenv("GEMINI_API_KEY")

def optimize_bullet(bullet):
    #Configurer l'API avec la clé d'API
    genai.configure(api_key=api_key)
    #Créer une instance du modèle génératif
    model = genai.GenerativeModel("gemini-3.8-flash")
    #Generer une version optimisée du bullet point
    prompt = (
        "You are a professional resume writer. Improve the following resume bullet point "
        "to make it more impactful. Use strong action verbs and keep every fact from the "
        "original. Never invent numbers, metrics, tools or results: keep the figures that "
        "are given, and where a figure would help but is missing, insert a placeholder "
        "such as [X%] or [N users] for the user to fill in. "
        "Return ONLY the improved bullet point, nothing else, no explanation. "
        "Bullet point: " + bullet
    )
    response = model.generate_content(prompt)
    #Retourner le texte de la réponse
    return response.text

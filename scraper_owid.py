import requests
import pandas as pd
from bs4 import BeautifulSoup

print("🔄 Scraping Our World in Data en cours...")

# URL directe du dataset complet (tous les pays, toutes les années)
urls = {
    "production_petrole": "https://ourworldindata.org/grapher/oil-production-by-country.csv",
    "production_gaz": "https://ourworldindata.org/grapher/gas-production-by-country.csv",
    "consommation_energie": "https://ourworldindata.org/grapher/primary-energy-cons.csv"
}

headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}

for nom, url in urls.items():
    try:
        response = requests.get(url, headers=headers)
        # Lire le CSV directement depuis l'URL
        from io import StringIO
        df = pd.read_csv(StringIO(response.text))
        
        # Sauvegarder
        fichier = f"data/owid_{nom}.csv"
        df.to_csv(fichier, index=False, encoding="utf-8")
        print(f"✅ Sauvegardé : {fichier} ({len(df)} lignes)")
        print(df.head(3))
        print("---")
    except Exception as e:
        print(f"❌ Erreur pour {nom}: {e}")
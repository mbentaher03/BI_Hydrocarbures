import requests
import pandas as pd
# remplacer OPEC.org par statista.com ou mieux encore l'API publique de la Banque Mondiale qui donne les mêmes données (production, réserves, consommation par pays) sans blocage.
print("🔄 Scraping Banque Mondiale (données pétrole mondial) en cours...")

# API Banque Mondiale - données mondiales hydrocarbures
indicateurs = {
    "production_petrole": "EG.ELC.PETR.ZS",      # Production électricité from pétrole
    "consommation_energie": "EG.USE.PCAP.KG.OE",  # Consommation énergie par habitant
    "importation_energie": "EG.IMP.CONS.ZS",       # Importations d'énergie
    "rente_petrole": "NY.GDP.PETR.RT.ZS",          # Rente pétrolière (% GDP) par pays
}

tous_les_pays = "all"  # Tous les pays du monde

for nom, code in indicateurs.items():
    url = f"https://api.worldbank.org/v2/country/{tous_les_pays}/indicator/{code}?format=json&per_page=20000&mrv=20"
    
    try:
        response = requests.get(url)
        data = response.json()
        
        # Extraire les données
        records = []
        for item in data[1]:
            records.append({
                "Pays": item["country"]["value"],
                "Code_Pays": item["countryiso3code"],
                "Annee": item["date"],
                "Valeur": item["value"],
                "Indicateur": nom
            })
        
        df = pd.DataFrame(records)
        df = df.dropna(subset=["Valeur"])  # Supprimer les lignes vides
        
        fichier = f"data/worldbank_{nom}.csv"
        df.to_csv(fichier, index=False, encoding="utf-8")
        print(f"✅ Sauvegardé : {fichier} ({len(df)} lignes, {df['Pays'].nunique()} pays)")
        
    except Exception as e:
        print(f"❌ Erreur pour {nom}: {e}")

print("\n🎉 Scraping Banque Mondiale terminé !")
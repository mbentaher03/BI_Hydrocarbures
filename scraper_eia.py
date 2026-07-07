import requests
import pandas as pd

API_KEY = "8f8ddc2a4db4fb0638f3a283966a48b0"

print("🔄 Scraping EIA API en cours...")

def fetch_eia(url, nom):
    response = requests.get(url)
    data = response.json()
    if "error" in data:
        print(f"❌ Erreur API pour {nom}: {data['error']['message']}")
        return None
    if "response" not in data:
        print(f"❌ Structure inattendue pour {nom}: {data}")
        return None
    return data["response"]["data"]

# ── 1. Prix Brent mensuel ──────────────────────────────────────
url_brent = f"https://api.eia.gov/v2/petroleum/pri/spt/data/?api_key={API_KEY}&frequency=monthly&data[0]=value&facets[series][]=RBRTE&sort[0][column]=period&sort[0][direction]=desc&length=200"
items = fetch_eia(url_brent, "Prix Brent")
if items:
    df = pd.DataFrame([{"Date": i["period"], "Prix_Brent_USD_Baril": i["value"]} for i in items])
    df.to_csv("data/eia_prix_brent.csv", index=False, encoding="utf-8")
    print(f"✅ Prix Brent : {len(df)} lignes")
    print(df.head(3))

# ── 2. Production mondiale par pays ───────────────────────────
url_prod = f"https://api.eia.gov/v2/international/data/?api_key={API_KEY}&frequency=annual&data[0]=value&facets[activityId][]=1&facets[productId][]=53&facets[unit][]=TBPD&sort[0][column]=period&sort[0][direction]=desc&length=500"
items2 = fetch_eia(url_prod, "Production mondiale")
if items2:
    df2 = pd.DataFrame([{"Annee": i["period"], "Pays": i.get("countryRegionName",""), "Production_TBPD": i["value"]} for i in items2])
    df2.dropna(subset=["Production_TBPD"]).to_csv("data/eia_production_mondiale.csv", index=False, encoding="utf-8")
    print(f"✅ Production mondiale : {len(df2)} lignes")
    print(df2.head(3))

# ── 3. Consommation mondiale par pays ─────────────────────────
url_conso = f"https://api.eia.gov/v2/international/data/?api_key={API_KEY}&frequency=annual&data[0]=value&facets[activityId][]=2&facets[productId][]=53&facets[unit][]=TBPD&sort[0][column]=period&sort[0][direction]=desc&length=500"
items3 = fetch_eia(url_conso, "Consommation mondiale")
if items3:
    df3 = pd.DataFrame([{"Annee": i["period"], "Pays": i.get("countryRegionName",""), "Consommation_TBPD": i["value"]} for i in items3])
    df3.dropna(subset=["Consommation_TBPD"]).to_csv("data/eia_consommation_mondiale.csv", index=False, encoding="utf-8")
    print(f"✅ Consommation mondiale : {len(df3)} lignes")
    print(df3.head(3))

print("\n🎉 Scraping EIA terminé !")
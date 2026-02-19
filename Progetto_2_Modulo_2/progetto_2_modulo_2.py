import pandas as pd
import numpy as np
import json
import random
from datetime import datetime, timedelta

# ==========================================
# PARTE 1: CREAZIONE DEI DATASET (Simulazione)
# ==========================================
# In questa sezione generiamo i file di partenza come se fossero dati grezzi forniti dal sistema.

print("--- PARTE 1: Generazione dei Dataset ---")

# 1. Prodotti (JSON) - 20 prodotti
categorie = ["Elettronica", "Abbigliamento", "Casa", "Sport"]
fornitori = ["Fornitore A", "Fornitore B", "Fornitore C"]
prodotti_list = []

for i in range(1, 21):
    prodotto = {
        "ProdottoID": i,
        "Nome": f"Prodotto_{i}",
        "Categoria": random.choice(categorie),
        "Fornitore": random.choice(fornitori),
        "Prezzo": round(random.uniform(10, 500), 2) # Prezzo random tra 10 e 500 euro
    }
    prodotti_list.append(prodotto)

with open('prodotti.json', 'w') as f:
    json.dump(prodotti_list, f, indent=4)
print("Creato: prodotti.json")

# 2. Clienti (CSV) - 5.000 clienti
regioni = ["Nord", "Sud", "Centro", "Isole"]
segmenti = ["Consumer", "Corporate", "Home Office"]
clienti_data = {
    "ClienteID": range(1, 5001),
    "Regione": [random.choice(regioni) for _ in range(5000)],
    "Segmento": [random.choice(segmenti) for _ in range(5000)]
}
clienti_df = pd.DataFrame(clienti_data)
clienti_df.to_csv('clienti.csv', index=False)
print("Creato: clienti.csv")

# 3. Ordini (CSV) - 100.000 righe
# Generiamo date random nell'anno 2023
start_date = datetime(2023, 1, 1)
end_date = datetime(2023, 12, 31)
days_range = (end_date - start_date).days

ordini_data = {
    "ClienteID": [random.randint(1, 5000) for _ in range(100000)],
    "ProdottoID": [random.randint(1, 20) for _ in range(100000)],
    "Quantità": [random.randint(1, 10) for _ in range(100000)],
    "DataOrdine": [start_date + timedelta(days=random.randint(0, days_range)) for _ in range(100000)]
}
ordini_df = pd.DataFrame(ordini_data)
ordini_df.to_csv('ordini.csv', index=False)
print("Creato: ordini.csv (100k righe)")
print("-" * 50)


# ==========================================
# PARTE 2: CARICAMENTO E UNIFICAZIONE
# ==========================================
print("\n--- PARTE 2: Caricamento e Merge ---\n")

# Leggiamo i file appena creati
ordini = pd.read_csv('ordini.csv')
prodotti = pd.read_json('prodotti.json')
clienti = pd.read_csv('clienti.csv')

# Uniamo gli ordini con i prodotti (basandoci su ProdottoID)
# Questo aggiunge le info del prodotto (Categoria, Fornitore, Prezzo) ad ogni ordine
df_unificato = ordini.merge(prodotti, on="ProdottoID", how="left")

# Uniamo il risultato con i clienti (basandoci su ClienteID)
# Questo aggiunge Regione e Segmento ad ogni ordine
df_unificato = df_unificato.merge(clienti, on="ClienteID", how="left")

print(f"Dataset unificato creato! Shape: {df_unificato.shape}")
print(f"Colonne: {list(df_unificato.columns)}")
print(df_unificato.head()) # Vediamo le prime righe
print("-" * 50)


# ==========================================
# PARTE 3: OTTIMIZZAZIONE MEMORIA E DATI
# ==========================================
print("\n--- PARTE 3: Ottimizzazione ---\n")

# Contiamo la memoria PRIMA
memoria_iniziale = df_unificato.memory_usage(deep=True).sum() / 1024**2
print(f"Memoria iniziale: {memoria_iniziale:.2f} MB")

# 1. Convertiamo la data in formato datetime (più leggero e utile per le analisi)
df_unificato['DataOrdine'] = pd.to_datetime(df_unificato['DataOrdine'])

# 2. Downsizing dei tipi di dato (Downcasting)
# Se abbiamo dati interi, non serve usare int64 (grande), usiamo int32 o int16
df_unificato['Quantità'] = df_unificato['Quantità'].astype('int16')
df_unificato['ProdottoID'] = df_unificato['ProdottoID'].astype('int8')
df_unificato['ClienteID'] = df_unificato['ClienteID'].astype('int16')

# 3. Ottimizzazione Stringhe con 'category'
# Per colonne che hanno pochi valori ripetuti (es. Regione, Categoria), 'category' è molto più leggero di 'object'
colonne_categorie = ['Regione', 'Segmento', 'Categoria', 'Fornitore', 'Nome']
for col in colonne_categorie:
    df_unificato[col] = df_unificato[col].astype('category')

# Contiamo la memoria DOPO
memoria_finale = df_unificato.memory_usage(deep=True).sum() / 1024**2
print(f"Memoria ottimizzata: {memoria_finale:.2f} MB")
print(f"Risparmio: {memoria_iniziale - memoria_finale:.2f} MB ({(1 - memoria_finale/memoria_iniziale)*100:.1f}% in meno)")
print("-" * 50)


# ==========================================
# PARTE 4: COLONNE CALCOLATE E FILTRI
# ==========================================
print("\n--- PARTE 4: Calcoli e Filtri ---\n")

# Creiamo la nuova colonna: Prezzo * Quantità
df_unificato['ValoreTotale'] = df_unificato['Prezzo'] * df_unificato['Quantità']

print("Colonna 'ValoreTotale' creata.")
print(f"Valore medio ordine: {df_unificato['ValoreTotale'].mean():.2f} €")

# FILTRO: Ordini con ValoreTotale > 100
# Creiamo un nuovo DataFrame solo con questi ordini "importanti"
ordini_importanti = df_unificato[df_unificato['ValoreTotale'] > 100]

print(f"\nNumero ordini totali: {len(df_unificato)}")
print(f"Numero ordini con valore > 100€: {len(ordini_importanti)}")

# Esempio di analisi veloce su dati filtrati
print("\nRiepilogo Top Clienti per Ordini Importanti:")
print(ordini_importanti.groupby('Segmento', observed=True)['ValoreTotale'].sum())

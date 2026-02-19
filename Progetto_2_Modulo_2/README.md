Progetto #2 - Analisi vendite realistica

Questo progetto simula il lavoro quotidiano di un Data Analyst in un contesto di e-commerce. L'obiettivo è dimostrare la capacità di:

Integrare dati da fonti multiple (CSV e JSON)
Ottimizzare le prestazioni e l'uso della memoria
Applicare trasformazioni e filtri sui dati
Ricavare informazioni di business utili

==================================================================================================================================
Il dataset contiene i dati di vendita di quattro prodotti elettronici (Laptop, Mouse, Tastiera, Monitor) relativi ai primi mesi del 2024.
==================================================================================================================================

==================================================================================================================================
Struttura dei Dataset
==================================================================================================================================
ordini.csv:     100.000 ordini con ClienteID, ProdottoID, Quantità, DataOrdine
prodotti.json:  20 prodotti con ID, Nome, Categoria, Fornitore, Prezzo
clienti.csv:    5.000 clienti con ClienteID, Regione, Segmento

==================================================================================================================================
Parte 1: Generazione Dataset
==================================================================================================================================

- Creazione di 100.000 ordini realistici
- Creazione di 20 prodotti con categorie e fornitori
- Creazione di 5.000 clienti con regioni e segmenti

Note: 
- I dati sono generati casualmente a scopo dimostrativo
- I prezzi variano tra 10€ e 500€
- Le date sono nell'anno 2023
- Il codice è commentato per facilitare la comprensione

==================================================================================================================================
Parte 2: Unificazione Dati
==================================================================================================================================

- Merge degli ordini con i prodotti (via ProdottoID)
- Merge del risultato con i clienti (via ClienteID)
- Output: DataFrame unificato con tutte le informazioni

==================================================================================================================================
Parte 3: Ottimizzazione
==================================================================================================================================

- Conversione dei tipi di dato (downcasting int → int8/int16)
- Ottimizzazione stringhe con tipo category
- Risparmio memoria: ~94%

==================================================================================================================================
Parte 4: Analisi e Filtri
==================================================================================================================================

- Creazione colonna ValoreTotale = Prezzo × Quantità
- Filtro ordini con valore > 100€
- Aggregazioni per segmento clienti

==================================================================================================================================
Guida all'Esecuzione
==================================================================================================================================
1. Requisiti di Sistema
Python 3.xx
2. Installazione Dipendenze
utilizzare la seguente stringa all'interno della powershell o dell'ambiente virtuale creato per il progetto
pip install pandas numpy

==================================================================================================================================
Esecuzione degli Esercizi
==================================================================================================================================
Esegui lo script:

python progetto_2_modulo_2.py
==================================================================================================================================

Progetto svolto da: Tiziano Russo
Corso: M2 Python per Data Science (Master in Python, AI & Machine Learning)

import pandas as pd

# 1. Wir erstellen fiktive Daten (wie ein Wörterbuch in Python)
# Stell dir vor, das sind Daten, die wir berechnet oder aus einer Datenbank geholt haben.
daten = {
    'Mitarbeiter': ['Anna Müller', 'Thomas Berg', 'Lisa S.', 'Michael K.', 'Martin'],
    'Abteilung': ['Einkauf', 'IT', 'Buchhaltung', 'Einkauf', 'Management'],
    'Umsatz': [5000, 230, 12500, 4200, 8000],
    'Stadt': ['Wien', 'Graz', 'Linz', 'Wien', 'Geistthal']
}

# 2. Wir laden diese Daten in den "Pandas-Motor" (genannt DataFrame)
# Ein DataFrame ist im Prinzip eine programmierbare Excel-Tabelle im Arbeitsspeicher.
tabelle = pd.DataFrame(daten)


#2.5 Wir fügen eine neue Spalte hinzu
tabelle['Steuer'] = tabelle['Umsatz'] * 0.20

# 3. Wir zeigen die Tabelle kurz im Terminal an
print("--- Vorschau der Daten ---")
print(tabelle)

# 4. Der magische Moment: Wir speichern das als echte Excel-Datei
# index=False sorgt dafür, dass wir keine unnötige Nummerierung (0, 1, 2...) in Excel haben.
dateiname = "umsatz_bericht.xlsx"
tabelle.to_excel(dateiname, index=False)

print(f"\nErfolg! Die Datei '{dateiname}' wurde erstellt.")
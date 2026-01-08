def price_formating(a):
    """
    Bereinigt einen Preis-String und wandelt ihn in eine Gleitkommazahl um.
    """
    # Zeichen entfernen und Komma anpassen
    clean_string = a.replace("€", "").replace("Euro", "").replace(",--", ".00").replace(",", ".").strip()
    return float(clean_string)

# Unsere Daten
rohdaten = ["450 €", "150 Euro", "€ 80,--", "320"]
bereinigte_daten = []

# Schleife
for i in rohdaten:
    sauberer_preis = price_formating(i)
    bereinigte_daten.append(sauberer_preis)

# Ergebnis
gesamt_summe = sum(bereinigte_daten)
print(f"Gesamtsumme: {gesamt_summe:.2f} €")
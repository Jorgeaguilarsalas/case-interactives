# Flottenmodelle – interaktive Beispiele

Zwei eigenständige Seiten im Design der Europcar-Präsentation, zusammengeführt in `index.html` (Umschalter A/B oben).

| Datei | Inhalt |
|---|---|
| `milp.html` | A · Prognose (multiple lineare Regression, im Browser geschätzt aus 16 illustrativen Wochen) → Flottenbedarf (Reserve, Verfügbarkeit) → MILP-Simulation (Transfer City→Flughafen, Leasing-Pakete à 10, Bestellfixkosten; alle Kombinationen sichtbar geprüft) → Modellformulierung |
| `tco.html` | B · TCO je Fahrzeug, optimale Haltedauer (Ø-Ergebnis vs. Monatsbeitrag) und Vergleich der Beschaffungsformen At-Risk, Buyback (Rückgabefenster, vereinbarter Wertverlust, Kilometerlimit) und Leasing (Rate, Laufzeit, Restraten bei vorzeitiger Rückgabe, Mehrkilometer) |

Alle Zahlen sind synthetisch bzw. Annahmen – keine Europcar-Daten. Methodischer Vorschlag, keine Beschreibung interner Systeme.

Standardwerte: Szenario A ergibt 10 Transfers + 2 Leasing-Pakete (+2.500 €); Szenario B (Nachfrage 115) 10 Transfers, kein Leasing (+1.800 €). TCO: At-Risk optimal nach 21 Monaten (Ø 148 €/Monat), Buyback 6 Monate (135 €), Leasing 20 Monate (109 €).

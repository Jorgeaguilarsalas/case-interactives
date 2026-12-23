# Flottenmodelle – interaktive Beispiele

Zwei eigenständige Seiten im Design der Europcar-Präsentation, zusammengeführt in `index.html` (Umschalter A/B oben).

| Datei | Inhalt |
|---|---|
| `milp.html` | A · Prognose (multiple lineare Regression, im Browser geschätzt aus 16 illustrativen Wochen) → Flottenbedarf (Reserve, Verfügbarkeit) → MILP-Simulation (Transfer City→Flughafen, Leasing-Pakete à 10, Bestellfixkosten; alle Kombinationen sichtbar geprüft) → Modellgüte (Trainingsfehler, LOOCV, Holdout KW 29–30, Baseline, 95-%-Konfidenzintervalle) → Entscheidungsprotokoll (begründete manuelle Korrektur, Vier-Augen-Freigabe, Plausibilitätsprüfung, Export als JSON oder PDF) → Modellformulierung |
| `tco.html` | B · TCO je Fahrzeug, optimale Haltedauer (Ø-Ergebnis vs. Monatsbeitrag) und Vergleich der Beschaffungsformen At-Risk, Buyback (Rückgabefenster, vereinbarter Wertverlust, Kilometerlimit) und Leasing (Rate, Laufzeit, Restraten bei vorzeitiger Rückgabe, Mehrkilometer) |

Alle Zahlen sind synthetisch bzw. Annahmen – keine Europcar-Daten. Methodischer Vorschlag, keine Beschreibung interner Systeme.

Standardwerte: Szenario A ergibt 10 Transfers + 2 Leasing-Pakete (+2.500 €); Szenario B (Nachfrage 115) 10 Transfers, kein Leasing (+1.800 €). TCO: At-Risk optimal nach 21 Monaten (Ø 148 €/Monat), Buyback 6 Monate (135 €), Leasing 20 Monate (109 €).

## Notebook

`notebook/Nachfrageprognose_Interpretierbarkeit.ipynb` (ausgeführt; HTML-Fassung daneben, Erzeugung mit `build_nb.py`): Daten, Pearson und normalisierte Mutual Information, Paarplots, Modellvergleich (lineare Regression, Ridge, Lasso, Entscheidungsbaum, Random Forest, SVM; LOOCV und Holdout KW 29–30 gegen Baseline), OLS mit Konfidenzintervallen, Weight Plot, Effect Plot, Einzelprognose 130/80, Residuen, Ist gegen Prognose, standardisierte Koeffizienten, Lasso-Pfad, Permutation Importance. Läuft in Google Colab ohne Zusatzinstallation.

## Änderungen

- 2026-12-23 · Notebook zur Interpretierbarkeit der Nachfrageregression ergänzt.

- 2026-12-22 · `milp.html`: Kasten „Modellgüte“ – WAPE 2,3 % (Training), 3,4 % (LOOCV), 3,4 % (KW 29–30), Baseline 15,2 %, Faktor 4,5; Koeffizienten mit Standardfehler und 95-%-Intervall. Werte im Browser berechnet und mit Python gegengeprüft.
- 2026-12-22 · `milp.html`: „Entscheidungsprotokoll“ – Planwerte mit Pflichtbegründung bei Abweichung von der Prognose, Ersteller ≠ Freigeber, Warnung bei > 15 % Abweichung von vergleichbaren Wochen und bei Event-Effekt, Daten- und Modellversion (Hash), Export als JSON und Druck/PDF.
- 2026-12-09 · Erstfassung: Prognose → Flottenbedarf → MILP; TCO & Lifecycle (At-Risk, Buyback, Leasing).

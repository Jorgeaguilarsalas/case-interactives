# Vermietcheck – Konzeptentwurf (Counter decision screen)

Concept mock-up prepared for Jorge's Europcar R2 interview (09.12.2026). **Neutral product, fictional data — not an existing system of any rental company; no third-party branding.**

Live: https://jorgeaguilarsalas.github.io/case-interactives/vermietcheck-konzept/

## What it shows
A station manager at the counter picks a vehicle, enters the rental request and reads a traffic-light verdict:

- **Vehicle list** (5 cars, three contract types) with the verdict and contribution per day for the current request.
- **Vehicle card**: side-view illustration, plate, status, fuel, parking spot.
- **Request**: rental days, expected km per day (Stadt 80 / Standard 150 / Reise 250 / Langstrecke 400), net daily price, damage-risk segment, one-way.
- **Verdict**: risk-adjusted contribution per additional rental day (*risikoadjustierter Deckungsbeitrag je zusätzlichem Miettag*), contribution of the booking, minimum price per day, hints, largest driver, recommendation and a better-suited alternative car ("Fahrzeug wechseln").
- **Calculation** of the booking (only incremental costs and risks), **contract** panel (buyback / at-risk / leasing with km and time meters), **condition**, and **vehicle total** (full-cost view: utilisation, cost per rental day, average daily revenue).

## Logic (assumptions of the mock-up)
- Usage costs per rental day: cleaning/transfer/commission 7.90 €, maintenance 3.90 €, expected net damage 2.20 € (elevated 8.00 €).
- Buyback: km within the limit are covered by the buyback price; 0.20 € per km over the limit; return after the window: 300 € fee.
- At-risk: market value loss 0.06 € per km.
- Leasing (Kilometerleasing): 0 € within the km allowance; 0.12 € per km above; 20 € per day after contract end.
- One-way: 90 € return transfer. Traffic light: green ≥ 15 €/day, amber 0–15 €, red < 0 €.

Default request (5 days × 250 km, 45 €/day): HH FD 1021 +31 €/day · 1034 +13 €/day (450 km over the buyback limit) · 1047 −67 €/day (over the limit and return after the window) · 1052 +16 €/day (at-risk km value loss) · 1068 +31 €/day.

## v2 (6 Dec 2026) — expert-panel audit applied
- **Eligibility before economics:** hard rules (gearbox mismatch, conflicting follow-up reservation, incomplete contract data) block the economic recommendation; soft checks (return after buyback window, at-risk remarketing date affected, end after lease end, km reserve below 40 km/day) show "Prüfen". Blocked cars are not rated.
- **Request first, exact total km:** order Mietanfrage → eligible vehicles ranked by contribution → decision → details; total-km input (presets only as shortcuts, km/day derived); gearbox filter.
- **Verdict as a short answer:** "Hoher / Geringer / Negativer Zusatzbeitrag" with "Wirtschaftlicher Hinweis, keine Buchungsfreigabe", €/day, a one-line sum (e.g. 225 € Erlös − 70 € Nutzung − 90 € Mehrkilometerkosten = +65 €), the main additional factor, "Rechnerischer Nullbeitragspreis" (covers only modelled incremental costs), km bar "Nach dieser Anmietung: 30.450 / 30.000 km", planned end vs contract dates.
- **Buyback km within the limit:** "Keine unmittelbare Mehrkilometergebühr – verbraucht X km der Reserve", not "zero cost".
- **Governance:** example threshold labelled, parameter version shown, "Schadenkostenszenario" labelled as demo assumption; alternative only among eligible cars; negative contribution allows an exception only with a mandatory reason; decisions and exceptions logged (demo).
- **States:** loading, error with retry, not available, not ratable, confirmation, exception, log.
- **Accessibility and colour:** status colours only on labelled states (icon + text), money bars blue/grey, darker greens/ambers/reds for AA text contrast, control borders ≥ 3:1, one concise live announcement, 44 px controls, bottom summary on phones; car illustration reduced to a neutral thumbnail.
- Details folded: calculation, contract and condition, historical vehicle figures, logic and parameters (incl. what is not modelled: opportunity cost of later bookings, network/season effects, dynamic pricing).

## v3 (6 Dec 2026) — comparative audit v1 → v2 applied (score 2.14 → 3.29; approved as interview concept)
- One-line sum shows every item with two decimals and reconciles to the cent (e.g. 315,00 € − 138,60 € − 240,00 € = −63,60 €).
- Demo states "Lädt"/"Fehler" also remove figures and rankings from the vehicle list ("Bewertung derzeit nicht verfügbar") and are announced immediately.
- Cars with a "Prüfen" warning can only be selected after ticking "Prüfhinweis gelesen und mit Disposition geklärt"; the acknowledgement is logged (demo).
- Labels: "Höchster Sonderkostenposten"; alternative "Höherer Zusatzbeitrag (– Eignung prüfen)"; "Demo-Verfügbarkeit"; exception note "Demo: keine echten Rollenrechte, Protokoll wird nicht gespeichert".
- Accessibility: vehicle cards with ≥ 3:1 borders, focus moves to the confirmation or log after actions, total-km input validated (0–20,000 km) with message.
- Note that HH FD 1034 is preselected on purpose to show the Mehrkilometer effect.

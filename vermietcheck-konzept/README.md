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

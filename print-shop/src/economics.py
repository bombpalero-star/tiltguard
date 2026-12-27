"""Contribution per product from print_report.json. Prices are hypotheses, not market data."""
import json, re, os
R = {r["name"]: r for r in json.load(open(os.path.join(os.path.dirname(__file__), "..", "print_report.json")))}
KG, WASTE, KWH, KW, FEE, PACK = 20, 1.10, .25, .10, .12, 1.5      # EUR/kg, failed prints, EUR/kWh, kW, marketplace share, EUR packaging
PRICE = {"01": ("Saulė – LED žibintas", 22), "02": ("Žaltys – vaza (spiral)", 28), "03": ("Rasa – savilaistis vazonas", 32), "04": ("Kopos – padėklas", 22), "05": ("Raštai – 6 padėkliukai + dėklas", 29),
         "06": ("Vėtrungė", 25), "07": ("Sodas – 3 žaisliukai", 15), "08": ("Eglė – papuošalų medis", 28), "09": ("Skrynelė su dangteliu", 25), "10": ("Žalčių raktinė", 18), "11": ("Žirgeliai – namo numeris", 39)}
def h(t): return sum(int(n)*{"d": 24, "h": 1, "m": 1/60, "s": 1/3600}[u] for n, u in re.findall(r"(\d+)([dhms])", t))
rows = []
for k, (n, p) in PRICE.items():
    q = [r for m, r in R.items() if m.startswith(k) and (k != "02" or "SPIRAL" in m)]
    g, t = sum(r["grams"] for r in q), sum(h(r["time"]) for r in q); c = g/1000*KG*WASTE+t*KW*KWH+PACK; m = p*(1-FEE)-c
    rows.append((m/t, f"| {k} | {n} | {g:.0f} g | {t:.1f} h | {p} € | {c:.1f} € | {m:.0f} € | **{m/t:.1f} €** |"))
print("| Nr. | Produktas | Gijos | Laikas | Kaina (hipotezė) | Savikaina | Lieka | Lieka per spausdinimo val. |\n|---|---|---|---|---|---|---|---|")
print("\n".join(r for _, r in sorted(rows, reverse=True)))

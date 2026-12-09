# betrkv-catalog

Maschinenlesbarer Katalog aller 17 Betriebskostenarten nach **§ 2 BetrKV** plus Python- und JavaScript-Prüffunktionen für typische nicht umlagefähige Kostenarten (**§ 1 Abs. 2 BetrKV**, **§ 556 BGB**).

Web-Anwendungen für die komplette Abrechnung und Verwaltung:
- [VermieterHeld](https://vermieterheld.moersbergerit.de/) – Nebenkostenabrechnung, Anlage V und Kaution für private Vermieter
- [VerwalterHeld](https://verwalterheld.moersbergerit.de/) – Laufende Mieteingänge, Rückstände, Mahnwesen und Betriebskosten (1 bis 50 Einheiten)
- [ImmoHeld](https://immoheld.moersbergerit.de/) – Haus- und Wohnungsverkauf ohne Makler

*Hinweis: Technische Prüfhilfe nach den Grundregeln der BetrKV – ersetzt keine Rechts- oder Steuerberatung und prüft keinen individuellen Mietvertrag.*

## Python-Beispiel

```python
from betrkv import classify_cost_item, non_allocable_sum

print(classify_cost_item("Hausverwaltung Grundhonorar"))
# {'status': 'non_allocable', 'reason': 'Verwaltungskosten sind nicht umlagefähig (§ 1 Abs. 2 Nr. 1 BetrKV).'}

items = [
    {"name": "Grundsteuer", "amount": 640.00},
    {"name": "Instandhaltungsrücklage", "amount": 1200.00},
    {"name": "Reparatur Heizungspumpe", "amount": 385.50},
]
print(non_allocable_sum(items))  # 1585.5
```

## JavaScript-Beispiel (ESM)

```js
import { classifyCostItem, nonAllocableSum } from "./betrkv.mjs";

console.log(classifyCostItem("Reparatur Dachrinne"));
```

## Tests ausführen

```bash
python3 -m unittest discover -s tests
node --test tests/test_betrkv.mjs
```

## Lizenz

MIT – siehe [`LICENSE`](LICENSE).

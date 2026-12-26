# Mein Edelmetall

Kleine Web-App: zeigt den aktuellen Wert von Gold- und Silbermünzen und Silberbarren nach dem besten Ankaufspreis auf gold.de.

## Posten
- Maple Leaf 1 oz: Gold, Silber
- Silberbarren: Fiji Münzbarren 15 kg, 5 kg und 1 kg, Cook Islands Münzbarren 5 kg, Silberbarren 15 kg
- Krügerrand 1 oz: Gold, Silber

## Bedienung
- Anzahl mit − und + oder per Zahl eintragen, der Gesamtwert steht oben.
- „Aktualisieren“ lädt den neuesten gespeicherten Kursstand.
- Die Fingerabdruck-Sperre lässt sich unten ein- und ausschalten.
- Die Mengen bleiben nur auf dem Gerät und stehen nicht in diesem Repository.

## Kurse
- GitHub Actions ruft die Preise tagsüber stündlich ab (`scripts/update.py`) und speichert sie in `preise.json`.
- Fiji- und Cook-Islands-Barren: Es gilt der beste Preis für Silber-Münzbarren dieser Größe von verschiedenen Herstellern, nicht speziell für diese Barren.

## Stand
- 26.12.2026: Fiji Münzbarren 1 kg ergänzt
- 17.12.2026: Barren, Krügerrand, Händler-Links, Fingerabdruck-Sperre und Aktualisieren-Knopf
- 10.12.2026: erste Version

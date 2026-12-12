# Gesang mit Seed-VC umwandeln

`convert_vocals.py` wandelt eine Gesangsspur in die Stimme einer Referenzaufnahme um.
Seed-VC braucht kein Training: Es genügt eine Referenz von 1 bis 30 Sekunden.

## Einrichtung (einmalig, auf dem Mac)

```bash
brew install ffmpeg
git clone https://github.com/Plachtaa/seed-vc ~/Tools/seed-vc
cd ~/Tools/seed-vc
python3 -m venv .venv && source .venv/bin/activate
# Abhängigkeiten laut Anleitung im Seed-VC-Repo installieren (Datei und Befehl dort prüfen)
```

Das erste Ausführen lädt die Modellgewichte von Hugging Face. Dafür braucht es eine Verbindung.

## Benutzung

```bash
python3 convert_vocals.py \
  --source gesang.wav \
  --reference stimme.wav \
  --out umgewandelt.wav \
  --seed-vc ~/Tools/seed-vc
```

Wichtige Optionen:

- `--steps 30`: Diffusionsschritte. Mehr Schritte geben bessere Qualität, dauern aber länger. Die Entwickler empfehlen 30 bis 50 für Gesang.
- `--semitones -2`: verschiebt die Tonhöhe um Halbtöne. Nützlich, wenn die Zielstimme tiefer oder höher liegt.
- `--no-f0`: übernimmt die Tonhöhe der Vorlage nicht. Für Gesang nicht verwenden.

## Hinweise

- Die Gesangsspur sollte ohne Hall und ohne Begleitung sein. Hall aus ACE wird sonst mit umgewandelt.
- Die Referenz muss eine Aufnahme sein, deren Verwendung Ihnen erlaubt ist. Keine Stimmen echter Personen ohne Einwilligung.
- Auf dem Mac läuft Seed-VC ohne Nvidia-Grafikkarte und ist deshalb langsamer. Wie lange eine Umwandlung dauert, habe ich nicht gemessen. Bitte einmal testen.
- **Lizenz:** Die Lizenz von Seed-VC ist noch nicht geprüft. Eine Spiegelung nennt GPL-3.0. Prüfen Sie die Lizenz im Original-Repo, bevor Sie das Werkzeug weitergeben.

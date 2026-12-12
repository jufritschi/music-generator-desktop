#!/usr/bin/env python3
"""Wandelt eine Gesangsspur mit Seed-VC in die Stimme einer Referenzaufnahme um.

Seed-VC läuft als separates Programm. Diese App ruft es nur auf, es ist nicht eingebettet.
Voraussetzungen:
  - Seed-VC ist lokal geklont: git clone https://github.com/Plachtaa/seed-vc
  - ffmpeg ist installiert (Mac: brew install ffmpeg), für die Länge der Referenz
  - Die Referenz ist eine Aufnahme, deren Verwendung Ihnen erlaubt ist (1 bis 30 Sekunden)

Beispiel:
  python3 convert_vocals.py --source gesang.wav --reference stimme.wav \
      --out umgewandelt.wav --seed-vc ~/Tools/seed-vc
"""
import argparse
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

MIN_REFERENCE_SECONDS = 1.0
MAX_REFERENCE_SECONDS = 30.0  # Seed-VC braucht 1 bis 30 Sekunden Referenz


def duration_seconds(path: Path) -> float:
    """Länge einer Audiodatei in Sekunden, über ffprobe gelesen."""
    if not shutil.which("ffprobe"):
        sys.exit("ffprobe fehlt. Installation: brew install ffmpeg")
    result = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "default=noprint_wrappers=1:nokey=1", str(path)],
        capture_output=True, text=True, check=True,
    )
    return float(result.stdout.strip())


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Gesang mit Seed-VC umwandeln (Zero-Shot, ohne Training).")
    parser.add_argument("--source", required=True, type=Path, help="Gesangsspur, die umgewandelt wird (z. B. aus ACE)")
    parser.add_argument("--reference", required=True, type=Path, help="Referenzaufnahme der Zielstimme, 1 bis 30 s")
    parser.add_argument("--out", required=True, type=Path, help="Zieldatei für das Ergebnis (WAV)")
    parser.add_argument("--seed-vc", required=True, type=Path, help="Ordner, in dem Seed-VC geklont wurde")
    parser.add_argument("--steps", type=int, default=30,
                        help="Diffusionsschritte. 30 bis 50 für beste Qualität, 25 ist Standard")
    parser.add_argument("--semitones", type=int, default=0,
                        help="Tonhöhe in Halbtönen verschieben, z. B. -2 oder 3")
    parser.add_argument("--no-f0", action="store_true",
                        help="Tonhöhe der Vorlage nicht übernehmen (für Sprache, nicht für Gesang)")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    source = args.source.expanduser().resolve()
    reference = args.reference.expanduser().resolve()
    out = args.out.expanduser().resolve()
    seed_dir = args.seed_vc.expanduser().resolve()

    if not source.is_file():
        sys.exit(f"Gesangsspur nicht gefunden: {source}")
    if not reference.is_file():
        sys.exit(f"Referenz nicht gefunden: {reference}")
    if not (seed_dir / "inference.py").is_file():
        sys.exit(f"inference.py fehlt in {seed_dir}. Ist Seed-VC dort geklont?")

    seconds = duration_seconds(reference)
    if not MIN_REFERENCE_SECONDS <= seconds <= MAX_REFERENCE_SECONDS:
        sys.exit(f"Referenz hat {seconds:.1f} s. Erlaubt sind 1 bis 30 Sekunden. "
                 "Bitte einen passenden Ausschnitt schneiden.")

    with tempfile.TemporaryDirectory() as tmp:
        cmd = [
            sys.executable, "inference.py",
            "--source", str(source),
            "--target", str(reference),
            "--output", tmp,
            "--diffusion-steps", str(args.steps),
            "--length-adjust", "1.0",
            "--inference-cfg-rate", "0.7",
            "--f0-condition", "False" if args.no_f0 else "True",
            "--auto-f0-adjust", "False",
            "--semi-tone-shift", str(args.semitones),
            "--fp16", "False",  # auf dem Mac sicherer ohne fp16
        ]
        print("Starte Seed-VC, das kann auf dem Mac einige Minuten dauern ...")
        subprocess.run(cmd, cwd=seed_dir, check=True)

        results = sorted(Path(tmp).glob("*.wav"), key=lambda p: p.stat().st_mtime)
        if not results:
            sys.exit("Seed-VC hat keine WAV-Datei erzeugt. Die Ausgabe oben prüfen.")
        out.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(results[-1], out)

    print(f"Fertig: {out}")


if __name__ == "__main__":
    main()

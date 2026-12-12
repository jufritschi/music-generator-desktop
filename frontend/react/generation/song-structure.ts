/**
 * Songaufbau-Vorlagen: Abschnittsfolgen für typische Lieder.
 * Die Namen sind neutral geschrieben und werden auf die Abschnittsmarken des gewählten Modells abgebildet.
 */
export const SONG_STRUCTURES = {
  pop: ["intro", "verse", "pre-chorus", "chorus", "verse", "pre-chorus", "chorus", "bridge", "chorus", "outro"],
  ballad: ["verse", "verse", "chorus", "verse", "chorus", "bridge", "chorus", "outro"],
  short: ["verse", "chorus", "verse", "chorus", "outro"],
} as const;

export type StructureKey = keyof typeof SONG_STRUCTURES;

/** Vergleich ohne Groß-/Kleinschreibung und ohne Bindestrich: "[Pre-Chorus]" und "[Prechorus]" sind gleich. */
function normalize(name: string): string {
  return name.toLowerCase().replace(/[^a-z]/g, "");
}

/**
 * Wählt zu jedem Vorlagen-Abschnitt die Marke des Modells. Gibt es die Marke bei einem Modell nicht,
 * wird der Abschnitt weggelassen.
 */
export function structureTags(key: StructureKey, available: readonly string[]): string[] {
  return SONG_STRUCTURES[key].flatMap(name => {
    const tag = available.find(candidate => normalize(candidate) === normalize(name));
    return tag ? [tag] : [];
  });
}

/** Text für das Lyrics-Feld: jede Marke auf eigener Zeile, Abschnitte durch eine Leerzeile getrennt. */
export function structureText(tags: readonly string[]): string {
  return tags.map(tag => `${tag}\n`).join("\n").trimEnd() + "\n";
}

/** Hängt die Vorlage an bestehenden Text an, ohne ihn zu ersetzen. */
export function appendStructure(lyrics: string, tags: readonly string[]): string {
  const text = structureText(tags);
  return lyrics.trim() ? `${lyrics.trimEnd()}\n\n${text}` : text;
}

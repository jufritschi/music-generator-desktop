import { describe, expect, it } from "vitest";
import { appendStructure, SONG_STRUCTURES, structureTags, structureText } from "./song-structure";

const ace = ["[Intro]", "[Verse]", "[Pre-Chorus]", "[Chorus]", "[Bridge]", "[Outro]"];

describe("structureTags", () => {
  it("maps template names to the model's tags, ignoring case and hyphens", () => {
    const heart = ["[Intro]", "[Verse]", "[Prechorus]", "[Chorus]", "[Bridge]", "[Outro]"];
    expect(structureTags("pop", heart)).toContain("[Prechorus]");
    expect(structureTags("pop", ace)[0]).toBe("[Intro]");
  });

  it("drops sections the model does not have", () => {
    expect(structureTags("pop", ["[Verse]", "[Chorus]"])).toEqual(["[Verse]", "[Chorus]", "[Verse]", "[Chorus]", "[Chorus]"]);
  });

  it("keeps every template section for the ACE-Step tags", () => {
    expect(structureTags("short", ace)).toEqual(["[Verse]", "[Chorus]", "[Verse]", "[Chorus]", "[Outro]"]);
    expect(SONG_STRUCTURES.pop).toHaveLength(10);
  });
});

describe("structureText", () => {
  it("puts each tag on its own line with a blank line between sections", () => {
    expect(structureText(["[Verse]", "[Chorus]"])).toBe("[Verse]\n\n[Chorus]\n");
  });
});

describe("appendStructure", () => {
  it("writes the template into an empty field", () => {
    expect(appendStructure("", ["[Verse]"])).toBe("[Verse]\n");
  });

  it("keeps existing text and adds the template below it", () => {
    expect(appendStructure("Eine Zeile\n", ["[Verse]", "[Chorus]"])).toBe("Eine Zeile\n\n[Verse]\n\n[Chorus]\n");
  });
});

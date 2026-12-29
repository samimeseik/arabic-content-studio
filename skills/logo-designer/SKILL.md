---
name: logo-designer
description: >
  Guides logo concept work for a brand, with attention to Arabic and bilingual names:
  brand questions, category research, distinct concepts, a simple SVG draft, image
  generation prompts and a brief for a human designer. Use when the user asks for a
  logo, wordmark, monogram or logo brief (تصميم شعار، لوقو، شعار نصي). Do not use for
  brand voice or slogans, social media graphics, illustrations, interface icons, or
  code that only displays an existing logo.
---

# Logo Designer

Develop logo directions with the user, from questions to a brief. The result is concept
work. Final Arabic lettering, trademark checks and production files need a professional.

**Status of this guidance:** design practice and editorial judgement. Do not claim that a
colour or shape has a proven effect on buyers.

Scale the process to the request. If the user wants only a brief or a quick SVG idea, do
that, and say which steps were skipped.

---

## Phase 1: Questions

Needed: exact name and script, what the brand does, audience and countries, where the logo will
be used. Helpful: three personality words, competitors, logos they like or dislike, the meaning
of the name.

For Arabic names also ask:
- Is the Arabic, Latin or bilingual version the main one?
- Must diacritics appear for the name to be read correctly?
- Is there an unwanted meaning in another dialect?

If answers are missing, state your assumptions and continue.

## Phase 2: Category Research

If web search is available, look at direct competitors in the target countries and at current
work in the category. Otherwise ask for examples. Report only what you actually saw, with links.

```markdown
### Common in this category (with links)
### What seems missing
### Competitors: name / mark type / colour / impression
```

Use references to understand the category, not to copy them.

## Phase 3: Concepts

Offer two or three different ideas, not variations of one.

```markdown
## Concept: [Name]
Idea in one sentence:
Mark type: wordmark / lettermark / pictorial / abstract / combination / emblem
Arabic lettering direction:
Latin companion, if needed:
Colours with hex values:
Why it fits this brand:
Main risk:
```

See `references/logo-types.md`, `references/arabic-typography.md` and `references/color-notes.md`.

## Phase 4: SVG Draft

Draft the chosen concept.

- Vector shapes only, with a `viewBox`, a `title` and few elements
- Test at large, small and favicon sizes, and in one colour
- **Do not draw Arabic letterforms as hand-written paths.** The joins and proportions will
  almost certainly be wrong. Use live `<text>` as a placeholder, and name it as a placeholder.

```svg
<svg viewBox="0 0 400 200" xmlns="http://www.w3.org/2000/svg" role="img" aria-labelledby="t">
  <title id="t">[اسم العلامة]</title>
  <g id="mark"><!-- simple geometric shapes --></g>
  <!-- Placeholder: replace with outlines drawn or approved by a lettering designer -->
  <text x="200" y="170" text-anchor="middle" direction="rtl" lang="ar"
        font-family="'Noto Kufi Arabic', sans-serif" font-size="40">[اسم العلامة]</text>
</svg>
```

Say plainly what the draft cannot show.

## Phase 5: Image Generation Prompts (optional)

Image models often misspell or disconnect Arabic text. Generate the symbol without letters, then
add the name with proper type.

```
[symbol description], simple flat logo symbol, [two colours], solid shapes,
generous empty space, plain white background, no letters, no words, no mockup
```

Check the current syntax of the chosen tool. Tell the user to check its terms for commercial use.

## Phase 6: Designer Brief

```markdown
# Logo Brief: [Brand]
Brand, audience and countries:
Names in Arabic and Latin, exact spelling:
Personality and what it is not:
Chosen idea and reason:
Arabic lettering direction:
Colours:
Uses and smallest size:
Must have / must avoid:
Files needed: SVG, PDF, PNG, one-colour version, Arabic, Latin and bilingual lock-ups
Open questions:
Checks still needed: trademark, native reading, similarity to existing marks
```

## References
- `references/logo-types.md`: mark types and how to choose
- `references/arabic-typography.md`: Arabic and bilingual lettering
- `references/color-notes.md`: working with colour in Arab markets

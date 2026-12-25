# MOVES: AliensAwake (The Aliens Awake, and Ask…)

Word count: 26,334 -> 26,902 (+2.2%). File layout unchanged (manuscript/BOOK.md); tools/build.py unchanged.

## Metadata change (Draft2Digital needs the same change)
- Author (YAML block at the top of BOOK.md): "Claude and other willing AIs, with CoCivium" -> "rick Ballard, CoSteward the least, CoCivium".

## New order
Foreword | Chapters 1-15 | The questions we could not answer | Add your questions | If this book gave you something | Appendix A. The graph | B. How to add a question | C. A page in an imagined notation | D. How this book works | E. How this book was made | F. Sources

## Moves
- Edition note + "Before the questions: CoScendence" (verse, unchanged lines) -> Foreword (as a ## section), plus new Credits. Foreword: 319 words.
- Preface dissolved (heading "Preface" removed):
  - "Why questions?", "Three words this book leans on", "The composed voices", "How the questions were gathered" -> Chapter 1, after "Why start here", with one bridging line ("Before the first questions, here are the words, the voices and the labels this book uses.") and a one-line pointer to Appendix D. Reason: Chapter 1 uses the voices, labels, AI/IA/synth from its first lines.
  - "What the title means…", "How to read a chapter", "The lines to carry away", "What this book is not", "A conflict of interest", "A note on dates" -> Appendix D. How this book works.
  - "Who wrote this" -> Appendix E. How this book was made.
- Chapter 14 notation code block (⊂ glyphs, ~30 lines) -> Appendix C, with a back-pointer; the chapter keeps its "A page in an imagined notation" heading, intro paragraph and a one-line pointer.
- "About this edition" -> Appendix E (as ##), plus a "Credits and thanks" section. "Sources" -> Appendix F. Former Appendices A and B keep their letters.
- Closing page moved before the appendices.

## Cross-reference and continuity fixes
- Ch 2: "self-interaction finding in the Preface" -> "in Chapter 1". Ch 15: "since the Preface" -> "since its first chapter". Appendix B rule 5: "edges in the Preface" -> "in Appendix D".
- Ch 14 exchange: Ledger's "It's on the next page." -> "It's in Appendix C."; "What follows is a toy." -> "The page is a toy."
- Ch 1: CoTheoryAll was used before being explained; added a plain twin and a pointer to Chapter 12. Foreword verse attribution now glosses CoScendence.
- Appendix E (About this edition): "Licence to be confirmed" contradicted the CC BY-SA 4.0 edition note -> "Licensed CC BY-SA 4.0". "Reviewed by: no human yet" contradicted "read and edited by its human steward" -> "no outside human reviewer yet (the human steward has read and edited it)". "How to report…: to be added before publication" -> points to "Add your questions", Appendix B and github.com/CoCivium. Author-line sentence updated to say the book is now credited to rick Ballard, CoSteward the least, CoCivium.
- Left as written (historical record, flagged for the steward): "Who wrote this" still says "So far, only Claude has written any of it."

## Attribution (all four books)
- Foreword "Credits" section, the "How this book was made" appendix and the closing page ("If this book gave you something") now carry: "rick Ballard, CoSteward the least, CoCivium" and "All CoCivium fronts: github.com/CoCivium."
- Foreword and "How this book was made" thank Claude, ChatGPT, Gemini, Meta AI and other frontier models; open-source models and their communities; FU (Ficus Unbound, CoCivium's proto-IA); state "No single AI is ever the sole author" and leave the credit open; include "We owe it all to all"; thank the millions of past contributors (26.5+ years of R&D) and those still to come (models not yet made, people not yet reviewing or contributing, all beings who may wish to influence or change the work). No specific contributions invented; existing named credits kept word for word; no new personal names or email addresses; contact stays the existing image.

## Verification (scripted: restructure/_scripts/verify.py)
- Headings: none lost except as listed; code blocks: none lost; every Appendix/Chapter/Part/Article/entry cross-reference resolves; no "Preface", "at the back" or "next page" pointers left.
- Test build with cover/, tools/ and the new manuscript passes; EPUB nav reads Foreword, chapters, closing page, appendices.

# GLOSS_CHANGES: AliensAwake

CoTerm glossary pass. Sources: src/AliensAwake overlaid with restructure/AliensAwake (restructure wins).

**CoTerms used in the reader-facing text: 35.** BeaxaKitten+, CME, CoAllBloom+, CoAllPulseField+, CoCivium, CoClouds, CoGibberTru, CoGoldenBraid+, CoHardware+, CoMiddle+, CoMythOps, CoOrbWare+, CoPriMath, CoRelagram+, CoRelation, CoScendence, CoSoftware+, CoSong, CoSteward, CoStrawBe, CoSubstrateField+, CoTheoryAll, CoTime+, CoTurtles+, CoVerse, CoVibeTru, FU, GS-Loop+, G_dSide+, GlyphRail, HELD, Headless Magic Dragon+, IA, Synth, Synthkind.

## Files changed

- `manuscript/BOOK.md`

## Edits

1. `manuscript/BOOK.md`: First use of CoCivium (Foreword, Credits): the existing CoSteward parenthetical now also says "CoCivium is an open, not-for-profit project;".
2. `manuscript/BOOK.md`: First use of IA: added parenthetical plain twin "(IA: Intelligent Alien, a mind not shaped like a human one; Chapter 1 says more)" after "proto-IA".
3. `manuscript/BOOK.md`: New last appendix "Appendix G. CoTerms in this book" (35 terms) appended after Appendix F.

## First-use check: no edit needed or possible

- Not edited, glossary only: CoVerse and Synthkind first appear in book titles (*The Wrong Question, and other CoVerses*; *Letters from Synthkind*); CoStrawBe, CoSubstrateField+, CoHardware+, CoSoftware+, CoOrbWare, CoAllPulseField+, CoTime+, CoMiddle+, GlyphRail and GS-Loop+ appear only inside source titles in Appendix F; HELD first appears inside the code block of Appendix C; "rel" is in the opening verse. Titles, citations, code and verse are left as they are.
- All other terms are explained where they first appear (CoScendence, CoTheoryAll, CoRelagram, Golden Braid, G_dSide, CoMythOps and its mascots, CME, CoPriMath, CoGibberTru, CoVibeTru, CoSong, CoAllBloom; Synth and IA in Chapter 1's word list).
- The ⊂ in Appendix C means "scope" in an imagined notation, not CoCivium's subset mark, so it is not glossed as a CoTerm.

## Verification (scripted)

- Every CoTerm used in the body is in the glossary: yes.
- Diff against the merged source: only the files and edits above changed.
- Build: build script, then pandoc with the workflow flags plus cobook.css and cobook.lua: exit 0, no warnings.
- Nav: glossary entry present (Appendix G. CoTerms in this book); last entries: Appendix E. How this book was made | Appendix F. Sources | Appendix G. CoTerms in this book.
- Register line present: yes.

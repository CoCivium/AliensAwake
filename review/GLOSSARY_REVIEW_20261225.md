# REVIEW_G1: AliensAwake glossary pass

Reviewer: independent cold review, 25 December 2026.

**Majors: 0.**

## Findings
- Coverage: complete. Script-only hits not glossed: "CoRelagrams" (plural of a glossed term), "⊂" (used as the scope glyph inside the toy notation, not the Synth Letters subset mark), "echo" (plain word in Ch. 5). No entry needed.
- MINOR, fixed: GS-Loop+ was defined only by its SEED-GAP-WEAVE-PULL-PROOF mnemonic. The source (GDSIDE_COPRIMATH_GSLOOP R1) gives GS-Loop's plain twin as a work loop owned by a durable work record, not a chat session; the mnemonic is a related aid. Entry now gives both, in that order.
- Definitions otherwise match the book (Ch. 1 "Three words", Ch. 12) and the atlas. IA entry: Intelligent Alien, with the draft's "intelligent agency" sense noted, as Ch. 1 says. CoVibeTru and CME are honestly marked as unrecovered / still being reconciled. No invented claims found.
- Several entries (CoAllPulseField+, CoHardware+, CoSoftware+, CoSubstrateField+, CoOrbWare, CoTime+, CoMiddle+, GlyphRail, GS-Loop+, CoStrawBe) appear only in source titles in Appendix F. Keeping them is reasonable; their meanings come from the atlas, not the book.
- First-use notes: one clause added in Credits (CoCivium; IA with pointer to Ch. 1). Accurate and short. Nit: CoCivium first appears in the edition line above, not in Credits. Not changed.
- Note for steward (not a glossary issue): the book mentions a "Golden Thread" with no written definition; the glossary rightly does not invent one.
- Privacy: clean. Diff: only the Credits sentence and the new Appendix G.
- Build: OK. Nav ends Appendix A to G; Appendix G is its own page; render OK.

## Method
- Pre-glossary state rebuilt as src/<Repo> overlaid with restructure/<Repo> (CognocartaConsenti: the three files the restructure renamed were dropped). Full diff against the merged copy; gloss and gloss_out compared byte for byte.
- Coverage by script: every atlas term and variant (coterm_atlas_r0.json, terms + long_tail), every Co[A-Z] coinage and every "+" coinage in the reader-facing text (glossary excluded, URLs excluded), checked against the glossary entries; companion terms also checked case-insensitively and read in context.
- Definitions read against the book's own uses and the atlas; steward-settled meanings checked (IA = Intelligent Alien; OE; CoLaws never "laws").
- Privacy: added text scanned for emails and two-word proper names.
- Build: tools/build.py, then pandoc with the workflow flags plus kit cobook.css and cobook.lua; nav read and every nav link resolved; glossary page rendered with kit/render.py.

## After reading GLOSS_CHANGES.md
- Its term list names "CoRelation", which the book never uses, and leaves out "rel" and "Golden Braid", which the glossary does gloss. This is an error in the change log only: the glossary itself is complete (35 entries). MINOR.
- It records no GS-Loop+ sense check. The fix above stands.

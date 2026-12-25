# REVIEW S1: The Aliens Awake, and Ask… (cold independent editor, 25 Dec 2026)

**Critical: 0. Major: 0. Minor: 6 (3 fixed in place).** Verdict: **SHIP**.

## Checks
- (a) Integrity, by script (sentence-level diff of src vs restructure). Every Preface sentence is kept: "Why questions?", the three words, the voices and "How the questions were gathered" moved into Chapter 1; title, chapter layout, lines-to-carry, "not", conflict of interest and dates moved to Appendix D; "Who wrote this" moved to Appendix E. Only changed sentences: cross-references retargeted (Preface -> Chapter 1 / Appendix D; "next page" -> Appendix C), the notation block moved to Appendix C with a pointer, edition-note bullets (author line, reviewer, licence, how to report) and the credit lines. No Q-number, source number or label changed.
- (b) Continuity: Chapter 1 now opens with the scene, then "Why questions?", then a one-line bridge into definitions, voices and labels. Reads in order.
- (c) CoTerms: CoScendence (Foreword gloss), CoSteward (glossed), CoTheoryAll (glossed at first use in Ch 1, now earlier than before), CoPriMath, CoGibberTru, CoSong, CoMythOps, CoClouds, CoTurtles all glossed at first use in Ch 12/14.
- (d) Cross-references: all Appendix A–F pointers resolve correctly; Appendix C has a "back to Chapter 14" line.
- (e) Edition notes: "Licensed CC BY-SA 4.0" matches README and the src front note (the old "licence to be confirmed" bullet was stale). "No outside human reviewer yet (the human steward has read and edited it)" reconciles the src front note with the old "no human yet"; accurate. Author-line bullet explains the change honestly.
- (f) Privacy/neutrality: no emails (contact is an image), no private persons. OK.
- (g) Build (src build.py, repo flags `--toc --toc-depth=1 --split-level=2` + cobook css/lua): builds clean; nav = Foreword, Ch 1–15, closing sections, Appendix A–F. Rendered poem page (verse flush left, no indent) and Appendix C page: fine.

## Minor findings
1. FIXED. Appendix E "Who wrote this" still said the author line "Claude and other willing AIs…" *describes* the plan (present tense), contradicting the new author line. Now past tense, pointing to Credits and thanks.
2. FIXED. Ch 1 "voices described below": the voices are now above. Changed to "above".
3. FIXED. Ch 14 "The notation below": the page is now in Appendix C. Reworded.
4. Foreword note "checked by AI reviewers" (kept from src) is generous: Appendix E says the only AI reviews were by the drafting system and are not independent. Consider "checked in AI review passes (see Appendix E)".
5. The 15 small ``` question graphs stay in the chapters. They are the book's subject, sit under their own "The graph" heading and are not CoPriMath-style notation, so they were left in place. The steward may want to confirm this.
6. IA is used in the "intelligent agent" sense; the atlas records that the steward prefers "Intelligent Alien". Unchanged from src; flag it for the steward before the next edition.

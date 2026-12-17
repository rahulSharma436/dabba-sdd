---
name: get-requirements
description: Infer product requirements from a discovery-call or meeting transcript (.docx, .txt, .md, .vtt, pasted text) as a Forward Deployed Engineer would, and write or merge them into requirements.md. Use when the user asks to get, extract, infer or sort out requirements from a transcript or call (first call or follow-up), or invokes /get-requirements.
---

# Get requirements from a transcript

Input: a transcript path (or pasted text) as the argument. With no argument, find the newest transcript-like file in the working directory and say which one you used. Output: `requirements.md` in the project root, created on the first call and **merged** on every later call.

## 1. Read
- `.docx`: extract the text with `python3 -I -c "import zipfile,re;x=zipfile.ZipFile(PATH).read('word/document.xml').decode();print(re.sub(r'<[^>]+>','',x.replace('</w:p>','\n')))"` (substitute PATH). Other text formats: use Read.
- If `requirements.md` already exists, read it fully first. This is a follow-up call and you are merging, not starting over.
- Speech-to-text errors and mixed languages are common ("commission" heard as "permission", "riders" as "writers"). Interpret by context and record the non-obvious corrections in the call log.
- Note each speaker's role. When one speaker corrects or interrupts another (a number, a scope), flag it instead of silently picking one.

## 2. Extract and tag
- **[S]** stated by someone in the call. **[I]** inferred: not said, but needed for a stated thing to work. **[D]** a decision or answer given by the team after the call, outside a transcript.
- Never invent facts, numbers or decisions. If it was not said, it is [I] or an open question.

## 3. Write or merge `requirements.md`
Use this structure (create it if missing):
1. Title, tag legend, and a **Call log** table: call number, date, source file, who spoke, speech-to-text corrections made.
2. **Problem** (one paragraph) and **Surfaces / actors** (who, what they care about, what form they take).
3. **Decisions [D]**: answers and choices that are settled.
4. **Functional requirements** grouped by actor or surface, with stable IDs (C1, K1, R1, O1, P1...) and a tag on each.
5. **Non-functional** needs: reliability, offline, scale, financial correctness, language, compliance.
6. **Things that don't add up**: contradictions, unrealistic numbers (do the arithmetic), conflicting promises, topics raised then dropped, anything cut off.
7. **Open questions**, numbered Q1, Q2... in groups: Blocking, Important, Parked, **Answered** (question, answer, which call or source).
8. **Changelog**: one entry per call, with what was added, changed, answered or contradicted.

Merge rules for a follow-up call:
- **IDs and question numbers are stable.** Never renumber. New requirements take the next free ID in their group, and new questions the next Q number.
- Never delete. Replace a superseded requirement's text, keep its ID, and note the change in the changelog. A requirement dropped by the client is marked `withdrawn`, not removed.
- An answered question moves to **Answered** and the answer becomes a [D] decision or updates the affected requirement.
- If the new call contradicts the file, add it to "Things that don't add up" with both sources. Do not overwrite silently.
- Specs and tasks may already exist. If a change touches a requirement that `specs/` covers, list the affected spec files in the changelog entry so they can be updated.

## 4. Infrastructure suggestions
Right after `requirements.md` is written or merged, **invoke the `suggest-infra` skill with the Skill tool**. It updates `docs/architecture.md` (proposals only; the user decides).

## 5. Scope
Then **invoke the `scope` skill with the Skill tool** (default 15 days). It writes `docs/scope/15-days.md` with what can be delivered.

## 6. Report and next step
Keep it short: what was added, changed, answered and contradicted in `requirements.md`, and what `suggest-infra` and `scope` produced. Mention that `/open-questions` gives the current list of what is open, whenever the user wants it; do not run it. Do not run `write-specs` yourself. It starts automatically (pipeline hook) once the user approves the key infrastructure decisions in `docs/architecture.md`, which is the human review point for the requirements. Do not start design or solution work.

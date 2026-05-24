# Paper Writing Check Skill

A Claude Code skill for reviewing academic paper PDFs against a comprehensive checklist covering logic consistency, section structure, argument quality, language style, and common errors in Computer Science research papers.

## Installation

Run this command in your terminal to install the skill:

```bash
mkdir -p ~/.claude/skills/paper-writing-check && cp paper-writing-check/SKILL.md ~/.claude/skills/paper-writing-check/SKILL.md
```

Or let Claude Code do it for you — ask it to "install this skill" and it will handle the copy.

## Usage

After installation, activate the skill in Claude Code with:

```
/paper-writing-check
```

Or simply ask Claude Code to "check this paper" or "review this paper PDF" — the skill will trigger automatically.

## What It Does

1. **Extracts text** from paper PDFs using pdfplumber (handles two-column layouts, fixes hyphenation, removes footnotes/boilerplate)
2. **Analyzes** the extracted text against a comprehensive checking framework:
   - Logic consistency (sentence, paragraph, and section levels)
   - Argument trace completeness
   - Global paper quality (concept definitions, argument consistency, experiment alignment)
   - Section-specific structure (Abstract, Introduction, Related Work, Method, Experiments, Conclusion)
   - Story quality (significance, novelty, self-consistency)
   - Language and style
   - Common language errors
3. **Generates** a `paper_fixes.md` report with issues classified as Critical, Major, or Minor

## Requirements

- `pdfplumber` Python package (for PDF extraction)
- Claude Code CLI

## Development

- `paper-writing-check/SKILL.md` — the skill definition (editing source of truth)
- `test/` — test papers and generated reports
- `material/` — reference materials for skill design

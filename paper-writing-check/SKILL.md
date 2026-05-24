# Paper Writing Checking Skill

Examine academic paper PDFs for writing quality, structure, and common errors based on established guidelines for Computer Science research papers.

## Overview

This skill provides a comprehensive checklist for reviewing academic papers, covering:
- Global paper quality
- **Logic consistency** (sentence, paragraph, section levels)
- Section-specific structure
- Story and argument quality
- Language and style
- Figures and tables
- Common errors

## Activation

TRIGGER when: user asks to "check paper", "review paper writing", "examine paper PDF", "paper quality check", or provides a paper PDF file for writing review.

## Process

### Step 1: Extract Paper Content (PDF → Markdown)

When the input is a PDF, run the extraction script below. It will:
1. Extract words with positions, detect column boundary via x-distribution histogram
2. Separate left/right columns, reconstruct text per column
3. Fix PDF artifacts: hyphenated words ("docu- ment" → "document"), sentences split across lines
4. Remove footnotes, page numbers, headers, copyright blocks
5. Save clean text as a markdown file

**Run this extraction script** (adjust `pdf_path` to the input PDF):

```python
import os
import re
import pdfplumber

pdf_path = "paper.pdf"
base_dir = os.path.dirname(pdf_path) or "."
base_name = os.path.splitext(os.path.basename(pdf_path))[0]
output_md = os.path.join(base_dir, f"{base_name}.md")


def extract_columns_from_page(page):
    """Extract text by separating words into left/right columns based on x-position."""
    words = page.extract_words(x_tolerance=2, y_tolerance=2)
    if not words:
        return ""

    # Detect column boundary using x-distribution histogram of word centers
    bin_size = 5
    max_x = int(page.width)
    hist = [0] * (max_x // bin_size + 1)
    for w in words:
        cx = int((w['x0'] + w['x1']) / 2 / bin_size)
        if cx < len(hist):
            hist[cx] += 1

    # Find valley between left-half max and right-half max
    mid = len(hist) // 2
    left_max_idx = max(range(0, mid), key=lambda i: hist[i])
    right_max_idx = max(range(mid, len(hist)), key=lambda i: hist[i])
    min_idx = left_max_idx
    min_val = hist[left_max_idx]
    for i in range(left_max_idx + 1, right_max_idx):
        if hist[i] < min_val:
            min_val = hist[i]
            min_idx = i
    col_boundary = min_idx * bin_size

    # Classify each word into left or right column
    left_words = []
    right_words = []
    for w in words:
        cx = (w['x0'] + w['x1']) / 2
        if cx < col_boundary:
            left_words.append(w)
        else:
            right_words.append(w)

    def words_to_text(col_words):
        """Convert words to text, grouping by y-line."""
        if not col_words:
            return ""
        lines = {}
        for w in col_words:
            line_key = round(w['top'] / 4) * 4
            if line_key not in lines:
                lines[line_key] = []
            lines[line_key].append(w)

        result = []
        for y in sorted(lines.keys()):
            line_words = sorted(lines[y], key=lambda w: w['x0'])
            line_text = ""
            last_x1 = None
            for w in line_words:
                if last_x1 is not None:
                    gap = w['x0'] - last_x1
                    if gap > 2:
                        line_text += " "
                line_text += w['text']
                last_x1 = w['x1']
            result.append(line_text.strip())

        result = [l for l in result if l.strip()]
        return "\n".join(result)

    left_text = words_to_text(left_words)
    right_text = words_to_text(right_words)

    parts = []
    if left_text.strip():
        parts.append(left_text.strip())
    if right_text.strip():
        parts.append(right_text.strip())
    return "\n\n".join(parts)


# ---- Step 1: Extract text per page with column separation ----
raw_pages = []
with pdfplumber.open(pdf_path) as pdf:
    for page in pdf.pages:
        raw_pages.append(extract_columns_from_page(page))

# ---- Step 2: Clean PDF text artifacts ----
def clean_pdf_text(raw_pages):
    """Fix hyphenated words, rejoin split sentences, remove boilerplate."""
    full_text = "\n".join(raw_pages)

    # --- Pass 1: Remove known boilerplate blocks ---
    full_text = re.sub(
        r'Permission to make digital.*?permissions@acm\.org\.?\s*',
        '', full_text, flags=re.DOTALL | re.IGNORECASE)
    full_text = re.sub(r'•.*?Language Model\s*\n', '', full_text, flags=re.IGNORECASE)
    full_text = re.sub(r'CCS Concepts\s*\n.*?ACM classification.*?\n', '', full_text, flags=re.IGNORECASE | re.DOTALL)

    # --- Pass 2: Fix hyphenated words ---
    full_text = re.sub(r'([a-zA-Z]+)-\n\s*([a-z][a-zA-Z]*)', r'\1\2', full_text)
    full_text = re.sub(r'([a-zA-Z]+)-\s+([a-z][a-zA-Z]*)', r'\1\2', full_text)
    full_text = re.sub(r'([a-zA-Z]+)-\s*\n\s*([a-z][a-zA-Z]*)', r'\1\2', full_text)

    # --- Pass 3: Remove artifact lines ---
    lines = full_text.split('\n')
    cleaned = []
    for line in lines:
        line = line.strip()
        if not line:
            continue
        if re.match(r'^\(cid:', line):
            continue
        if re.match(r'^(Figure|Table)\s+\d+', line, re.IGNORECASE):
            continue
        if re.match(r'^(DOI:|http://dx\.doi)', line, re.IGNORECASE):
            continue
        if re.match(r'^\d+$', line):
            continue
        if re.match(r'^\d+\s*http|^http://', line):
            continue
        if re.match(r'^[\d\s\.\-\*\+]+$', line) and len(line) > 15:
            if len(re.findall(r'\d', line)) / max(len(line), 1) > 0.6:
                continue
        if re.search(r'[a-z]{6,}\d[A-Z]', line) and len(re.findall(r'\d+', line)) > 2:
            continue
        cleaned.append(line)

    # --- Pass 4: Rejoin sentences split across line breaks ---
    result = []
    buffer = ""
    for line in cleaned:
        if not buffer:
            buffer = line
            continue

        if re.search(r'[.!?]\s*$', buffer):
            result.append(buffer)
            buffer = line
            continue

        if re.match(r'^\d+\.\s+[A-Z]', line):
            result.append(buffer)
            buffer = line
            continue
        if re.match(r'^\d+\.\d+\s+', line):
            result.append(buffer)
            buffer = line
            continue

        if re.match(r'^\[\d+\]', line):
            result.append(buffer)
            buffer = line
            continue

        if buffer.rstrip().endswith(':'):
            result.append(buffer)
            buffer = line
            continue

        if re.match(r'^(Method|Titles|Descriptions|P@20|nDCG@20|MAP|QL\s|LDA-LM\s|PV-LM\s|EPV-[A-Z-]+-LM\s|GOV2\s|Robust)\s*[\d]', line, re.IGNORECASE):
            result.append(buffer)
            buffer = line
            continue

        if re.search(r'\bV\s*:', buffer):
            result.append(buffer)
            buffer = line
            continue

        buffer = buffer + " " + line

    if buffer:
        result.append(buffer)

    # --- Pass 5: Split into pages ---
    num_pages = len(raw_pages)
    total_lines = len(result)
    all_cleaned = []
    lines_per_page = total_lines / max(num_pages, 1)

    for i in range(num_pages):
        start = int(i * lines_per_page)
        end = int((i + 1) * lines_per_page) if i < num_pages - 1 else total_lines
        page_lines = result[start:end]
        all_cleaned.append(f"<!-- Page {i + 1} -->\n" + "\n".join(page_lines))

    return "\n\n".join(all_cleaned)


cleaned_text = clean_pdf_text(raw_pages)

# ---- Step 3: Save clean markdown ----
with open(output_md, "w") as f:
    f.write(f"# Paper: {base_name}\n\n")
    f.write(cleaned_text)
print(f"Saved clean text to: {output_md}")
print(f"Total text pages: {len(raw_pages)}")
```

**After extraction:** Read the generated markdown file (`{base_name}.md`). Use the clean markdown text for all subsequent analysis steps — do NOT re-read the original PDF.

### Step 2: Identify Paper Structure

Parse the extracted markdown text to identify sections:
- Abstract
- Introduction
- Related Work
- Method/Methodology
- Experiments/Experimental Setup
- Results and Analysis
- Conclusion

### Step 3: Apply Checking Framework

Run through each checking category below and compile findings into three categories:
- 🔴 **Critical**: Issues that could cause rejection (fix immediately)
- 🟠 **Major**: Issues that weaken paper quality (should fix)
- 🟡 **Minor**: Polish items for better readability (nice to fix)

When checking the paper's discussion of figures/tables, note any issues found in the text (e.g., "Figure X shows..." without actual figure reference, missing figure captions). Visual figure inspection is not performed.

### Step 4: Generate and Save Fix Report

Create a `paper_fixes.md` file in the same directory as the paper PDF. Each fix should include:
- Location (section/page)
- Problem description
- Specific fix action
- Example (for language errors)

**Save location**: Same folder as the input paper, named `paper_fixes.md`

---

## Checking Framework

### 1. GLOBAL CHECKS

#### 1.1 Concept Definitions
- [ ] Are all key concepts defined when first introduced?
- [ ] Are definitions clear and complete?
- [ ] Do definitions explain how the concept will be used?
- [ ] Flag: "Use concept without definitions"

#### 1.2 Argument Consistency
- [ ] Are arguments consistent throughout the paper?
- [ ] Do early arguments match late arguments?
- [ ] Do early arguments get supported by later content?
- [ ] Flag: "Inconsistent arguments in the paper"

#### 1.3 Experiment-Argument Alignment
- [ ] Do experiment results support the claims made?
- [ ] Are conclusions justified by the data presented?
- [ ] Flag: "Experiment results cannot support arguments"

---

### 2. SECTION-SPECIFIC CHECKS

#### 2.1 Abstract
- [ ] Is the paper complete even if abstract is removed?
- [ ] Does it inform: what is the problem, why important, what we do?
- [ ] Is the problem/field clearly framed at the start?
- [ ] Is motivation and existing problem introduced?
- [ ] Is actual work description concise?
- [ ] Is it specific enough to be interesting?
- [ ] Is it self-contained for broad audience?

#### 2.2 Introduction
- [ ] Does it provide background material?
- [ ] Is the problem clearly stated? Why is it important?
- [ ] Is it an overview of the article's structure?
- [ ] Are technicalities saved for later sections?
- [ ] Does it start general and narrow focus gradually?
- [ ] Is it an expansion of the abstract?
- [ ] Does each sentence have strict logical relation?
- [ ] Is the content new clearly distinguished?
- [ ] Are outcomes revealed (but not how achieved)?

**Introduction Outline Quality:**
- [ ] Contains all major arguments
- [ ] All arguments linked with solid logic
- [ ] Most detailed outline of the paper

#### 2.3 Related Work
- [ ] Is work that the paper concerns/uses included?
- [ ] Are closely related works discussed?
- [ ] Are connections, similarities, differences with existing work explained?
- [ ] Is past tense used? (Present tense also acceptable but prefer present)

#### 2.4 Methodology
**Structure Check:**
- [ ] Follows Problem formulation/analysis → Method overview → Method details
- [ ] Has General/Detail structure (summary then formal definition)?
- [ ] Or Parallel/Logistic Sequence (structure then sub-problems)?
- [ ] Or Structured by complexity (simple case first)?

**Design Rationale Check:**
- [ ] What is the goal?
- [ ] What's needed for the goal?
- [ ] What's the difficulty?
- [ ] How do we solve the problem? (actual technical content)
- [ ] Why can our solution solve the problem?

**Quality Check:**
- [ ] Are arguments/details clear?
- [ ] Are arguments/details justified?
- [ ] Is novelty clearly stated?
- [ ] Are theoretical analyses valid?
- [ ] Is generalizability considered?
- [ ] Are ethical considerations addressed?

#### 2.5 Experiments
**Setup Check:**
- [ ] Dataset description complete
- [ ] Baselines are SOTA and sufficient
- [ ] Implementation details clear
- [ ] Settings justified

**Design Check:**
- [ ] What problem to solve is clear?
- [ ] How to prove solution works is clear?
- [ ] Does experiment mimic real application scenarios?
- [ ] Should only succeed if hypothesis is correct
- [ ] Alternative interpretations eliminated?

**Results Check:**
- [ ] Are results sensible/reasonable?
- [ ] Case analysis included where appropriate?
- [ ] Complexity/efficiency analysis included?
- [ ] Improvement percentages calculated?

**Analysis Check:**
- [ ] Results analyzed line by line with core per paragraph?
- [ ] Examples provided for interesting findings?
- [ ] Baselines used to justify arguments?

#### 2.6 Conclusion
- [ ] Starts specific, gradually broadens to general
- [ ] Summarizes key contributions
- [ ] Future work directions clear

---

### 3. STORY QUALITY CHECKS

#### 3.1 Significance
- [ ] Is the problem significance justified?
- [ ] Does the paper connect small problem to larger important problems?
- [ ] Is the "why this matters" chain clear?

#### 3.2 Novelty
- [ ] Is novelty clear and valid?
- [ ] Is the idea distinguished from closely related work?
- [ ] Is it emphasized what can be done by this idea but not others?
- [ ] Note: Most papers stand on giants' shoulders - make small novelty noticeable

#### 3.3 Logical Self-Consistency
- [ ] Are all connections/inductions strong and only logical option?
- [ ] Are all arguments/conclusions the only possible outcome?
- [ ] Are alternative paths eliminated?
- [ ] Is the hypothesis reasonable?

#### 3.4 Surprise (Optional/Advanced)
- [ ] Any counterintuitive arguments? (supported with evidence)
- [ ] Any unexpected findings? (properly justified)
- [ ] Warning: Surprise must be fully supported, otherwise it's bad

---

### 4. LANGUAGE STYLE CHECKS

#### 4.1 General Style
- [ ] Writing is taut (superfluous words deleted)
- [ ] Sentence structure simplified
- [ ] Logical flow established
- [ ] One idea per sentence/paragraph
- [ ] One topic per section
- [ ] Simple, logical organization
- [ ] Short words used (unless longer is more accurate)
- [ ] Short sentences with simple structure
- [ ] Paragraphs kept short
- [ ] Buzzwords and cliches avoided
- [ ] Excess in length/style avoided
- [ ] Unnecessary material omitted
- [ ] Specific, not vague or abstract
- [ ] No more than 1-2 lines per sentence
- [ ] Nested sentences avoided

#### 4.2 Tense
- [ ] Related work: past tense (or present, but prefer present)
- [ ] Experiment results: past tense ("XXX obtained xxx in our experiments")
- [ ] Eternal truths/text statements: present tense
- [ ] Temporary truths: present continuous
- [ ] Work/outcomes description: past tense
- [ ] Events before but relevant now: present perfect
- [ ] Future sections reference: future tense (reader's perspective)

#### 4.3 Mathematical Content
- [ ] Formulas not at start of sentences
- [ ] Math symbols same font size as text
- [ ] Subscripts minimized (use x, y instead of x1, x2)
- [ ] In table, avoid using subscript

---

### 5. COMMON LANGUAGE ERRORS

Check for these specific errors:

| Wrong | Correct |
|-------|---------|
| Similar with xxx | Similar to xxx |
| Same with xxx | Same as xxx / Similar to xxx |
| xxx is same in all positions | xxx is the same in all positions |
| most of the xxx (specific) | most xxx (unspecific) |
| most of existing methods | most existing methods |
| underneath hypothesis | underlying hypothesis |
| account xxx for | account for xxx |
| good enough to do xxx | sufficient to do xxx |
| perform terribly | perform poorly |
| applicable for xxx | applicable to xxx |
| be applied for | be applied to |
| Particularly, xxx | In particular, xxx |
| leave xxx in future studies | leave xxx for future studies |
| Due to the limitation of xxx | Due to the limits of xxx |
| Aware of xxx | Based on xxx |
| we only concern xxx | we are only concerned with xxx |
| brought by xxx | resulting from |
| separate xxx with xxx | separate xxx from xxx |
| is harmful for | can negatively affect |
| damage | hurt |
| xxx is consisted with | xxx consists of |
| xxx is independent with | independent from xxx / independent of xxx |
| for this consideration | based on this consideration |
| relatively the same with xxx | approximately the same as xxx |
| in compromise | as a compromise |
| ranked list of a query | ranked list for a query |
| as followings | as follows |
| differentiate it with xxx | differentiate it from xxx |
| results on high positions | results in high positions |
| an alternative of xxx | an alternative to xxx |
| comparing to | compared to |
| detailed describe xxx | describe in detail xxx |
| xxx in details | xxx in detail |
| related with xxx | related to xxx |
| support that xxx | given |
| xxx and etc. | xxx etc. |
| performance on high ranks | performance at high ranks |
| refer xxx as xxx | refer to xxx as xxx |
| make hypothesis on xxx | make hypothesis about xxx |
| analysis on Amazon datasets | analysis with Amazon datasets |
| experiment setup | experimental setup |
| Now we | We now |
| xxx, xxx and xxx | xxx, xxx, and xxx |
| in xxx level | at a xxx level |
| latter | later |
| A part of the reason is | Part of the reason for this is |
| there is few xxx | there are few xxx |
| there is no solution | there are no solutions |
| knowledge on | knowledge of |
| to broader audience | to a broader audience |
| motivation of | motivation for (something) |
| the studies on xxx | the studies of xxx |
| researchs | research |
| languages | language |
| feedbacks | feedback |
| supervisions | supervision |
| potentials | potential |
| efforts | effort |
| e.g. xxx | e.g., xxx |
| in some extents | to some extent |
| lack of | lack |
| great | significant |
| a lot of | much |
| tackle | address (unless completely solved) |
| well acknowledged | well recognized |

**Uncountable nouns (do not pluralize):**
- work, research, language, feedback, supervision, potential, effort

**Countable nouns:**
- values, graphs, paths, hypotheses, audience, spaces, advances

---

### 6. FIGURES AND TABLES CHECKS

**Note: This skill extracts text only. Figure/table checks are based on textual references only — not visual inspection.**

#### 6.1 General Principles
- [ ] Graphs/tables used for important things (they attract attention)
- [ ] 3-4 graphs maximum (too many not preferred)
- [ ] Figures have intrinsic relations (understandable without reading text)
- [ ] Titles allow figures to be self-explanatory
- [ ] Title position follows fixed convention

#### 6.2 Tables
- [ ] Avoid subscripts in tables
- [ ] Baseline methods labeled with citations
- [ ] Improvement percentages shown for key results
- [ ] Choose: table OR graph (not both for same data)

#### 6.3 Figures
- [ ] What to convey decided first before creating
- [ ] Tools: Matplotlib, LaTeX, OmniGraffle, PowerPoint
- [ ] Reusable scripts created for future use

---

### 7. COHERENCE CHECKS

- [ ] All arguments/sentences logically connected
- [ ] No missing logical components between connected statements
- [ ] New concepts/phrases described before use
- [ ] Brief summary at start/end of sections
- [ ] Link sentences to next section included
- [ ] Section headings reflect logical structure
- [ ] Paragraphs start with topic sentence
- [ ] New paragraph when topic moves far from first sentence

---

### 8. LOGIC CHECKS

Logic checking operates at three levels: sentence, paragraph, and section. Each level must be internally consistent and externally coherent.

#### 8.1 Sentence-Level Logic (Within Paragraph)

Check that sentences within a paragraph follow logical relationships:

**Logical Relation Types:**
- **Continuation**: Sentence B continues/expands Sentence A
  - Check: Does B add detail, example, or elaboration to A?
- **Cause-Effect**: Sentence A causes Sentence B
  - Check: Is the causal relationship explicit and valid?
- **Contrast**: Sentence B contrasts with Sentence A
  - Check: Is the contrast signaled (however, but, in contrast)?
- **Sequence**: Sentences follow temporal/procedural order
  - Check: Is the order correct and clear?

**Sentence Logic Errors to Detect:**
- [ ] Missing logical connector between sentences
- [ ] Wrong logical connector (e.g., "however" when no contrast exists)
- [ ] Logical jump without bridge sentence
- [ ] Circular reasoning within paragraph
- [ ] Contradiction between adjacent sentences
- [ ] Unexplained shift in topic/subject
- [ ] Sentence that doesn't belong to paragraph's main idea

**Example Detection Pattern:**
```markdown
### Sentence Logic Break
- **Location**: [Section, paragraph N]
- **Sentences**: "[Sentence A]" followed by "[Sentence B]"
- **Problem**: No logical connection - jumps from topic X to topic Y
- **Fix**: Add bridge sentence or reorganize
```

#### 8.2 Paragraph-Level Logic (Within Section)

Check that paragraphs within a section form a coherent logical structure:

**Paragraph Structure Patterns:**
- **General → Detail**: First paragraph gives overview, subsequent paragraphs elaborate
- **Problem → Solution → Justification**: Logical sequence of argumentation
- **Parallel Structure**: Multiple paragraphs addressing sub-topics in parallel
- **Complexity Progression**: Simple case first, then complex cases

**Paragraph Logic Errors to Detect:**
- [ ] Paragraphs not in logical order
- [ ] Missing transition paragraph between ideas
- [ ] Paragraph contradicts earlier paragraph in same section
- [ ] Paragraph repeats argument from earlier paragraph unnecessarily
- [ ] Paragraph lacks clear relationship to section's main topic
- [ ] Missing summary/wrap-up paragraph at section end
- [ ] Section lacks opening paragraph that frames the structure

**Paragraph Logic Check Process:**
```
For each section:
1. List all paragraphs with their main idea (one sentence each)
2. Check if paragraph sequence forms valid logical pattern
3. Identify gaps: "After para A, reader expects X, but para B gives Y"
4. Flag contradictions: "Para A claims X, Para B claims not-X"
```

**Example Detection Pattern:**
```markdown
### Paragraph Logic Gap
- **Location**: [Section name]
- **Paragraphs**: Para 2 → Para 3
- **Problem**: Para 2 discusses problem X, Para 3 jumps to solution without explaining why existing approaches fail
- **Fix**: Insert paragraph analyzing limitations of existing approaches
- **Expected Logic**: Problem → Why existing fails → Our solution
```

#### 8.3 Section-Level Argument Consistency

Check that arguments across sections are consistent and mutually supporting:

**Cross-Section Argument Mapping:**

Track each major argument through the paper:

| Argument | Introduced In | Developed In | Proved In | Concluded In |
|----------|---------------|--------------|-----------|--------------|
| Arg 1    | Introduction  | Method       | Experiment| Conclusion   |
| Arg 2    | Introduction  | Method       | Experiment| Conclusion   |

**Section-Level Logic Errors to Detect:**
- [ ] Argument in Introduction not addressed in Method
- [ ] Argument in Method not tested in Experiment
- [ ] Experiment result doesn't support Introduction claim
- [ ] Conclusion claims something not shown in Experiments
- [ ] Related Work discussion contradicts Introduction framing
- [ ] Method claims novelty not established in Related Work comparison
- [ ] Abstract claims not reflected in paper body

**Argument Trace Check:**
```
For each major claim in Abstract/Introduction:
1. Find where it appears in Method (development)
2. Find where it appears in Experiment (proof)
3. Find where it appears in Conclusion (summary)
4. If missing at any stage → Flag as inconsistency
```

**Example Detection Pattern:**
```markdown
### Argument Trace Break
- **Claim**: "[Claim from Introduction]"
- **Problem**: Claim appears in Introduction but:
  - Not developed in Method section
  - OR Not tested in Experiment section
  - OR Not mentioned in Conclusion
- **Fix**: Either remove claim from Introduction, or add support in missing section
```

#### 8.4 Logic Check Execution Process

**Step 1: Build Argument Map**
```
Introduction claims: [List all major claims]
Method developments: [List what Method actually develops]
Experiment proofs: [List what Experiments actually test]
Conclusion summaries: [List what Conclusion actually summarizes]
```

**Step 2: Cross-Reference**
For each Introduction claim, check:
- Is it in Method? → Yes/No/Partial
- Is it in Experiment? → Yes/No/Partial
- Is it in Conclusion? → Yes/No/Partial

**Step 3: Identify Breaks**
- Missing development → Critical
- Missing proof → Critical
- Missing conclusion mention → Major
- Contradiction → Critical

**Step 4: Paragraph-Level Check**
For each section:
- Read first sentence of each paragraph
- Check if sequence makes logical sense
- Identify gaps and contradictions

**Step 5: Sentence-Level Check**
For problematic paragraphs:
- Read sentence-by-sentence
- Identify missing/wrong connectors
- Flag logical jumps

#### 8.5 Logic Check Output Format

Add a dedicated section in the output:

```markdown
## 🔷 Logic Consistency Issues

### Argument Trace Breaks
[List claims that don't have full trace through paper]

### Section-Level Contradictions
[List contradictions between sections]

### Paragraph-Level Logic Gaps
[List gaps in paragraph sequences within sections]

### Sentence-Level Logic Breaks
[List sentence pairs with missing/wrong logical connection]
```

---

## Output Format

Generate a markdown file named `paper_fixes.md` with actionable items to fix.

### Output Template

```markdown
# Paper Writing Fixes

> Paper: [Paper Title]
> Date: [Check Date]
> Score: [1-10] | Critical: [count] | Major: [count] | Minor: [count]

---

## 🔷 Logic Consistency Issues

### Argument Trace Breaks
Claims that don't have complete support through the paper.

### [Claim Name]
- **Introduction claim**: "[quote from intro]"
- **Trace status**: Missing in [Method/Experiment/Conclusion]
- **Fix**: [Add support or remove claim]

---

## 🔴 Critical Fixes (Must Fix Before Submission)

These issues could lead to rejection. Fix immediately.

### [Issue Category]
- **Location**: [Section/Page/Line]
- **Problem**: [Description of the issue]
- **Fix**: [Specific action to take]
- **Example**: [If applicable, show before/after]

---

## 🟠 Major Fixes (Should Fix)

These issues weaken the paper's quality. Fix if time permits.

### [Issue Category]
- **Location**: [Section/Page/Line]
- **Problem**: [Description]
- **Fix**: [Specific action]

---

## 🟡 Minor Fixes (Nice to Fix)

These are polish items. Consider fixing for better readability.

### [Issue Category]
- **Location**: [Section/Page/Line]
- **Problem**: [Description]
- **Fix**: [Specific action]

---

## ✅ What Works Well

[List positive aspects - helps maintain strengths while fixing]

---

## 📋 Quick Fix Checklist

Copy-paste checklist for systematic fixes:

### Structure Fixes
- [ ] [Item 1]
- [ ] [Item 2]

### Language Fixes
- [ ] [Item 1]
- [ ] [Item 2]

### Content Fixes
- [ ] [Item 1]
- [ ] [Item 2]
```

### Issue Classification Guide

**Critical (🔴)**:
- Undefined key concepts
- Inconsistent arguments across sections
- Experiment results don't support claims
- **Argument trace breaks** (claim not developed/proved/concluded)
- **Section-level contradictions**
- Missing SOTA baselines
- Unjustified experiment settings
- Missing design rationale in methodology
- **Paragraph-level logic gaps** (missing essential paragraphs)

**Major (🟠)**:
- Abstract not self-contained
- Introduction lacks logical flow
- Related work incomplete
- Method structure unclear
- Missing analysis of results
- Story lacks significance/novelty justification
- **Sentence-level logic breaks** (missing/wrong connectors)
- Missing section summaries or transitions

**Minor (🟡)**:
- Language errors (wrong preposition, tense, etc.)
- Long sentences (>2 lines)
- Nested sentence structures
- Missing section summaries
- Figure/table formatting issues

### Language Error Format

For each language error found, output in this format:

```markdown
### Language Error
- **Location**: [Section name, approximate position]
- **Original**: "[exact text from paper]"
- **Correction**: "[corrected text]"
- **Rule**: [Brief explanation of the rule violated]
```

### Example Output

```markdown
# Paper Writing Fixes

> Paper: Deep Learning for Document Ranking
> Date: 2024-05-24
> Score: 7/10 | Critical: 3 | Major: 5 | Minor: 8

---

## 🔷 Logic Consistency Issues

### Argument Trace Breaks

#### "Robust to noise levels"
- **Introduction claim**: "Our method is robust to various noise levels in user feedback"
- **Trace status**:
  - ✓ Developed in Method (Section 3.2)
  - ✗ NOT tested in Experiment - only uses clean datasets
  - ✗ Missing in Conclusion
- **Fix**: Add noise experiments (vary noise levels) or narrow claim to tested scope

#### "First to use uncertainty for LTR exploration"
- **Introduction claim**: "We are the first to incorporate uncertainty into learning-to-rank exploration"
- **Trace status**:
  - ✗ NOT compared in Related Work section
- **Fix**: Add explicit comparison showing prior work doesn't use uncertainty

### Section-Level Contradiction

#### Introduction vs. Experiments
- **Introduction**: Claims "robust to noise"
- **Experiments**: Only tests clean data
- **Problem**: Claim unsupported by evidence
- **Fix**: Test noisy scenarios OR revise Introduction claim

### Paragraph-Level Logic Gap

#### Methodology Section
- **Location**: Methodology, paragraphs 3-4
- **Problem**: Para 3 describes problem formulation, Para 4 jumps to implementation details without explaining design rationale
- **Fix**: Insert paragraph: "To address [problem from Para 3], we need [requirements]. Our design choice is motivated by..."

### Sentence-Level Logic Break

#### Introduction paragraph 2
- **Sentences**: "Clicks are noisy." → "We propose uncertainty-aware ranking."
- **Problem**: No logical bridge - missing "why uncertainty helps with noise"
- **Fix**: Add: "Uncertainty estimation can identify unreliable clicks and guide exploration away from biased signals."

---

## 🔴 Critical Fixes (Must Fix Before Submission)

### Missing Concept Definition
- **Location**: Introduction, paragraph 3
- **Problem**: "Uncertainty-aware exploration" is used without definition
- **Fix**: Add definition before first use: "Uncertainty-aware exploration refers to..."
- **Example**: Before: "We propose uncertainty-aware exploration..." After: "Uncertainty-aware exploration, which estimates confidence in predictions to guide exploration, is proposed..."

### Argument-Experiment Mismatch
- **Location**: Experiments, Table 2 discussion
- **Problem**: Claims "our method significantly outperforms baselines on long queries" but Table 2 shows only 0.5% improvement
- **Fix**: Either revise the claim to match evidence, or add stronger evidence

### Argument Trace Break - Noise Robustness
- **Location**: Introduction paragraph 4 + Experiments
- **Problem**: Claims "robust to noise" but experiments only use clean data
- **Fix**: Add noise experiments OR revise claim to "robust to low-noise conditions"

---

## 🟠 Major Fixes (Should Fix)

### Introduction Logical Gap
- **Location**: Introduction, paragraph 2 to 3
- **Problem**: Jump from "clicks are noisy" to "we propose X" without explaining why existing methods fail
- **Fix**: Add bridge: "Existing debiasing methods [refs] address noise but ignore exploration bias, which..."

### Missing Baseline Citation
- **Location**: Table 1
- **Problem**: Baseline "ListMLE" appears without citation
- **Fix**: Add citation: "ListMLE [36]"

---

## 🟡 Minor Fixes (Nice to Fix)

### Language Error
- **Location**: Abstract
- **Original**: "Similar with traditional methods"
- **Correction**: "Similar to traditional methods"
- **Rule**: Use "similar to" not "similar with"

### Language Error
- **Location**: Related Work, paragraph 1
- **Original**: "most of existing studies"
- **Correction**: "most existing studies"
- **Rule**: Use "most" for unspecific things, "most of the" for specific

### Long Sentence
- **Location**: Methodology, paragraph 4
- **Problem**: Sentence spans 3 lines with multiple embedded clauses
- **Fix**: Split into 2-3 shorter sentences

---

## ✅ What Works Well

- Clear problem statement in introduction opening
- Good use of examples to explain abstract concepts
- Table 3 effectively shows improvement percentages
- Logical flow in problem formulation section

---

## 📋 Quick Fix Checklist

### Logic Fixes (Critical)
- [ ] Add noise experiments OR revise "robust to noise" claim
- [ ] Add Related Work comparison for "first to use uncertainty" claim
- [ ] Add design rationale paragraph in Methodology (between para 3-4)
- [ ] Add bridge sentence: "why uncertainty helps with noise" (Intro para 2)

### Structure Fixes
- [ ] Add definition for "uncertainty-aware exploration"
- [ ] Add bridge sentence between para 2-3 in Introduction

### Language Fixes
- [ ] Change "Similar with" → "Similar to" (Abstract)
- [ ] Change "most of existing" → "most existing" (Related Work)
- [ ] Split long sentence in Methodology para 4

### Content Fixes
- [ ] Add citation for ListMLE in Table 1
- [ ] Revise claim about long query improvement or add evidence
```

---

## Reference

This skill is based on lecture materials from "How to write research papers for Computer Science" by Qingyao Ai, covering:
- Lecture 1: Outline and motivation
- Lecture 2: General structure
- Lecture 3: Good story
- Lecture 4-5: Getting started and improving writing

Recommended reading: "Writing for Computer Science" by Justin Zobel (3rd Edition)
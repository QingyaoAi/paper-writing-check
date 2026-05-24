import os
import re
import pdfplumber

pdf_path = "paper.pdf"  # Will be replaced by SKILL
base_dir = os.path.dirname(pdf_path) or "."
base_name = os.path.splitext(os.path.basename(pdf_path))[0]
output_md = os.path.join(base_dir, f"{base_name}.md")


def extract_columns_from_page(page):
    """Extract text by separating words into left/right columns based on x-position."""
    words = page.extract_words(x_tolerance=2, y_tolerance=2)
    if not words:
        return ""

    # Detect column boundary using x-distribution histogram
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
        # Group by y-line (within 4px tolerance)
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
                    if gap > 2:  # insert space for gaps > 2px
                        line_text += " "
                line_text += w['text']
                last_x1 = w['x1']
            result.append(line_text.strip())

        # Remove blank lines
        result = [l for l in result if l.strip()]
        return "\n".join(result)

    left_text = words_to_text(left_words)
    right_text = words_to_text(right_words)

    # Combine: left column first, then right column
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

print(f"Saved: {output_md}")
print(f"Pages: {len(raw_pages)}")
print(f"Lines: {len(cleaned_text.split(chr(10)))}")

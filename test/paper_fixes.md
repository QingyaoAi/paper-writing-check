# Paper Writing Fixes

> Paper: Analysis of the Paragraph Vector Model for Information Retrieval (ICTIR 2016)
> Date: 2026-05-24
> Score: 7/10 | Critical: 3 | Major: 5 | Minor: 11

---

## Logic Consistency Issues

### Argument Trace Breaks

None detected. All three core claims have complete traces through the paper:

#### "Over-fitting on short documents produces length bias"
- **Introduction claim**: "the unregulated training process of PV is vulnerable to short document over-fitting that produces length bias in the final retrieval model"
- **Trace status**:
  - Developed in Method (Section 4.1) with mathematical analysis and gradient derivation
  - Tested in Experiment (Section 5.4.1) via iteration number study and Figures 2, 3, 6
  - Mentioned in Conclusion
- **Assessment**: Full trace present. L2 regularization addresses this effectively.

#### "Corpus-frequency negative sampling leads to improper weighting"
- **Introduction claim**: "the corpus-based negative sampling of PV leads to a weighting scheme for words that overly suppresses the importance of frequent words"
- **Trace status**:
  - Developed in Method (Section 4.2) with TF-ICF vs TF-IDF mathematical derivation
  - Tested in Experiment (Section 5.4.1) via EPV-DR-LM results and query 339 case study
  - Mentioned in Conclusion
- **Assessment**: Full trace present.

#### "Lack of word substitution modeling"
- **Introduction claim**: "the lack of word-context information makes PV unable to capture word substitution relationships"
- **Trace status**:
  - Developed in Method (Section 4.3) with syntagmatic vs paradigmatic analysis
  - Tested in Experiment via EPV-DRJ-LM results and case study (query 361)
  - Mentioned in Conclusion
- **Assessment**: Full trace present. Case study provides concrete evidence.

### Section-Level Contradictions

None detected. The three problems are consistently framed across Abstract, Introduction, Method, Experiments, and Conclusion.

### Paragraph-Level Logic Gaps

#### Introduction, paragraph on prior work [1]
- **Location**: Lines 8-9, discussion of Ai et al. [1]
- **Problem**: The paper cites Ai et al. [1] which proposed the same three modifications, then states "they did not give detailed analysis." The gap between "they didn't analyze" and "we analyze" needs a clearer bridge explaining what kind of analysis is new.
- **Fix**: Add: "Specifically, their analysis lacks formal derivation of how each modification affects the underlying language estimation, and does not systematically study the sensitivity to training hyperparameters."

#### Section 3.3 to Section 4 transition
- **Location**: End of Section 3.3, beginning of Section 4
- **Problem**: Section 3.3 presents initial results showing instability, then Section 4 begins analysis. The transition "which motivates us to further analyze the limitations" is acceptable but could be stronger.
- **Fix**: "This instability motivates a systematic analysis, through which we identify three distinct problems..."

### Sentence-Level Logic Breaks

#### Section 4.2, TF-ICF discussion
- **Sentences**: "However, TF-ICF is not a popular weighting scheme in IR. One direct reason is that ICF-based term weighting computes the discriminative ability of words only according to their frequency in the corpus..."
- **Problem**: The jump from "not popular" to "one direct reason" assumes the reader knows why popularity matters. The causal chain could be tighter.
- **Fix**: Add bridge: "This matters for retrieval because..." before explaining the limitation.

---

## Critical Fixes (Must Fix Before Submission)

### 1. Spelling Error: "decent" → "descent"
- **Location**: Section 1 (Introduction), line 7
- **Original**: "PV can be trained with stochastic gradient decent algorithm (SGD)"
- **Problem**: "decent" is a common spelling error for "descent" in "stochastic gradient descent." This is a well-known term in the ML/IR community.
- **Fix**: Change "decent" to "descent": "...stochastic gradient descent algorithm (SGD)..."

### 2. Grammar Error: "a ICF-like" → "an ICF-like"
- **Location**: Section 1 (Introduction), line 10
- **Original**: "leads to a ICF-like weighting scheme for words in documents"
- **Problem**: "ICF" starts with a vowel sound, so the article should be "an" not "a."
- **Fix**: Change to "...leads to an ICF-like weighting scheme..."

### 3. Insufficient Baselines for a 2016 IR Paper
- **Location**: Section 5.1 "Data Set and Baselines"
- **Problem**: Only two baselines (Query Likelihood and LDA-LM) are used. For a 2016 paper on neural embedding for IR, this is insufficient. At minimum, word-embedding-based baselines (e.g., the compositional models from Vulić et al. [23] and Mitra et al. [18] mentioned in Related Work, or the translation language model from Ganguly et al. [7] and Zuccon et al. [27]) should be included for comparison.
- **Fix**: Add at least one neural embedding baseline (e.g., the rank fusion model from [18] or the translation language model from [7, 27]) to the experiments table. These are already discussed in Related Work (Section 2.2) so the comparison is a natural extension.

---

## Major Fixes (Should Fix)

### 1. Typo: "probability Latent Semantic Indexing" → "probabilistic"
- **Location**: Section 2.1, line 15
- **Original**: "Hoffman [10] introduced the probability Latent Semantic Indexing (pLSI)"
- **Problem**: The correct name is "probabilistic Latent Semantic Indexing" (pLSI), not "probability."
- **Fix**: Change to "...the probabilistic Latent Semantic Indexing (pLSI)..."

### 2. Missing Oxford Comma and Conjunction in List
- **Location**: Section 2.1, line 13
- **Original**: "Example approaches include Jelinek-Mercer method, Absolute discounting, and Bayesian smoothing with Dirichlet priors"
- **Problem**: Missing "the" before "Jelinek-Mercer method." The Oxford comma is present, which is good, but the definite article is needed.
- **Fix**: Change to "Example approaches include the Jelinek-Mercer method, Absolute discounting, and Bayesian smoothing..."

### 3. Model Acronym Definitions Not Clear Before Use
- **Location**: Section 5.3, Tables 3-4
- **Problem**: The acronyms EPV-R, EPV-DR, EPV-DRJ are defined in bullet points in Section 5.3 but appear in Tables 3 and 4 without a clear summary. Readers must piece together what each stands for from the bullet list.
- **Fix**: Add a summary sentence or table footnote: "EPV-R = Enhanced PV with L2 Regularization; EPV-DR = EPV-R with Document-frequency negative sampling; EPV-DRJ = EPV-DR with Joint learning objective."

### 4. Abstract Density
- **Location**: Abstract
- **Problem**: The abstract is very dense — one long paragraph listing all three issues and the modifications. It also contains hyphenation artifacts from PDF extraction ("improvements," "intrinsic").
- **Fix**: Consider splitting the abstract into two paragraphs: (1) problem context and motivation, (2) the three issues and modifications. Fix all hyphenation artifacts in the source LaTeX.

### 5. Related Work: Authors' Own Prior Work [1] Under-Contrasted
- **Location**: Section 2.2, lines 19-22
- **Problem**: The prior work [1] is mentioned but not contrasted in detail. Since this paper builds directly on [1], the Related Work should more clearly delineate what [1] contributed vs. what this paper adds.
- **Fix**: Expand the [1] discussion: "While Ai et al. [1] introduced three modifications and reported positive results, they did not formally analyze why these modifications work, nor did they study the model's sensitivity to hyperparameters. Our work fills this gap by providing formal derivations and systematic analysis."

### 6. Section 4.1: Missing Design Rationale for L2 Length Factor
- **Location**: Section 4.1, Equation (5)
- **Problem**: The L2 regularization is introduced with the length factor `1/|d|` stated without sufficient justification. Why divide by document length specifically?
- **Fix**: Add explanation: "The length factor 1/|d| ensures that the regularization strength is proportional to document length, preventing the regularizer from disproportionately affecting short documents (which would worsen the bias we are trying to fix)."

---

## Minor Fixes (Nice to Fix)

### Language Errors

#### 1. "to a same latent semantic space" → "to the same"
- **Location**: Section 2.1, line 14
- **Original**: "projecting both documents and queries to a same latent semantic space"
- **Correction**: "projecting both documents and queries to the same latent semantic space"
- **Rule**: Use "the same" not "a same" — "same" requires a definite article.

#### 2. "wordbased" → "word-based"
- **Location**: Section 2.2, line 18
- **Original**: "improve the overall performance of wordbased models through rank fusions"
- **Correction**: "improve the overall performance of word-based models through rank fusions"
- **Rule**: Compound modifier needs a hyphen.

#### 3. Tense inconsistency in Related Work
- **Location**: Section 2.2, line 16
- **Original**: "Neural embedding models have received considerable attention"
- **Correction**: "Neural embedding models received considerable attention" or "have been receiving"
- **Rule**: Related Work: prefer past tense for specific prior work. "have received" is present perfect, which is acceptable for established trends but inconsistent with the predominantly past tense used for other citations. Alternatively, this is fine as a general statement — flag for awareness only.

#### 4. "high level semantic information" → "high-level"
- **Location**: Section 3.1, line 28
- **Original**: "The embedding process of PV-DBOW captures high level semantic information"
- **Correction**: "captures high-level semantic information"
- **Rule**: Compound adjective before noun needs a hyphen.

#### 5. "three modifications on" → "three modifications to"
- **Location**: Section 1, line 8
- **Original**: "they introduced three modifications on the original PV-DBOW"
- **Correction**: "they introduced three modifications to the original PV-DBOW"
- **Rule**: Use "modifications to" not "modifications on."

#### 6. "theoretic" → "theoretical"
- **Location**: Section 1, line 10
- **Original**: "we conduct both a theoretic and empirical analysis"
- **Correction**: "we conduct both a theoretical and empirical analysis"
- **Rule**: "Theoretical" is the standard form paired with "empirical" in academic writing. "Theoretic" is less common and sounds archaic.

#### 7. "analysis on" → "analysis of"
- **Location**: Section 1, line 10 and Conclusion, line 135
- **Original**: "we conduct both a theoretic and empirical analysis on PV-DBOW" / "we study PV-DBOW with both theoretic and empirical analysis"
- **Correction**: "analysis of PV-DBOW"
- **Rule**: Per the SKILL error table: "analysis on Amazon datasets" → "analysis with Amazon datasets." More generally, "analysis of" is the standard collocation.

#### 8. "discussions...focuses" → "discussions...focus"
- **Location**: Section 6 (Conclusion), line 136
- **Original**: "Although the discussions of this paper mainly focuses on PV-DBOW for IR"
- **Correction**: "Although the discussions of this paper mainly focus on PV-DBOW for IR"
- **Rule**: Subject-verb agreement — "discussions" is plural, so the verb should be "focus" not "focuses."

#### 9. "Most of the documents" → "Most documents"
- **Location**: Section 5.4.4, line 133
- **Original**: "because most of the documents in Robust04 do not contain the exact matching"
- **Correction**: "because most documents in Robust04 do not contain the exact matching"
- **Rule**: Per the SKILL error table: "most of existing methods" → "most existing methods." Use "most" for unspecific things.

#### 10. "a range of research" — acceptable but worth checking
- **Location**: Section 1, line 6
- **Original**: "This has led to a range of research that incorporates topic models"
- **Assessment**: "Research" is uncountable, so "a range of research" is grammatically acceptable. However, "a range of studies" or "a range of research efforts" would be clearer.
- **Rule**: "research" is uncountable — do not pluralize. "A range of research" is borderline; prefer "a range of studies."

#### 11. "join objective" → "joint objective"
- **Location**: Section 5.4.2, line 124
- **Original**: "By incorporating document-frequency based negative sampling strategy and the join objective"
- **Correction**: "and the joint objective"
- **Rule**: The paper uses "joint learning objective" elsewhere — "join" is a typo.

---

## What Works Well

- **Clear three-part argument structure**: The paper's three problems (over-fitting, noise distribution, word substitution) are clearly stated, analyzed, and experimentally validated.
- **Mathematical rigor**: The derivations in Sections 4.1-4.3 provide formal justification for each modification, going beyond empirical observation.
- **Effective case studies**: The case study on query 361 ("clothing sweatshops") concretely demonstrates the word substitution problem and its solution.
- **Logical flow in problem formulation**: Section 3 provides a clear foundation before the analysis in Section 4.
- **Incremental ablation**: The experiment design (PV-LM → EPV-R-LM → EPV-DR-LM → EPV-DRJ-LM) cleanly isolates the contribution of each modification.
- **Hyperparameter sensitivity analysis**: Sections 5.4.2 and 5.4.3 provide useful insights beyond the main results.
- **Good Related Work coverage**: The paper covers both topic model smoothing and neural embedding approaches, with clear connections to its own work.
- **Self-contained Introduction**: The Introduction clearly states the three problems, the approach, and the paper structure.

---

## Quick Fix Checklist

### Logic Fixes (Critical)
- [ ] Fix "decent" → "descent" in "stochastic gradient descent" (Section 1)
- [ ] Fix "a ICF-like" → "an ICF-like" (Section 1)
- [ ] Add at least one neural embedding baseline to experiments (Section 5.1)

### Structure Fixes
- [ ] Define EPV-DR, EPV-DRJ, EPV-R acronyms clearly (before Section 5.3 or in table footnote)
- [ ] Add clearer bridge between prior work [1] and this paper's contribution in Introduction
- [ ] Add explicit transition at start of Section 4 ("Through this analysis, we identify three problems...")
- [ ] Expand Related Work discussion of authors' own prior work [1]
- [ ] Add design rationale for `1/|d|` length factor in L2 regularization (Section 4.1)

### Language Fixes
- [ ] Fix "probability Latent Semantic Indexing" → "probabilistic" (Section 2.1)
- [ ] Fix "decent" → "descent" (Section 1)
- [ ] Fix "a ICF-like" → "an ICF-like" (Section 1)
- [ ] Fix "to a same" → "to the same" (Section 2.1)
- [ ] Fix "wordbased" → "word-based" (Section 2.2)
- [ ] Fix "three modifications on" → "three modifications to" (Section 1)
- [ ] Fix "theoretic" → "theoretical" (Section 1)
- [ ] Fix "analysis on" → "analysis of" (Section 1, Section 6)
- [ ] Fix "discussions...focuses" → "discussions...focus" (Section 6)
- [ ] Fix "Most of the documents" → "Most documents" (Section 5.4.4)
- [ ] Fix "join objective" → "joint objective" (Section 5.4.2)
- [ ] Fix "high level" → "high-level" (Section 3.1)
- [ ] Add "the" before "Jelinek-Mercer method" (Section 2.1)

### Content Fixes
- [ ] Consider splitting abstract into two paragraphs for readability
- [ ] Fix hyphenation artifacts in source LaTeX (documentfrequency → document-frequency, worddocument → word-document, etc.)
- [ ] Add bridge sentence between TF-ICF analysis and DF-based solution (Section 4.2)

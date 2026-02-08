# Token-Based Code Plagiarism Detection using RKRGST

This project implements a **token-based plagiarism detection system** using **legible code normalization** and the **Running Karp–Rabin Greedy String Tiling (RKRGST)** algorithm.  
It is designed to detect **structural and logical similarity** between code submissions while remaining interpretable and language-agnostic.

---

## Overview

The pipeline performs the following steps:

1. Load code submissions from a CSV dataset  
2. Normalize source code into readable token sequences  
3. Compare programs using RKRGST  
4. Compute similarity scores  
5. Generate plagiarism verdicts  

Each row in the dataset represents **one complete program**.

---

## Dataset Format

The input CSV must contain **four columns in order**:

| Column Name    | Description                            |
|---------------|----------------------------------------|
| `userId`       | Unique user identifier                 |
| `problemTitle` | Coding problem name                    |
| `language`     | Programming language                  |
| `code`         | Full source code (single cell)         |

---

## Code Normalization

Normalization removes superficial differences while preserving program structure.

### Normalization Rules

- Removes comments (`//`, `#`, `/* */`)
- Collapses extra whitespace
- Replaces identifiers with `VAR0`, `VAR1`, ...
- Replaces numeric literals with `NUM`
- Replaces data types with `TYPE`
- Preserves:
  - Control-flow keywords (`if`, `for`, `while`, etc.)
  - Operators and punctuation
  - Execution order and structure

Identifier mappings are **local to each program**.

---

## Plagiarism Detection Algorithm (RKRGST)

The system uses **Running Karp–Rabin Greedy String Tiling (RKRGST)**, a well-established algorithm used in plagiarism detection systems such as MOSS.

### How RKRGST Works

- Compares two token sequences
- Repeatedly finds the **longest matching contiguous token sequence**
- Marks matched regions to prevent reuse
- Continues until no match of length ≥ 3 tokens remains
- Produces a set of non-overlapping matching tiles

This approach is robust against:
- Variable renaming
- Minor formatting changes
- Small local edits

---

## Similarity Calculation

Similarity between two programs is computed as:

similarity = (2 × matched_tokens) / (tokens_program1 + tokens_program2)

This yields a score between `0` and `1`.

---

## Plagiarism Verdicts

| Similarity Score | Verdict                      |
|------------------|------------------------------|
| ≥ 0.75           | HIGH PLAGIARISM DETECTED     |
| ≥ 0.40           | MODERATE PLAGIARISM DETECTED |
| ≥ 0.20           | LOW PLAGIARISM DETECTED      |
| < 0.20           | NO SIGNIFICANT PLAGIARISM    |

---

## Reference-Based Comparison

One program is selected as the reference using:

python:
REFERENCE_INDEX = 3
All other programs are compared against it, and a detailed report is printed for each comparison.

Output

For every comparison, the script reports:
Program indices and languages
Token counts
Number of matching tiles
Total matched tokens
Similarity percentage
Final plagiarism verdict

How to Run

1. Set the dataset path:
   CSV_PATH = "/content/plag_test_2 - trapping.csv"
2. Run the script:
   python main.py
3. Dependencies
   Python 3.x
   pandas
Notes

Token-based (not AST or semantic analysis)
Computationally expensive for very large datasets
Best suited for academic, research, or controlled environments

License

Internal / Educational / Research Use

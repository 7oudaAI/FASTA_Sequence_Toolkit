# FASTA Sequence Quality and Statistics Toolkit

**Course:** Introduction to Bioinformatics  
**Project:** Project 1 - FASTA Sequence Quality and Statistics Toolkit  
**University:** Benha University, Faculty of Computers and Artificial Intelligence  
**Submitted to:** Elzahraa Eslam, Teaching Assistant  
**Submitted by:** Mahmoud Abo Taleb and Mohamed Elsayed  
**Academic year:** 2026-2027

## Overview

This command-line Python project reads one or more DNA records in FASTA format, validates the supported nucleotide symbols, calculates sequence statistics, performs reverse/complement operations, searches a motif and its reverse complement, identifies the longest and shortest records, and exports TXT and CSV summaries.

## Features

- Read multi-record FASTA files and retain each record identifier.
- Validate sequences against the supported alphabet: `A`, `T`, `G`, `C`, and `N`.
- Report empty files, empty records, and unsupported characters.
- Calculate sequence length, nucleotide counts, GC content, and nucleotide percentages.
- Generate reverse, complement, and reverse-complement sequences.
- Search for a motif and its reverse complement, including overlapping matches.
- Identify the longest and shortest records.
- Export a human-readable TXT report and a CSV statistics summary.

## Requirements

- Python 3.10 or later is recommended in accordance with the course project portfolio.
- No third-party Python packages are required. The code uses Python standard-library modules.

## Project Structure

```text
FASTA_Sequence_Quality_Toolkit_Submission/
├── main.py
├── manual_tests.py
├── README.md
├── data/
│   ├── sample.fasta
│   ├── test_empty.fasta
│   ├── test_empty_file.fasta
│   └── test_invalid.fasta
├── output/
└── documentation/
    ├── Technical_Report.docx
    ├── Technical_Report.pdf
    ├── User_Guide.docx
    ├── User_Guide.pdf
    ├── Testing_Documentation.docx
    ├── Testing_Documentation.pdf
    ├── Project_Presentation.pptx
    └── Project_Presentation.pdf
```

`test_empty_file.fasta` is intentionally a zero-byte file. It is used to represent a physically empty FASTA input.

## Run the Program

Open a terminal in the project root and execute:

```bash
python main.py
```

The submitted `main.py` entry point runs the 28 automated unit tests first and then opens the interactive menu. Choose option `1` to load a FASTA file, for example:

```text
data/sample.fasta
```

After loading a file, choose options `2` to `7` for individual operations, or option `8` to run the combined workflow. Option `0` exits the program.

## Run Automated Unit Tests Only

To execute the unit tests without starting the interactive menu, run:

```bash
python -m unittest main.TestFastaToolkit -v
```

The `output/` directory must exist because some tests write report files into it. It is included in the submitted folder.

## Run Manual Checks

```bash
python manual_tests.py
```

The manual check script prints the checks to the console and writes `manual_test_report.txt` and `manual_test_statistics.csv` into `output/`.

## Output Files

When option `7` or option `8` is selected with valid input, the program creates:

- `output/report.txt` - detailed text report for each FASTA record.
- `output/statistics.csv` - tabular sequence statistics.

## Important Implementation Notes

- FASTA sequence lines are joined per record, and leading/trailing whitespace is stripped from each line. Internal whitespace is not removed character by character.
- Validation accepts `A`, `T`, `G`, `C`, and `N`, without case sensitivity. The stored sequence text is not fully normalized to uppercase.
- GC content and nucleotide percentages use total sequence length as the denominator, including `N` positions.
- Motif positions are zero-based start positions. Overlapping windows are checked.
- The program is an educational sequence-analysis tool, not an organism-identification, clinical, or diagnostic system.

## Verification Snapshot

The automated test suite was run in the prepared submission folder: **28 tests executed, 28 passed, 0 failures, and 0 errors**. The manual test script also completed all eight sections. See `documentation/Testing_Documentation.pdf` for the detailed test inventory and verification notes.

## Documentation

- `documentation/Technical_Report.pdf` - project scope, implementation, calculations, results, biological interpretation, and limitations.
- `documentation/User_Guide.pdf` - setup, menu options, usage, and troubleshooting.
- `documentation/Testing_Documentation.pdf` - automated test inventory and manual verification record.
- `documentation/Project_Presentation.pptx` - presentation deck for the section discussion.
- `documentation/Project_Presentation.pdf` - printable/preview copy of the slides.

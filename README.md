# PDF Merger

A small Python command-line tool to merge multiple PDF files into a single PDF.

## Requirements

- Python 3.11+ recommended
- Install dependencies with:

```bash
python -m pip install -r requirements.txt
```

## Usage

```bash
python pdf_merger.py input1.pdf input2.pdf -o merged.pdf
```

Options:

- `-o`, `--output`: output file path (default: `merged.pdf`)
- `--overwrite`: overwrite the output file if it already exists

## Example

```bash
python pdf_merger.py chapter1.pdf chapter2.pdf appendix.pdf -o book.pdf --overwrite
```

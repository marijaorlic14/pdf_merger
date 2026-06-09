from argparse import ArgumentParser
from pathlib import Path

from pypdf import PdfMerger


def merge_pdfs(input_files: list[Path], output_file: Path, overwrite: bool) -> None:
    if output_file.exists() and not overwrite:
        raise FileExistsError(
            f"Output file '{output_file}' already exists. Use --overwrite to replace it."
        )

    output_file.parent.mkdir(parents=True, exist_ok=True)

    merger = PdfMerger()
    for pdf_path in input_files:
        if not pdf_path.exists():
            raise FileNotFoundError(f"Input file '{pdf_path}' not found.")
        if pdf_path.suffix.lower() != ".pdf":
            raise ValueError(f"Input file '{pdf_path}' is not a PDF.")
        merger.append(str(pdf_path))

    merger.write(str(output_file))
    merger.close()


def parse_args() -> tuple[list[Path], Path, bool]:
    parser = ArgumentParser(description="Merge multiple PDF files into one PDF.")
    parser.add_argument(
        "pdfs",
        nargs="+",
        help="PDF files to merge in order.",
    )
    parser.add_argument(
        "-o",
        "--output",
        default="merged.pdf",
        help="Output PDF file path (default: merged.pdf).",
    )
    parser.add_argument(
        "--overwrite",
        action="store_true",
        help="Overwrite the output file if it already exists.",
    )
    args = parser.parse_args()

    input_files = [Path(path) for path in args.pdfs]
    output_file = Path(args.output)
    return input_files, output_file, args.overwrite


def main() -> None:
    input_files, output_file, overwrite = parse_args()
    merge_pdfs(input_files, output_file, overwrite)
    print(f"Merged {len(input_files)} files into '{output_file}'.")


if __name__ == "__main__":
    main()

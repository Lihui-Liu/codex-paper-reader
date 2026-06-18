from pathlib import Path
import argparse
import fitz  # PyMuPDF


def extract_pdf_text(pdf_path: Path, output_path: Path) -> None:
    if not pdf_path.exists():
        raise FileNotFoundError(f"PDF file not found: {pdf_path}")

    doc = fitz.open(pdf_path)
    chunks = []

    for page_number, page in enumerate(doc, start=1):
        text = page.get_text("text")
        chunks.append(f"\n\n--- Page {page_number} ---\n\n{text}")

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text("\n".join(chunks), encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description="Extract text from a PDF paper.")
    parser.add_argument("pdf", help="Path to the PDF paper")
    parser.add_argument(
        "-o",
        "--output",
        default=None,
        help="Output Markdown/text file path",
    )
    args = parser.parse_args()

    pdf_path = Path(args.pdf)

    if args.output is None:
        output_path = Path("outputs") / f"{pdf_path.stem}.extracted.md"
    else:
        output_path = Path(args.output)

    extract_pdf_text(pdf_path, output_path)
    print(f"Extracted text saved to: {output_path}")


if __name__ == "__main__":
    main()
import fitz  # PyMuPDF library for PDF merging
from typing import List
import os

def merge_pdfs(pdf_files: List[str], output_file: str) -> None:
    """
    Merge multiple PDF files into one.

    Args:
        pdf_files (List[str]): List of paths to the PDF files to be merged.
        output_file (str): Path to the output PDF file.

    Raises:
        FileNotFoundError: If any of the input PDF files are not found.
        ValueError: If the number of input PDF files is less than 2.
    """
    if len(pdf_files) < 2:
        raise ValueError("At least two PDF files must be provided")

    try:
        # Open each PDF file
        with fitz.open(pdf_files[0]) as pdf1, \
             fitz.open(pdf_files[1]) as pdf2, \
             open(output_file, 'wb') as output_pdf:
            # Iterate over the pages of both PDFs
            for page in range(max(pdf1.page_count, pdf2.page_count)):
                try:
                    # Get the current page from each PDF
                    page1 = pdf1.get_page(page)
                    page2 = pdf2.get_page(page)

                    # Extract the image data from each page
                    image1 = page1.extract_image()
                    image2 = page2.extract_image()

                    # Combine the images into a single image
                    combined_image = (image1[0] + image2[0]) // 2

                    # Save the combined image to the output PDF
                    output_pdf.write(combined_image)
                except fitz.DocumentError as e:
                    print(f"Error processing page {page}: {e}")
    except FileNotFoundError as e:
        raise FileNotFoundError("One or more input PDF files not found") from e


def main() -> None:
    """
    Example usage of the merge_pdfs function.
    """
    pdf_files = ["input1.pdf", "input2.pdf"]
    output_file = "output.pdf"
    merge_pdfs(pdf_files, output_file)
    print("PDFs merged successfully")


if __name__ == "__main__":
    main()
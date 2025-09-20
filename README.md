# PDF Text Editor

This Python script finds and replaces text within a PDF document while attempting to preserve the original text's formatting, including position, size, and color.

## Features

- **Text Replacement**: Searches for a specific string (`old_text`) in a PDF and replaces all occurrences with a new string (`new_text`).
- **Format Preservation**: Aims to maintain the visual characteristics of the replaced text:
    - **Position**: The new text is placed at the same (x, y) coordinates as the original.
    - **Font Size**: The new text uses the same font size.
    - **Color**: The new text is rendered in the same color.
- **Page-by-Page Processing**: Iterates through every page of the input PDF to ensure all occurrences are replaced.

**Note on Fonts**: The script currently uses a standard font (`Helvetica`) for the new text, as embedding the exact original font can be complex. For many documents, this is a sufficient approximation.

## Requirements

You need to have Python installed, along with the `PyMuPDF` library.

- **Python 3.x**
- **PyMuPDF**: A high-performance Python library for data extraction, analysis, and manipulation of PDF documents.

## Installation

1.  **Clone the repository or download the script.**

2.  **Install the required Python library using pip:**

    ```sh
    pip install PyMuPDF
    ```

## How to Use

1.  Place the PDF you want to edit in the same directory as the script and name it `input.pdf` (or update the path in the script).

2.  Open the `pdf_editor.py` script in a text editor.

3.  Locate the example usage section at the bottom of the file:

    ```python
    # Example usage
    edit_pdf_preserve_format("input.pdf", "output.pdf", "RECOMMENDED BY", "APPROVED BY")
    ```

4.  Modify the arguments for the `edit_pdf_preserve_format` function:
    - **`input_path`**: The path to your source PDF file (e.g., `"input.pdf"`).
    - **`output_path`**: The desired name for the edited PDF file (e.g., `"output.pdf"`).
    - **`old_text`**: The text string you want to find and replace.
    - **`new_text`**: The text string you want to insert.

5.  **Run the script from your terminal:**

    ```sh
    python pdf_editor.py
    ```

6.  After the script finishes, a new file (e.g., `output.pdf`) will be created in the same directory with the text replaced.
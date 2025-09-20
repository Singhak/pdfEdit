import fitz  # PyMuPDF

def int_to_rgb(color_int):
    """Convert int color to normalized RGB tuple (0-1)"""
    r = ((color_int >> 16) & 255) / 255
    g = ((color_int >> 8) & 255) / 255
    b = (color_int & 255) / 255
    return (r, g, b)

def edit_pdf_preserve_format(input_path, output_path, old_text, new_text):
    pdf = fitz.open(input_path)

    for page_num in range(len(pdf)):
        page = pdf[page_num]
        blocks = page.get_text("dict")["blocks"]
        print(f"Processing page {page_num + 1}/{len(pdf)}")  # Debug: page number
        for b in blocks:
            for line in b.get("lines", []):
                print(f"{line}")  # Debug: print span details
                for span in line.get("spans", []):
                    if old_text in span["text"]:
                        x, y = span["origin"]
                        font_size = span["size"]
                        font_name = span["font"]
                        color_int = span["color"]
                        rgb_color = int_to_rgb(color_int)
                        original_text = span["text"]
                        replaced_text = original_text.replace(old_text, new_text)

                        # Use bounding box from the span
                        rect = fitz.Rect(span["bbox"])

                        # Redact old text
                        page.add_redact_annot(rect, fill=(1, 1, 1))
                        page.apply_redactions()

                        # Insert new text at same position
                        page.insert_text(
                            (x, y),
                            replaced_text,
                            fontsize=font_size,
                            fontname="helv",  # Standard font
                            color=rgb_color,
                        )

    pdf.save(output_path)
    pdf.close()
    print(f"PDF saved as: {output_path}")

# Example usage
edit_pdf_preserve_format("input.pdf", "output.pdf", "RECOMMENDED BY", "APPROVED BY")

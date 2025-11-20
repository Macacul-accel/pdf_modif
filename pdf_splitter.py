from pypdf import PdfReader, PdfWriter

def split_pdf(input_file, output_prefix):
    reader = PdfReader(input_file)
    num_pages = len(reader.pages)

    for i in range(num_pages):
        writer = PdfWriter()
        writer.add_page(reader.pages[i])

        output_file = f"{output_prefix}_page{i + 1}.pdf"
        with open(output_file, "wb") as output_pdf:
            writer.write(output_pdf)
            print(f"Page {i + 1} -> {output_file}")
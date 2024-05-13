import os
from pdfminer.high_level import extract_text

def convert_pdf_to_markdown(pdf_path, markdown_path):
    # Extract text from PDF
    text = extract_text(pdf_path)
    
    # Write text to Markdown file
    with open(markdown_path, "w", encoding="utf-8") as markdown_file:
        markdown_file.write(text)

def convert_pdfs_to_markdown(input_folder, output_folder):
    # Create the output folder if it doesn't exist
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    # Iterate over all PDF files in the input folder
    for filename in os.listdir(input_folder):
        if filename.endswith(".pdf"):
            pdf_path = os.path.join(input_folder, filename)
            # Generate the output Markdown filename
            markdown_filename = os.path.splitext(filename)[0] + ".md"
            markdown_path = os.path.join(output_folder, markdown_filename)
            # Convert PDF to Markdown
            convert_pdf_to_markdown(pdf_path, markdown_path)
            print(f"Converted {pdf_path} to {markdown_path}")

if __name__ == "__main__":
    input_folder = "data/files"
    output_folder = "data/markdown_files"
    convert_pdfs_to_markdown(input_folder, output_folder)

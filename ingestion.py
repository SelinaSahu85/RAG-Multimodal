import fitz
import os


# 1. EXTRACT TEXT 
def extract_text(pdf_path):
    doc = fitz.open(pdf_path)
    text_data = {}

    for i, page in enumerate(doc):
        text = page.get_text()

        if text.strip():
            text = " ".join(text.split())  # clean formatting
            text_data[i + 1] = text   # store by page

    return text_data


# 2. EXTRACT TABLES (PAGE-WISE)
def extract_tables(pdf_path):
    doc = fitz.open(pdf_path)
    table_data = {}

    for i, page in enumerate(doc):
        tables = page.find_tables()

        page_tables = []

        if tables.tables:
            for table in tables.tables:
                data = table.extract()

                # ✅ Keep table structure intact
                table_text = "\n".join([
                    " | ".join([str(cell) if cell else "" for cell in row])
                    for row in data
                ])

                page_tables.append(table_text)

        if page_tables:
            table_data[i + 1] = page_tables

    return table_data


# 3. COMBINE (PAGE-WISE OUTPUT)
def combine_pagewise(text_data, table_data, pdf_name):

    all_pages = sorted(set(list(text_data.keys()) + list(table_data.keys())))

    for page in all_pages:

        print("\n")
        print(f"📄 {pdf_name} | PAGE {page}")
        print("\n")

        # ✅ TEXT (limit to 500 chars)
        if page in text_data:
            print("🔹 TEXT:\n")
            print(text_data[page][:500])  

        # ✅ TABLES (limit to 500 chars)
        if page in table_data:
            print("\n🔸 TABLE(S):\n")

            for idx, table in enumerate(table_data[page]):
                print(f"Table {idx + 1}:\n")
                print(table) 
                print("\n" + "-"*50)



# 4. RUN FOR FOLDER
main_folder = r"D:\OneDrive - Coforge Limited\Documents\RAG-Multimodal\data\raw"

for root, dirs, files in os.walk(main_folder):
    for file in files:
        if file.endswith(".pdf"):
            pdf_path = os.path.join(root, file)

            print(f"\n\n🚀 PROCESSING: {file}")

            text_data = extract_text(pdf_path)
            table_data = extract_tables(pdf_path)

            combine_pagewise(text_data, table_data, file)

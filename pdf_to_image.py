from pdf2image import convert_from_path
import os

# Output Folder for Storing Converted Images
folder = "Converted_Images"
os.makedirs(folder, exist_ok=True)

# Covert PDF to Images
old_pdf = convert_from_path("Handwritten_Notebook.pdf", dpi = 300,
                            poppler_path=r"C:\Users\admin\OneDrive\Desktop\Python_Projects\Pdf_To_Image_Converter\poppler-25.07.0\Library\bin")

# Save Images in Folder
for i, page in enumerate(old_pdf, 1):
    page.save(f"{folder}/Page_{i}.jpg", "JPEG")

print("Pdf is converted to Image Successfully in ",folder)
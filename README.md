<h1>📄 PDF to Image Converter</h1>

<p>This project converts a PDF file into images using <b>Python</b> and the <b>pdf2image</b> library.</p>

<h2>⚙️ Requirements</h2>
<ul>
  <li>Python 3</li>
  <li>pdf2image library (<code>pip install pdf2image</code>)</li>
  <li>Poppler (required for pdf2image)</li>
</ul>

<h2>▶️ How It Works</h2>
<ol>
  <li>It reads the PDF file (<code>Handwritten_Notebook.pdf</code>).</li>
  <li>Converts each page into a high-quality image.</li>
  <li>Saves all images inside a folder called <b>Converted_Images</b>.</li>
</ol>

<h2>💻 Code</h2>

<pre>
<code>
from pdf2image import convert_from_path
import os

# Output Folder for Storing Converted Images
folder = "Converted_Images"
os.makedirs(folder, exist_ok=True)

# Convert PDF to Images
old_pdf = convert_from_path("Handwritten_Notebook.pdf", dpi = 300,
                            poppler_path=r"C:\Users\admin\OneDrive\Desktop\Python_Projects\Pdf_To_Image_Converter\poppler-25.07.0\Library\bin")

# Save Images in Folder
for i, page in enumerate(old_pdf, 1):
    page.save(f"{folder}/Page_{i}.jpg", "JPEG")

print("Pdf is converted to Image Successfully in ", folder)
</code>
</pre>

<h2>📂 Output</h2>
<p>After running the code, a folder named <b>Converted_Images</b> will be created containing images like:</p>

<pre>
Converted_Images/
 ├── Page_1.jpg
 ├── Page_2.jpg
 ├── Page_3.jpg
 ...
</pre>

<h2>✅ Result</h2>
<p>All pages of the PDF will be saved as images inside the <b>Converted_Images</b> folder.</p>
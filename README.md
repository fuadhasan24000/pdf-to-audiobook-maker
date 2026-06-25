# pdf-to-audiobook-maker
convert pdf book to audio book
PDF to Audiobook Converter 📚🔊
A lightweight Python script that extracts text from specific pages of a PDF file and converts it into a high-quality, natural-sounding MP3 audiobook using Microsoft Edge's Text-to-Speech (TTS) engine.

🚀 Features
Custom Page Extraction: Extract text from a specific range of pages (e.g., Chapter 1 only).

Smart Text Formatting: Formats sentences nicely by replacing newlines and adding clean breaks.

Expressive Neural Voices: Utilizes edge-tts for highly realistic, non-robotic voice generation.

Asynchronous Processing: Powered by asyncio for fast and efficient audio generation.

Custom Speed Controls: Easily adjust the playback rate (e.g., +10% or -5%).

🛠️ Prerequisites
Make sure you have Python 3.7+ installed on your system.

Dependencies
This project relies on the following external libraries:

pdfplumber (for accurate PDF text extraction)

edge-tts (for Microsoft Edge Neural TTS)

📦 Installation & Setup
Clone the repository:

Bash
git clone https://github.com/your-username/pdf-to-audiobook.git
cd pdf-to-audiobook
Install the required packages:

Bash
pip install pdfplumber edge-tts
Prepare your file:
Place the PDF you want to convert into the root directory of the project and rename it to book.pdf (or update the file name inside the script).

⚙️ How to Customize
Open main.py (or your script name) and tweak the parameters at the bottom of the file to fit your needs:

Python
# Choose which pages to extract (e.g., pages 22 to 32)
extract_pdf_pages(22, 32)

if __name__ == "__main__":
    input_txt = "book.txt"
    output_audio = "audiobook.mp3"
    
    # Change the voice actor (e.g., "en-US-GuyNeural", "en-GB-SoniaNeural", etc.)
    selected_voice = "en-IN-NeerjaExpressiveNeural" 
    
    # Adjust speed (e.g., "+10%" to speed up, "-10%" to slow down)
    speech_speed = "+0%" 
💻 Usage
Run the script using your terminal:

Bash
python main.py
What happens behind the scenes?
The script reads pages 22 to 32 of book.pdf.

It generates a temporary processed text file called book.txt.

The edge-tts engine reads book.txt and compiles it into your final audiobook.mp3 file.

🤝 Contributing
Contributions, issues, and feature requests are welcome! Feel free to check the issues page.

📜 License
This project is open source and available under the MIT License.

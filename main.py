import pdfplumber
import asyncio
import edge_tts
def extract_pdf_pages(first,last):
    with pdfplumber.open("book.pdf") as pdf:
        with open("book.txt","w",encoding="utf-8") as f:
            for i in range(first-1,last):
                page= pdf.pages[i].extract_text().replace("\n"," ").replace(".",".\n")
                f.write(page)

async def text_file_to_speech(txt_file_path, output_mp3_path, voice, speed_rate):
    try:
        with open(txt_file_path, "r", encoding="utf-8") as file:
            text_content = file.read()
        if not text_content.strip():
            print("Error: The text file is empty.")
            return
        print(f"Processing text...")
        print(f"Voice: {voice} | Speed: {speed_rate}")
        communicate = edge_tts.Communicate(text_content, voice, rate=speed_rate)
        await communicate.save(output_mp3_path)
        print(f"🎉 Success! Your audiobook has been saved to: {output_mp3_path}")
    except FileNotFoundError:
        print(f"Error: The file '{txt_file_path}' could not be found.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
extract_pdf_pages(22,32)

if __name__ == "__main__":
    input_txt = "book.txt"
    output_audio = "audiobook.mp3"
    selected_voice = "en-IN-NeerjaExpressiveNeural"
    speech_speed = "+0%"
    asyncio.run(text_file_to_speech(
        input_txt,
        output_audio,
        voice=selected_voice,
        speed_rate=speech_speed
    ))

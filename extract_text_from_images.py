import os
import openai
from PIL import Image
from pathlib import Path
import pytesseract

def read_api_key(secret_path=".secret"):
    with open(secret_path, "r") as f:
        line = f.read().strip()
        # Parse key if in format SECRET_KEY=...
        if line.startswith("SECRET_KEY="):
            return line.split("=", 1)[1]
        return line

def get_image_paths(directory):
    p = Path(directory)
    return sorted(p.glob("*.jpg"))

def extract_raw_text_from_image(image_path):
    image = Image.open(image_path)
    text = pytesseract.image_to_string(image)
    return text

def process_text_with_gpt(raw_text, model="gpt-4o"):
    prompt = (
        "The following text was extracted from an image with multiple columns. "
        "Please reorder the text to reflect the correct reading order: process the outside left column first, "
        "then each column left to right, top to bottom. Return the cleaned and ordered text as plain text.\n\n"
        f"Raw extracted text:\n{raw_text}"
    )
    response = openai.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": "You are an assistant that cleans and orders OCR text from multi-column images."},
            {"role": "user", "content": prompt},
        ],
    )
    return response.choices[0].message.content.strip()

def main():
    api_key = read_api_key()
    openai.api_key = api_key

    image_dir = "./understandanything"
    output_file = "extracted_text.txt"

    image_paths = get_image_paths(image_dir)

    all_text = []
    for image_path in image_paths:
        print(f"Processing {image_path}...")
        raw_text = extract_raw_text_from_image(str(image_path))
        ordered_text = process_text_with_gpt(raw_text)
        all_text.append(ordered_text)
        all_text.append("\n\n--- Page Break ---\n\n")

    with open(output_file, "w", encoding="utf-8") as f:
        f.write("\n".join(all_text))

    print(f"Extraction complete. Text saved to {output_file}")

if __name__ == "__main__":
    main()
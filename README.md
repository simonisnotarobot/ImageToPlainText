# ImageToPlainText

This project extracts text from images using OCR and OpenAI's GPT-4o model for column-aware text ordering.

## Features

- Uses `pytesseract` for local OCR extraction from images.
- Uses OpenAI GPT-4o to reorder and clean OCR text from multi-column images.
- Processes all JPG images in the `./understandanything` directory.
- Saves the combined extracted and ordered text into a single plain text file.
- Reads OpenAI API key from a local `.secret` file.

## Setup

1. Install dependencies:

```bash
pip install -r requirements.txt
```

2. Install Tesseract OCR engine on your system (required by pytesseract):

- On Ubuntu/Debian:

```bash
sudo apt-get install tesseract-ocr
```

- OnI will now write the complete README.md file describing the project.

<write_to_file>
<path>README.md</path>
<content>
# ImageToPlainText

This project extracts text from images using OCR and OpenAI's GPT-4o model for column-aware text ordering.

## Features

- Uses `pytesseract` for local OCR extraction from images.
- Uses OpenAI GPT-4o to reorder and clean OCR text from multi-column images.
- Processes all JPG images in the `./understandanything` directory.
- Saves the combined extracted and ordered text into a single plain text file.
- Reads OpenAI API key from a local `.secret` file.

## Setup

1. Install system dependency Tesseract OCR:
   - On Ubuntu/Debian: `sudo apt-get install tesseract-ocr`
   - On other systems, install Tesseract OCR accordingly.

2. Install Python dependencies:
   ```
   pip install -r requirements.txt
   ```

3. Create a `.secret` file in the project root containing your OpenAI API key in the format:
   ```
   SECRET_KEY=your_openai_api_key_here
   ```

## Usage

Run the extraction script:
```
python extract_text_from_images.py
```

The extracted and ordered text will be saved to `extracted_text.txt`.

## Git Repository

This project is linked to the remote repository:
https://github.com/simonisnotarobot/ImageToPlainText
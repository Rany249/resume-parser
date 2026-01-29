Resume Parser

Pulls name, email, phone and skills from PDF/DOCX files. Made this because I needed something free that works offline.

Install => bash

pip install -r requirements.txt
python -m spacy download en_core_web_sm

Use => bash

python app.py resume.pdf
# or save to JSON:
python app.py resume.pdf --output result.json

How it works
Uses spaCy for finding names and regex for emails/phones/skills. No OpenAI needed.

##Note: Only works with text-based PDFs, not scanned images
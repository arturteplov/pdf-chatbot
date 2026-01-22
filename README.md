# PDF Chatbot

A simple Python chatbot that answers questions based on the text in a PDF file using OpenAI GPT models.

---

## Features

- Reads any PDF in the project folder
- Maintains conversation memory
- Answers questions dynamically based on PDF content
- Works with OpenAI GPT models (1.0+ Python API)
- Command-line interface

---


## Installation

1. Clone the repository:

```bash
git clone https://github.com/your-username/pdf-chatbot.git
cd pdf-chatbot
```
2. Install dependencies:
```bash
pip install -r requirements.txt
```
3. Create a .env file in the same folder with your OpenAI API key:
```bash
OPENAI_API_KEY=sk-your_actual_key_here
```
---

## Usage

```bash
python script.py
```
- The bot will load the PDF content and wait for your questions.
- Type exit to quit.

## Dependencies

openai >= 1.0.0
python-dotenv
PyPDF2
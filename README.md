# PDF Question Answering System

A Python-based PDF Question Answering System that combines Fuzzy Matching and Semantic Search using Sentence Transformers.

## Features

* Extracts text from PDF files
* Creates text chunks from PDF content
* Uses RapidFuzz for keyword-based matching
* Uses Sentence Transformers for semantic similarity search
* Falls back to semantic search when fuzzy matching confidence is low
* Interactive command-line interface

## Technologies Used

* Python
* RapidFuzz
* Sentence Transformers
* PyPDF2
* PyTorch

## Project Structure

```
project/
│
├── Cloud.pdf
├── doc.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

## Usage

Place your PDF file in the project folder and ensure the filename matches the one used in the code.

Run the application:

```bash
python doc.py
```

Example:

```text
Ask Question (exit to stop): What is cloud computing?
```

The system first performs fuzzy matching. If the similarity score is low, it automatically performs semantic search using embeddings and returns the most relevant answer.

## How It Works

1. Reads the PDF file.
2. Extracts text from all pages.
3. Splits text into chunks.
4. Generates embeddings using the `all-MiniLM-L6-v2` model.
5. Uses RapidFuzz for direct matching.
6. Uses cosine similarity for semantic retrieval when needed.

## Author
Sakshi Patil

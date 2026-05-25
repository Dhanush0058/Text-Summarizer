# Text Summarizer App

A modern web application for summarizing text using the T5 model from Hugging Face. Built with FastAPI and a clean, responsive UI.

## Features

- **Text Summarization**: Quickly generate concise summaries of any text
- **Modern UI**: Clean, dark-themed interface with smooth interactions
- **FastAPI Backend**: High-performance API server
- **T5 Model**: State-of-the-art transformer-based summarization

## Prerequisites

- Python 3.11 or higher
- pip (Python package manager)

## Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/Text-Summarizer.git
cd text-summarizer
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Running the Application

1. Start the FastAPI server:
```bash
uvicorn app:app --reload
```

2. Open your browser and navigate to:
```
http://localhost:8000
```

3. Enter your text in the textarea and click **Summary** to generate a summary.

## Project Structure

```
.
├── app.py                 # FastAPI application
├── index.html            # Frontend UI
├── requirements.txt      # Python dependencies
├── saved_model/          # T5 model files
│   ├── config.json
│   ├── generation_config.json
│   ├── model.safetensors
│   ├── tokenizer.json
│   └── tokenizer_config.json
└── README.md
```

## API Endpoints

### GET /
Returns the HTML interface.

### POST /summarize/
Summarizes the provided text.

**Request body:**
```json
{
  "dialogue": "Your text here..."
}
```

**Response:**
```json
{
  "summary": "Generated summary..."
}
```

## Technologies Used

- **FastAPI** - Modern async web framework
- **Transformers** - Hugging Face models
- **PyTorch** - Deep learning framework
- **Starlette** - ASGI toolkit
- **HTML/CSS** - Frontend

## ScreenShot

<img width="1916" height="860" alt="Screenshot 2026-05-25 212541" src="https://github.com/user-attachments/assets/11f296ae-5b00-4894-8c99-ff6c796aa4c5" />


## License

MIT License - see LICENSE file for details

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## Support

For issues or questions, please open an issue on GitHub.



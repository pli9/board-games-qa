# Board Game Manual Q&A Assistant 🎲

A Streamlit application that allows you to upload board game manual PDFs and ask questions about the rules using AI-powered question answering.

## Features

- **PDF Upload**: Upload board game manuals in PDF format
- **Text Extraction**: Automatically extract text from PDF files
- **AI Q&A**: Ask natural language questions about the game rules
- **Smart Answers**: Get answers with confidence scores
- **Example Questions**: Pre-built question templates
- **Document Statistics**: View extracted text statistics

## Technology Stack

- **Frontend**: Streamlit
- **PDF Processing**: PyPDF2
- **AI Model**: DistilBERT (HuggingFace Transformers)
- **Language**: Python

## Setup Instructions

### 1. Clone the Repository
```bash
git clone <repository-url>
cd board-games-chatbot
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the Application
```bash
streamlit run app.py
```

The app will open in your default web browser at `http://localhost:8501`

## Usage

1. **Upload Manual**: Click "Browse files" in the sidebar and select your board game manual PDF. You can download board game manuals from https://en.1jour-1jeu.com/rules or https://boardgamegeek.com/.
2. **Wait for Processing**: The app will extract text from your PDF
3. **Ask Questions**: Type your question in the text input or click on example questions
4. **Get Answers**: The AI will provide answers with confidence scores

## Example Questions

- "How many players can play this game?"
- "What is the age recommendation?"
- "How long does a typical game last?"
- "How do you win the game?"
- "What are the setup instructions?"

## Model Information

- **Model**: distilbert/distilbert-base-cased-distilled-squad
- **Type**: Extractive Question Answering
- **Source**: HuggingFace Model Hub
- **Capability**: Finds answers within the provided text context

## Tips for Best Results

- Ask specific, clear questions
- Questions about rules and game mechanics work best
- Check the confidence score - lower scores may indicate uncertain answers
- Try rephrasing questions if you don't get good results

## Troubleshooting

### Common Issues

1. **Model Loading Error**: Ensure you have a stable internet connection for the first run to download the model
2. **PDF Reading Error**: Make sure your PDF is text-based (not scanned images)
3. **Memory Issues**: For large PDFs, the app chunks text automatically

### Requirements

- Python 3.8+
- Internet connection (for first-time model download)
- At least 2GB RAM recommended

## Contributing

Feel free to open issues or submit pull requests for improvements!

## License

This project is open source and available under the MIT License.

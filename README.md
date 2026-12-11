#  Nova Document Assistant

** Your Documents || Your Intelligence **

Nova Document Assistant is an AI-powered application that helps users interact with documents and understand their content using Google's Gemini AI.

1. Multilingual Intelligence
2. Voice-Based Interaction
3. Smart PDF Understanding

## Features

-> Upload and read PDF documents.
-> Ask questions about uploaded documents.
-> Get AI-powered answers using Google Gemini.
-> Audio upload and transcription.
-> Interact with the assistant in English and Telugu.

## Used

- Python
- Streamlit
- Google Gemini API
- PDF Processing
- Speech Recognition

## Structure of Nova


Nova-Document-Assistant/
│
├── app.py
├── requirements.txt
├── .gitignore
│
└── utils/
    ├── gemini_helper.py
    ├── init.py
    └── pdf_reader.py


##  Installation and Setup

### 1. Clone the repository


git clone https://github.com/susmitha-1411/Nova-Document-Assist.git


### 2. Open the project folder


cd Nova-Document-Assist


### 3. Create a virtual environment


python -m venv venv


### 4. Activate the environment

Windows:


venv\Scripts\activate


### 5. Install dependencies


pip install -r requirements.txt


### 6. Configure Gemini API

Create a `.env` file in the project folder and add:


GEMINI_API_KEY=your_gemini_api_key


Replace the placeholder with your own Gemini API key.

**Important:** Never upload your `.env` file or API key to GitHub.

### 7. Run the application


streamlit run app.py


## Final view

To make document understanding easier through Generative AI, allowing users to interact with their documents and obtain useful information quickly.



GitHub: https://github.com/susmitha-1411

---

-> If you find this project interesting, feel free to explore the repository!
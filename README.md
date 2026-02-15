# BFSI Call Center AI Assistant
This project is a local AI assistant that helps answer Banking, Financial Services, and Insurance (BFSI) related questions such as loans, EMI, cards, accounts, and payments.

Tech Stack:
- Python
- Streamlit
- SentenceTransformers
- FAISS
- Ollama (Local LLM)

How This Project Works (Simple)

User types a question in the app.

System first checks the saved dataset for a similar question.

If a match is found, it shows the stored answer.

If not found, a local AI model generates the answer.

For complex finance questions (like EMI or interest), the system fetches information from policy documents.

If the question is not related to BFSI, the system rejects it.

Run:
pip install -r requirements.txt

streamlit run streamlit_app.py

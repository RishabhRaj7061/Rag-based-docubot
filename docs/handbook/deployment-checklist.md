# Deployment checklist

- Set model API keys as environment variables on the host, never in code.
- Install pinned dependencies in a clean virtual environment.
- Start the FastAPI backend and confirm its health endpoint responds.
- Point the Streamlit frontend at the deployed backend URL.
- Upload a sample PDF and ask a question with a known answer.
- Check logs for extraction, embedding, and retrieval errors.
- Confirm uploaded files and indexes are not publicly accessible.

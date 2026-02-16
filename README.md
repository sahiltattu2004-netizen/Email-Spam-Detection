# Email Spam Detection Project

This project consists of a FastAPI backend and a static HTML/CSS/JS frontend.

## Prerequisites

- Python 3.8+
- pip (Python package manager)

## Setup

1.  **Install Backend Dependencies**

    Open a terminal in the project root and run:

    ```bash
    pip install -r backend/requirements.txt
    ```

    *Note: This installs `fastapi`, `uvicorn`, `scikit-learn`, `joblib`, `pandas`, etc.*

## Running the Application

### The Easy Way (Recommended)

To start both the backend and frontend with a single command:

```bash
python run.py
```

This will:
1. Start the FastAPI backend.
2. Start the Frontend web server.
3. Automatically open the app in your browser.

### Manual Way

## Troubleshooting

-   **Backend not starting?** checks if ports 8000 is occupied.
-   **Model not found?** Ensure `spam_model.pkl` and `vectorizer.pkl` are in the `backend/` directory.

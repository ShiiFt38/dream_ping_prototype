# Dream Ping Prototype

A simple web app with a Streamlit frontend and FastAPI backend. Users can submit an idea via a text box, which is sent to the backend, logged, and returned as a JSON response.

## Prerequisites
- Python 3.8 or higher.
- Git (to clone or manage the repository).

## Setup Instructions
1. Clone the repository:
   ```
   git clone https://github.com/ShiiFt38/dream_ping_prototype.git
   cd dream_ping_prototype
   ```

2. Create and activate a virtual environment:
   ```
   python -m venv venv
   ```
   - On Windows: `venv\Scripts\activate`
   - On macOS/Linux: `source venv/bin/activate`

3. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

## Running the App
1. Start the FastAPI backend (in one terminal):
   ```
   uvicorn api:app --reload
   ```
   - This runs the API at `http://localhost:8000`.

2. Start the Streamlit frontend (in another terminal, with the virtual environment activated):
   ```
   streamlit run app.py
   ```
   - This opens the UI in your browser at `http://localhost:8501`.

## Usage
- Open `http://localhost:8501` in your browser.
- Enter an idea in the text box and click "Send Idea".
- The frontend sends the idea to the backend, which logs it to `requests.jsonl` and returns a JSON response (the idea in uppercase).
- View the response in the browser.

## Notes
- Logs are saved in `requests.jsonl` in the project directory.
- This is a local setup, not for production.
- Stop servers with `Ctrl+C` in their terminals.
- Deactivate the virtual environment with:
  ```
  deactivate
  ```
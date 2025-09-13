python -m venv venv
-> .\venv\Scripts\activate
-> deactivate

mkdir requirements.txt
-> add packages

pip install -r requirements.txt

uvicorn app.main:app --reload

http://127.0.0.1:8000/sample
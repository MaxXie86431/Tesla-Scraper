FROM python:3.11

WORKDIR /app

COPY main.py .
COPY db.py .
COPY parse.py .
COPY curl.py .
COPY email_sender.py .
COPY tesla_inventory.json .
COPY .env .

RUN pip install --upgrade pip
RUN pip install supabase
RUN pip install python-dotenv

CMD ["python", "main.py"]

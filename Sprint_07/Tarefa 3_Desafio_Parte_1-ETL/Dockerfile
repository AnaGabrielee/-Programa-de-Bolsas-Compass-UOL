FROM python:3.8-slim

WORKDIR /app

COPY desafio.py .
COPY series.csv .
COPY movies.csv .

RUN pip install boto3

CMD ["python", "desafio.py"]

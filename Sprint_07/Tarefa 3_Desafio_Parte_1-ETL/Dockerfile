FROM python:3.8-slim

WORKDIR /app

COPY a.py .
COPY series.csv .
COPY movies.csv .

RUN pip install boto3

CMD ["python", "a.py"]
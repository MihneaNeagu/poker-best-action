FROM python:3.12-slim

WORKDIR /app

RUN pip install --no-cache-dir \
    treys==0.1.8

COPY hand.json /app/hand.json
COPY poker_advisor.py /app/poker_advisor.py

CMD ["python", "/app/poker_advisor.py"]

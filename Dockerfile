FROM python:3.12

WORKDIR /app

COPY . /app

RUN pip install -e .

CMD ["python", "-m", "pytest"]
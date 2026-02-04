FROM python:3.11-slim
WORKDIR /app
COPY . .
RUN pip install boto3 pandas numpy scikit-learn joblib
CMD ["python", "src/main.py"]


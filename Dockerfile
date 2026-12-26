FROM apache/spark:3.5.1-python3
USER root
RUN pip install pandas==2.0.3 scikit-learn==1.3.2 joblib==1.3.2
WORKDIR /app

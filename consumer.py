import os, joblib
from pyspark.sql import SparkSession
from pyspark.sql.functions import from_json, col

spark = SparkSession.builder.appName("NIDS").getOrCreate()
spark.sparkContext.setLogLevel("WARN")
model = joblib.load("/app/model.pkl")
OUT = "/app/results.csv"

df = (spark.readStream.format("kafka")
      .option("kafka.bootstrap.servers", "kafka:19092")
      .option("subscribePattern", "network")
      .load())

rows = (df.select(from_json(col("value").cast("string"),
        "time STRING, packets INT, syn INT, ports INT").alias("d"))
        .select("d.*").dropna())

def predict(batch, batch_id):
    data = batch.toPandas()
    if data.empty:
        return
    data["result"] = model.predict(data[["packets", "syn", "ports"]])
    data.to_csv(OUT, mode="a", header=not os.path.exists(OUT), index=False)
    print(data.to_string(index=False), flush=True)

rows.writeStream.foreachBatch(predict).start().awaitTermination()

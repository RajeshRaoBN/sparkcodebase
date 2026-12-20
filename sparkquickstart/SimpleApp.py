"""SimpleApp.py"""
from pyspark.sql import SparkSession

logFile = "./README.md"  # Should be some file on your system
spark = SparkSession.builder.appName("SimpleApp").getOrCreate()
logData = spark.read.text(logFile).cache()

numAs = logData.filter(logData.value.contains("TX")).count()
numBs = logData.filter(logData.value.contains("PR")).count()

print("Lines with TX: %i, lines with PR: %i" % (numAs, numBs))

spark.stop()
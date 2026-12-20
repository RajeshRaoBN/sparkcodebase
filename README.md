# sparkcodebase

pip install pyspark

pyspark

textFile = spark.read.text("README.md")
textFile.count()
textFile.first()
linesWithTX = textFile.filter(textFile.value.contains("TX"))
textFile.filter(textFile.value.contains("TX")).count()  # How many lines contain "TX"

from pyspark.sql import functions as sf
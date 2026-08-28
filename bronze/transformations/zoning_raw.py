import pyspark.pipelines as dp


@dp.table(name="bronze.zoning_raw_muni")
def raw_municipal():

    df = spark.read.option("header", "true").csv("/Volumes/zoning/bronze/src_files/nzlud_muni.csv")

    return df


@dp.table(name="bronze.zoning_raw_msa")
def raw_msa():

    df = spark.read.format("csv").option("header", "true").load("/Volumes/zoning/bronze/src_files/nzlud_msa.csv")

    return df

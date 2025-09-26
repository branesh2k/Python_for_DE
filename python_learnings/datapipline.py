from pyspark.sql import SparkSession
from pyspark.sql.functions import *


class Datapipeline():

    def __init__(self,input_loc):
        self.spark = SparkSession.builder.appName("datajobs").getOrCreate()
        self.input_loc = input_loc


    def read_data(self):
        try:
            print(f'reading data from {self.input_loc}')
            self.df = self.spark.read.format("csv").option('inferSchema',True).option('header',True) \
                                .load(self.input_loc)
        except Exception as e:
            print(e)

        return self.df

    def transform_data(self):
        self.df.createOrReplaceTempView("data_table")
        self.trans_data = self.spark.sql('''
        select * from data_table
        where passenger_count >= 2;''')

        return self.trans_data

    def job_run(self):
        self.read_data()
        transformed_data = self.transform_data()
        transformed_data .show()
        print('job done')

if __name__ == '__main__':
    job1 = Datapipeline('trip_data.csv')
    job1.job_run()
    
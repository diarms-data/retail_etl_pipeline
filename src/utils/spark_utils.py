from pyspark.sql import SparkSession
from pyspark.sql.types import *
from src.config.config import ConfigManager
from src.utils.logger import ETLLogger

class SparkSessionManager:
    """Spark session management with best practices for ETL pipelines"""

    def __init__(self,config_manager: ConfigManager):
        self.config = config_manager.spark_config
        self.logger = ETLLogger(__name__)
        self._session = None

    def get_session(self) -> SparkSession:
        """Get or create Spark Session"""
        if self._session is None:
            self.logger.info("Creating Spark session...")

            self._session = SparkSession.builder \
                .appName(self.config.app_name) \
                .master(self.config.master) \
                .config("spark.executor.memory", self.config.executor_memory) \
                .config("spark.driver.memory", self.config.driver_memory) \
                .config("spark.driver.maxResultSize", self.config.max_result_size) \
                .config("spark.serializer", self.config.serializer) \
                .config("spark.sql.adaptive.enabled", "true") \
                .config("spark.sql.adaptive.coalescePartitions.enabled", "true") \
                .getOrCreate()
            
            # Set log level to WARN to reduce verbosity
            self._session.sparkContext.setLogLevel("WARN")
            self.logger.info("Spark session created successfully.")
        return self._session
    
    def stop_session(self):
        """Stop Spark Session"""
        if self._session is not None:
            self.logger.info("Stopping Spark session...")
            self._session.stop()
            self._session = None
            self.logger.info("Spark session stopped.")
        
    def get_retail_schema() :
        """Define schema for retail data"""
        customer_schema = StructType([
            StructField("customer_id", StringType(), True),
            StructField("first_name", StringType(), True),
            StructField("last_name", StringType(), True),
            StructField("email", StringType(), True),
            StructField("phone", StringType(), True),
            StructField("registration_date", DateType(), True),
            StructField("country", StringType(), True),
            StructField("city", StringType(), True),
            StructField("age_group", StringType(), True),
            StructField("customer_segment", StringType(), True)
        ])

        product_schema = StructType([
            StructField("product_id", StringType(), False),
            StructField("product_name", StringType(), True),
            StructField("category", StringType(), True),
            StructField("subcategory", StringType(), True),
            StructField("brand", StringType(), True),
            StructField("price", DoubleType(), True),
            StructField("cost", DoubleType(), True),
            StructField("launch_date", DateType(), True)
        ])

        transaction_schema = StructType([
            StructField("transaction_id", StringType(), False),
            StructField("customer_id", StringType(), False),
            StructField("product_id", StringType(), False),
            StructField("quantity", IntegerType(), True),
            StructField("unit_price", DoubleType(), True),
            StructField("discount_amount", DoubleType(), True),
            StructField("total_amount", DoubleType(), True),
            StructField("transaction_date", TimestampType(), True),
            StructField("payment_method", StringType(), True),
            StructField("channel", StringType(), True),
            StructField("status", StringType(), True)
        ])

        return {
            "customers": customer_schema,
            "products": product_schema,
            "transactions": transaction_schema
        }
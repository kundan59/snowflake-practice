from snowflake_client import execute_sql

def create_bronze_table():
    sql = """
    CREATE OR REPLACE TABLE bronze_tv_events (
        event_id INT,
        household_id STRING,
        viewer_id STRING,
        channel STRING,
        program STRING,
        start_time TIMESTAMP,
        end_time TIMESTAMP,
        duration_sec INT
    );
    """
    execute_sql(sql)

def load_sample_data():
    sql = """
    INSERT INTO bronze_tv_events VALUES
    (1,'H1','V1','ESPN','Match_A','2025-01-01 20:00','2025-01-01 20:30',1800),
    (2,'H1','V1','ESPN','Match_A','2025-01-01 20:30','2025-01-01 21:00',1800),
    (3,'H2','V2','ESPN','Match_A','2025-01-01 20:15','2025-01-01 20:45',1800),
    (4,'H3','V3','HBO','Movie_X','2025-01-01 21:00','2025-01-01 22:00',3600);
    """
    execute_sql(sql)

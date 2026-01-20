from snowflake_client import execute_sql

def create_silver_table():
    sql = """
    CREATE OR REPLACE TABLE silver_tv_viewing (
        household_id STRING,
        viewer_id STRING,
        channel STRING,
        program STRING,
        view_date DATE,
        total_view_minutes NUMBER
    );
    """
    execute_sql(sql)

def transform_bronze_to_silver():
    sql = """
    INSERT INTO silver_tv_viewing
    SELECT
        household_id,
        viewer_id,
        channel,
        program,
        CAST(start_time AS DATE),
        SUM(duration_sec)/60
    FROM bronze_tv_events
    GROUP BY household_id, viewer_id, channel, program, CAST(start_time AS DATE);
    """
    execute_sql(sql)

from snowflake_client import execute_sql
from config import TOTAL_UNIVERSE

def create_gold_metrics_table():
    """
    Creates Gold table with Reach, Frequency, TVR, Impact
    using Snowflake Python UDFs
    """
    sql = f"""
    CREATE OR REPLACE TABLE gold_program_metrics AS
    SELECT
        program,
        view_date,

        -- Reach
        COUNT(DISTINCT viewer_id) AS reach,

        -- Frequency using Python UDF
        udf_frequency(
            COUNT(*),
            COUNT(DISTINCT viewer_id)
        ) AS frequency,

        -- TVR using Python UDF
        udf_tvr(
            COUNT(DISTINCT viewer_id),
            {TOTAL_UNIVERSE}
        ) AS tvr,

        -- Impact using Python UDF
        udf_impact(
            COUNT(DISTINCT viewer_id),
            AVG(total_view_minutes)
        ) AS impact

    FROM silver_tv_viewing
    GROUP BY program, view_date;
    """
    execute_sql(sql)

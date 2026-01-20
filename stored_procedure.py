from snowflake_client import execute_sql
from config import TOTAL_UNIVERSE

def create_program_metrics_procedure():

    sql = f"""
CREATE OR REPLACE PROCEDURE get_program_metrics(p_program STRING)
RETURNS TABLE (
    program STRING,
    view_date DATE,
    reach INT,
    frequency FLOAT,
    tvr FLOAT,
    impact FLOAT
)
LANGUAGE SQL
AS
DECLARE
    res RESULTSET DEFAULT (
        SELECT
            program,
            view_date,
            COUNT(DISTINCT viewer_id) AS reach,
            udf_frequency(
                COUNT(*),
                COUNT(DISTINCT viewer_id)
            ) AS frequency,
            udf_tvr(
                COUNT(DISTINCT viewer_id),
                {TOTAL_UNIVERSE}
            ) AS tvr,
            udf_impact(
                COUNT(DISTINCT viewer_id),
                AVG(total_view_minutes)
            ) AS impact
        FROM silver_tv_viewing
        WHERE program = :p_program
        GROUP BY program, view_date
    );
BEGIN
    RETURN TABLE(res);
END;
"""
    execute_sql(sql)

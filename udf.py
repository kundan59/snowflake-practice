from snowflake_client import execute_sql

def create_python_udfs():

    frequency_udf = """
CREATE OR REPLACE FUNCTION udf_frequency(impressions INT, reach INT)
RETURNS FLOAT
LANGUAGE PYTHON
RUNTIME_VERSION = '3.9'
HANDLER = 'calc'
AS
$$
def calc(impressions, reach):
    if reach == 0:
        return None
    return impressions / reach
$$;
"""

    tvr_udf = """
CREATE OR REPLACE FUNCTION udf_tvr(reach INT, universe INT)
RETURNS FLOAT
LANGUAGE PYTHON
RUNTIME_VERSION = '3.9'
HANDLER = 'calc'
AS
$$
def calc(reach, universe):
    if universe == 0:
        return None
    return (reach / universe) * 100
$$;
"""

    impact_udf = """
CREATE OR REPLACE FUNCTION udf_impact(reach INT, avg_view_minutes FLOAT)
RETURNS FLOAT
LANGUAGE PYTHON
RUNTIME_VERSION = '3.9'
HANDLER = 'calc'
AS
$$
def calc(reach, avg_view_minutes):
    return reach * avg_view_minutes
$$;
"""

    execute_sql(frequency_udf)
    execute_sql(tvr_udf)
    execute_sql(impact_udf)


    execute_sql(frequency_udf)
    execute_sql(tvr_udf)
    execute_sql(impact_udf)

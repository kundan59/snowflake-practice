from snowflake_client import execute_sql

def get_program_metrics(program: str):
    sql = f"CALL get_program_metrics('{program}');"
    return execute_sql(sql)

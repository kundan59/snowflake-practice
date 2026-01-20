import snowflake.connector
from config import SNOWFLAKE_CONFIG
from loguru import logger

def get_connection():
    return snowflake.connector.connect(**SNOWFLAKE_CONFIG)

def execute_sql(sql: str):
    conn = get_connection()
    try:
        cur = conn.cursor()
        cur.execute(sql)
        return cur.fetchall()
    except Exception as e:
        logger.info(f"Failed to connect to snowflake: {e}")
        return None
    finally:
        cur.close()
        conn.close()

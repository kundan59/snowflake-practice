from bronze import (
    create_bronze_table,
    load_sample_data
)

from silver import (
    create_silver_table,
    transform_bronze_to_silver
)

from udf import create_python_udfs
from gold import create_gold_metrics_table
from stored_procedure import create_program_metrics_procedure
from metrics_api import get_program_metrics


def run_pipeline():
    """
    End-to-end pipeline execution:
    Bronze -> Silver -> UDFs -> Gold -> Stored Procedure -> API Call
    """

    # print("Step 1: Creating Bronze layer and loading raw data")
    # create_bronze_table()
    # load_sample_data()
    #
    # print("Step 2: Creating Silver layer and transforming data")
    # create_silver_table()
    # transform_bronze_to_silver()

    # print("Step 3: Creating Python UDFs on Snowflake")
    # create_python_udfs()
    #
    # print("Step 4: Creating Gold metrics table using UDFs")
    # create_gold_metrics_table()

    # print("Step 5: Creating Stored Procedure for API access")
    # create_program_metrics_procedure()

    print("Step 6: Calling Stored Procedure (API-style)")
    result = get_program_metrics("Match_A")

    print("\nFinal Metrics Output:")
    for row in result:
        print(row)


if __name__ == "__main__":
    run_pipeline()

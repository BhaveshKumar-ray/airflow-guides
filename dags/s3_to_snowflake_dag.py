from airflow import DAG
from airflow.providers.snowflake.operators.snowflake import SnowflakeOperator
from airflow.providers.snowflake.transfers.s3_to_snowflake import S3ToSnowflakeOperator
from airflow.operators.email import EmailOperator
from datetime import datetime

with DAG(
    dag_id='s3_to_snowflake_simple',
    start_date=datetime(2024, 1, 1),
    schedule_interval='@daily',
    catchup=False
) as dag:

    # Step 1: Move file from S3 to Snowflake
    load_file = S3ToSnowflakeOperator(
        task_id='load_csv_to_snowflake',
        s3_keys=['influencer_data.csv'],
        table='raw_table',
        stage='snowflake_stage',
        file_format='csv',
        snowflake_conn_id='snowflake_default'
    )

    # Step 2: Run a simple SQL check
    check_data = SnowflakeOperator(
        task_id='check_data_quality',
        sql='SELECT COUNT(*) FROM raw_table',
        snowflake_conn_id='snowflake_default'
    )

    # Step 3: Send an email
    send_email = EmailOperator(
        task_id='send_success_email',
        to='team@example.com',
        subject='Data Load Success',
        html_content='The data is now in Snowflake.'
    )

    # The flow: Load -> Check -> Email
    load_file >> check_data >> send_email
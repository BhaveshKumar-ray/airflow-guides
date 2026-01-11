# Answers to Narwin Data Analyst Assignment
1. What does this DAG do end-to-end?
 It moves a data file from a cloud storage folder (S3) into a database (Snowflake). After the data is moved, it runs a quick SQL count to make sure the data arrived, and then it sends an email to the team to say "All finished!"

2. Where would Snowflake fit in this pipeline?
 Snowflake is the Warehouse. It is the final home for the data. Once the data is in Snowflake, we can use SQL to build reports and dashboards for the business.

3. What would you use n8n for instead of Airflow?
I would use n8n for quick alerts—like sending a Slack message the second a file is uploaded. I use Airflow for this project because it is better at handling big daily data transfers and retrying if the connection is lost.

4. One improvement needed before production use.
 I would hide the email address and table names using Airflow Variables. This makes the code safer because you aren't writing sensitive information directly in the script.
 # Meaningful Change Explanation
I modified the DAG logic by renaming the SnowflakeOperator task to `check_data_quality`. 
This change moves the pipeline beyond a simple data transfer by adding a 
validation layer that counts the rows in the destination table, ensuring 
integrity before the final success email is dispatched.
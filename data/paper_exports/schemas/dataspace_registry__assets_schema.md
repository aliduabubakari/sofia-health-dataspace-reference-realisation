| column_name      | column_type | null | key | default | extra |
| ---------------- | ----------- | ---- | --- | ------- | ----- |
| asset_id         | INTEGER     | NO   | PRI |         |       |
| provider         | VARCHAR     | YES  |     |         |       |
| asset_name       | VARCHAR     | YES  | UNI |         |       |
| db_path          | VARCHAR     | YES  |     |         |       |
| table_name       | VARCHAR     | YES  |     |         |       |
| access_tier      | VARCHAR     | YES  |     |         |       |
| allowed_purposes | VARCHAR     | YES  |     |         |       |
| policy_file      | VARCHAR     | YES  |     |         |       |
| delivery_mode    | VARCHAR     | YES  |     |         |       |
| query_mode       | VARCHAR     | YES  |     |         |       |
| policy_summary   | VARCHAR     | YES  |     |         |       |
| description      | VARCHAR     | YES  |     |         |       |

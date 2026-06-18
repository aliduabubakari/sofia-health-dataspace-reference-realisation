| provider     | asset_name                   | access_tier | allowed_purposes      | policy_file              | delivery_mode           | query_mode       |
| ------------ | ---------------------------- | ----------- | --------------------- | ------------------------ | ----------------------- | ---------------- |
| aq_operator  | aq_detailed_asset            | research    | approved_research     | aq_assets.yaml           | consumer_workspace_copy | analyst_sql      |
| aq_operator  | aq_reporting_asset           | reporting   | operational_reporting | aq_assets.yaml           | consumer_workspace_copy | llm_assisted_sql |
| municipality | municipality_reporting_asset | reporting   | operational_reporting | municipality_assets.yaml | consumer_workspace_copy | llm_assisted_sql |
| municipality | municipality_research_asset  | research    | approved_research     | municipality_assets.yaml | consumer_workspace_copy | analyst_sql      |

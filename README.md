## Online Retail Store Data Pipeline

An end-to-end data pipeline that simulates a small online retailer: data flows from an operational (OLTP) database into an analytical (OLAP) warehouse, where it is cleaned and modelled with dbt.

## Architecture
![Pipeline Architecture](docs/image.png)

## Data
[Online Retail II](https://archive.ics.uci.edu/dataset/502/online+retail+ii), UCI Machine Learning Repository: real transactions from a UK online retailer.

## Stack
- **Python**: loading data into SQLite and ingesting it into DuckDB
- **SQLite**: simulates the business's live transactional database
- **DuckDB**: analytical warehouse
- **dbt**: SQL transformations, testing and documentation

## Current progress
- Loaded the Online Retail II dataset into SQLite to simulate a real business's operational database
- Ingested the data from SQLite into DuckDB, so analysis runs on an OLAP warehouse instead of the live OLTP database
- Used dbt to clean and transform the data, and to document the models

## To-do
- Tests for duplicate data and for idempotency (re-running the pipeline gives the same result)
- Orchestrate the pipeline so it runs automatically
- Simulate a live stream of incoming orders



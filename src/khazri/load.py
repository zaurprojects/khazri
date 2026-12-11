import duckdb

con = duckdb.connect("khazri.duckdb")

con.sql(r"""
    CREATE OR REPLACE TABLE raw_weather AS
    SELECT
        slot,
        regexp_extract(filename, 'weather_(.*)\.json', 1) AS spot,
        latitude,
        longitude,
        hourly
    FROM read_json('data/raw/*/weather_*.json',
        filename = true,
        hive_partitioning = true)
""")

#con.sql("SELECT slot, spot FROM raw_weather").show()


con.sql(r"""
    CREATE OR REPLACE TABLE raw_air AS
    SELECT
        slot,
        regexp_extract(filename, 'air_(.*)\.json', 1) AS spot,
        latitude,
        longitude,
        hourly
    FROM read_json('data/raw/*/air_*.json',
        filename = true,
        hive_partitioning = true)
""")

con.sql("SELECT slot, spot FROM raw_air").show()
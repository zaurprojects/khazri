import duckdb

con = duckdb.connect("khazri.duckdb")

# WEATHER TABLE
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

# AIR TABLE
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
#con.sql("SELECT slot, spot FROM raw_air").show()

con.sql(r"""
    CREATE OR REPLACE TABLE stg_weather_hourly AS
    SELECT
        slot,
        spot,
        CAST(unnest(hourly.time) AS TIMESTAMP)  AS valid_time,
        unnest(hourly.temperature_2m)           AS temperature,
        unnest(hourly.apparent_temperature)     AS feels_like,
        unnest(hourly.wind_speed_10m)           AS wind_speed,
        unnest(hourly.wind_gusts_10m)           AS wind_gusts,
        unnest(hourly.precipitation)            AS rain
    FROM raw_weather
""")
#con.sql("SELECT count(*) FROM stg_weather_hourly").show()

con.sql(r"""
    CREATE OR REPLACE TABLE stg_air_hourly AS
    SELECT
        slot,
        spot,
        CAST(unnest(hourly.time) AS TIMESTAMP)  AS valid_time,
        unnest(hourly.pm2_5)                    AS pm2_5,
        unnest(hourly.pm10)                     AS pm10,
        unnest(hourly.dust)                     AS dust,
        unnest(hourly.us_aqi)                   AS us_aqi,
    FROM raw_air
""")
con.sql("SELECT count(*) FROM stg_air_hourly").show()
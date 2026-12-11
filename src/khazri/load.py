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

# HOURLY WEATHER (staging)
con.sql("""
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

# HOURLY AIR (staging)
con.sql("""
    CREATE OR REPLACE TABLE stg_air_hourly AS
    SELECT
        slot,
        spot,
        CAST(unnest(hourly.time) AS TIMESTAMP)  AS valid_time,
        unnest(hourly.pm2_5)                    AS pm2_5,
        unnest(hourly.pm10)                     AS pm10,
        unnest(hourly.dust)                     AS dust,
        unnest(hourly.us_aqi)                   AS us_aqi
    FROM raw_air
""")
#con.sql("SELECT count(*) FROM stg_air_hourly").show()

# why 20:00 is not in the result? the way to understand
con.sql("""
    SELECT
        w.valid_time + INTERVAL 4 HOUR AS baku_time,
        w.feels_like, w.wind_speed, a.pm2_5
    FROM stg_weather_hourly AS w
    JOIN stg_air_hourly AS a
        ON w.slot = a.slot AND w.spot = a.spot AND w.valid_time = a.valid_time
    WHERE w.spot = 'baku_boulevard'
        AND w.slot = (SELECT max(slot) FROM stg_weather_hourly)
        AND CAST(w.valid_time + INTERVAL 4 HOUR AS DATE) = current_date + 1
        AND hour(w.valid_time + INTERVAL 4 HOUR) = 20
""")#.show()

# debugging a filter
con.sql("""
    SELECT
        count(*)                                                AS all_hours,
        count(*) FILTER (WHERE w.wind_speed < 20)               AS wind_ok,
        count(*) FILTER (WHERE w.feels_like BETWEEN
            CASE WHEN month(w.valid_time) IN (12, 1, 2) THEN 5 ELSE 15 END
            AND
            CASE WHEN month(w.valid_time) IN (12, 1, 2) THEN 15 ELSE 25 END
            )  AS temp_ok,
        count(*) FILTER (WHERE a.pm2_5 < 15)                    AS air_ok
    FROM stg_weather_hourly AS w
    JOIN stg_air_hourly AS a
        ON w.slot = a.slot AND w.spot = a.spot AND w.valid_time = a.valid_time
    WHERE w.spot = 'baku_boulevard'
        AND w.slot = (SELECT max(slot) FROM stg_weather_hourly)
""")#.show()

# MVP: best hour to run tomorrow
con.sql("""
    SELECT
        w.slot, w.spot,
        w.valid_time + INTERVAL 4 HOUR AS baku_time,
        w.feels_like, w.wind_speed,
        a.pm2_5
    FROM stg_weather_hourly AS w
    JOIN stg_air_hourly AS a
        ON w.slot = a.slot
        AND w.spot = a.spot
        AND w.valid_time = a.valid_time
    WHERE w.spot = 'baku_boulevard'
        AND w.slot = (SELECT max(slot) FROM stg_weather_hourly)
        AND w.wind_speed < 20
        AND w.feels_like BETWEEN
            CASE WHEN month(w.valid_time) IN (12, 1, 2) THEN 5 ELSE 15 END
            AND
            CASE WHEN month(w.valid_time) IN (12, 1, 2) THEN 15 ELSE 25 END
        AND a.pm2_5 < 15
        AND CAST(w.valid_time + INTERVAL 4 HOUR AS DATE) = current_date + 1
        AND hour(w.valid_time + INTERVAL 4 HOUR) BETWEEN 6 AND 21
    ORDER BY wind_speed
    LIMIT 1
""").show()
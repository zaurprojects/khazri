import duckdb

duckdb.sql("""
    SELECT
        unnest(hourly.time)             AS time,
        unnest(hourly.temperature_2m)   AS temperature,
        unnest(hourly.wind_speed_10m)   AS wind_speed
    FROM read_json('data/raw/slot=2026-12-09T06/weather_baku_boulevard.json')
    ORDER BY wind_speed DESC
    LIMIT 1
""").show()
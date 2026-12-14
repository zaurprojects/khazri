import duckdb

con = duckdb.connect("khazri.duckdb")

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

# debugging the filter: how many hours pass each gate on its own?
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
        AND CAST(w.valid_time + INTERVAL 4 HOUR AS DATE) = current_date + 1
        AND hour(w.valid_time + INTERVAL 4 HOUR) BETWEEN 6 AND 21
""")#.show()

con.sql("""
    SELECT slot, spot, count(*) AS hours
    FROM stg_air_hourly
    GROUP BY slot, spot
    ORDER BY slot, spot
""")#.show()

con.sql("""
    SELECT spot, count(*) AS hours, min(valid_time), max(valid_time)
    FROM observed_weather_hourly
    GROUP BY spot
""").show()
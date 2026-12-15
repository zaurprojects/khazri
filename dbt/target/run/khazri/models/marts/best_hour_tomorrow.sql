
    

    create  table
      "khazri"."main"."best_hour_tomorrow__dbt_tmp"
  
    
    as (
      WITH hourly AS(                 -- step 1: weather + air side by side, newest slot only
    SELECT
        w.spot,
        w.valid_time + INTERVAL 4 HOUR AS baku_time,
        w.feels_like,
        w.wind_speed,
        a.pm2_5
    FROM "khazri"."main"."stg_weather_hourly" AS w
    JOIN "khazri"."main"."stg_air_hourly" AS a
        ON w.slot = a.slot AND w.spot = a.spot AND w.valid_time = a.valid_time
    WHERE w.slot = (SELECT max(slot) FROM "khazri"."main"."stg_weather_hourly")
),

with_season AS (                -- step 2: which season is it, in Baku time?
    SELECT
        *,
        CASE WHEN month(baku_time) IN (12, 1, 2) THEN 'winter' ELSE 'other' END AS season
    FROM hourly
)

SELECT                          -- step 3: apply the rules, keep the best hour per spot
    h.spot,
    h.baku_time,
    h.feels_like,
    h.wind_speed,
    h.pm2_5
FROM with_season AS h
JOIN "khazri"."main"."comfort_rules" AS r
    ON r.season = h.season
    AND r.activity = 'running'
WHERE h.wind_speed < r.wind_max
    AND h.feels_like BETWEEN r.temp_min AND r.temp_max
    AND h.pm2_5 < r.pm25_max
    AND CAST(h.baku_time AS DATE) = current_date + 1
    AND hour(h.baku_time) BETWEEN 6 AND 21
QUALIFY row_number() OVER (PARTITION BY h.spot ORDER BY h.wind_speed) = 1
    );
    
  
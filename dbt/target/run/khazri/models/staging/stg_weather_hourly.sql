
    

    create  table
      "khazri"."main"."stg_weather_hourly__dbt_tmp"
  
    
    as (
      SELECT
    slot,
    spot,
    strptime(slot, '%Y-%m-%dT%H')           AS slot_time,
    date_diff('hour', strptime(slot, '%Y-%m-%dT%H'), CAST(unnest(hourly.time) AS TIMESTAMP)) AS lead_hours,
    CAST(unnest(hourly.time) AS TIMESTAMP)  AS valid_time,
    unnest(hourly.temperature_2m)           AS temperature,
    unnest(hourly.apparent_temperature)     AS feels_like,
    unnest(hourly.wind_speed_10m)           AS wind_speed,
    unnest(hourly.wind_gusts_10m)           AS wind_gusts,
    unnest(hourly.precipitation)            AS rain
FROM "khazri"."main"."raw_weather"
    );
    
  

    

    create  table
      "khazri"."main"."stg_air_hourly__dbt_tmp"
  
    
    as (
      SELECT
    slot,
    spot,
    strptime(slot, '%Y-%m-%dT%H')           AS slot_time,
    date_diff('hour', strptime(slot, '%Y-%m-%dT%H'), CAST(unnest(hourly.time) AS TIMESTAMP)) AS lead_hours,
    CAST(unnest(hourly.time) AS TIMESTAMP)  AS valid_time,
    unnest(hourly.pm2_5)                    AS pm2_5,
    unnest(hourly.pm10)                     AS pm10,
    unnest(hourly.dust)                     AS dust,
    unnest(hourly.us_aqi)                   AS us_aqi
FROM "khazri"."main"."raw_air"
    );
    
  
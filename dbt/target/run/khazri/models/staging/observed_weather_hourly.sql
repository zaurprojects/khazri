
    

    create  table
      "khazri"."main"."observed_weather_hourly__dbt_tmp"
  
    
    as (
      SELECT
    spot,
    valid_time,
    feels_like,
    wind_speed,
    slot AS observed_in_slot
FROM "khazri"."main"."stg_weather_hourly"
WHERE lead_hours < 0
QUALIFY row_number() OVER (
    PARTITION BY spot, valid_time
    ORDER BY slot_time DESC
) = 1
    );
    
  
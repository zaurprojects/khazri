-- One forecast per spot, per hour, per slot. Anything else is a duplicate.
SELECT slot, spot, valid_time, COUNT(*) AS copies
FROM {{ ref('stg_weather_hourly') }}
GROUP BY slot, spot, valid_time
HAVING COUNT(*) > 1
SELECT slot, spot, valid_time, pm2_5
FROM {{ ref('stg_air_hourly') }}
WHERE pm2_5 < 0
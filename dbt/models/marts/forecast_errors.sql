with forecasts as (
    select *, 'live' as source
    from {{ ref('stg_weather_hourly') }}
    where lead_hours >= 0

    union all

    select *, 'backfill' as source
    from {{ ref('stg_weather_backfill') }}
),

observed as (
    select *
    from {{ ref('observed_weather_hourly') }}
)

select
    f.spot,
    f.source,
    f.valid_time,
    f.slot_time,
    f.lead_hours,
    f.wind_speed                  as wind_forecast,
    o.wind_speed                  as wind_observed,
    f.wind_speed - o.wind_speed   as wind_error,
    f.feels_like - o.feels_like   as feels_like_error
from forecasts f
join observed o
    on f.spot = o.spot
    and f.valid_time = o.valid_time
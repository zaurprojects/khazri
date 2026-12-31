select
    lead_hours // 24 + 1                    as days_ahead,
    count(*)                                as n_forecasts,
    round(avg(abs(wind_error)), 1)          as wind_mae,
    round(avg(wind_error), 1)               as wind_bias,
    round(avg(abs(feels_like_error)), 1)    as feels_like_mae,
    round(avg(feels_like_error), 1)         as feels_like_bias
from {{ ref('forecast_errors') }}
where source = 'live'
group by days_ahead
order by days_ahead
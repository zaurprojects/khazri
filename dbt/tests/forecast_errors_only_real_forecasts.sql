select *
from {{ ref('forecast_errors') }}
where lead_hours < 0
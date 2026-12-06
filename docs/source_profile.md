# Source profile: Open-Meteo

## Endpoints
- Weather: https://api.open-meteo.com/v1/forecast
- Air quality: https://air-quality-api.open-meteo.com/v1/air-quality

## What I request
- Weather variables: temperature_2m, apparent_temperature, wind_speed_10m, wind_gusts_10m, precipitation
- Air variables: pm2_5, pm10, dust, us_aqi
- Forecast length: weather 7 days, air 5 days

## Shape of the response
- Top-level keys: ['latitude', 'longitude', 'generationtime_ms', 'utc_offset_seconds', 'timezone', 'timezone_abbreviation', 'elevation', 'hourly_units', 'hourly']
- Where the hourly data lives: under the "hourly" key
- How hourly data is arranged (one list per ___): one list per variable

## Units
- Temperature: °C
- Wind: km/h
- PM2.5: μg/m³

## Time
- Time zone I use: GMT
- Baku time = UTC + 4

## Grid (my test, 2026-12-06)
| Spot              | Sent             | Weather grid point | Air grid point |
| ---               | ---              | ---                | ---            |
| baku_boulevard    | 40.3681, 49.8435 | 40.4034, 49.8989   | 40.40, 49.80   |
| sumgait_boulevard | 40.5958, 49.6844 | 40.5996, 49.6286   | 40.60, 49.70   |

What this means:
- Each spot gets its own grid point for both weather and air, so spots CAN be compared.
- Weather grid is finer (odd decimals); air grid is 0.1° (~11 km).
- The plan assumed a ~45 km air grid; my test showed 0.1°. The data beat the docs.

## Limits and terms
- Free for non-commercial use, under 10,000 calls a day (also 5,000/hour, 600/minute)
- Attribution: CC BY 4.0

## Open questions
- Are hourly air values real, or filled in between 3-hour points?
- Is PM2.5 too low for Baku? Compare with a real monitor later.
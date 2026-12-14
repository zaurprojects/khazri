import duckdb


def test_weather_unnest_keeps_every_hour():
    con = duckdb.connect("khazri.duckdb", read_only=True)
    expected = con.sql("SELECT sum(len(hourly.time)) FROM raw_weather").fetchall()[0][0]
    stg = con.sql("SELECT count(*) FROM stg_weather_hourly").fetchall()[0][0]
    assert stg == expected   # every hour in every file was unpacked


def test_air_unnest_keeps_every_hour():
    con = duckdb.connect("khazri.duckdb", read_only=True)
    expected = con.sql("SELECT sum(len(hourly.time)) FROM raw_air").fetchall()[0][0]
    stg = con.sql("SELECT count(*) FROM stg_air_hourly").fetchall()[0][0]
    assert stg == expected
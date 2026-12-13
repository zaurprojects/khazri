import duckdb


def test_weather_unnest_keeps_every_hour():
    con = duckdb.connect("khazri.duckdb", read_only=True)
    raw = con.sql("SELECT count(*) FROM raw_weather").fetchall()[0][0]
    stg = con.sql("SELECT count(*) FROM stg_weather_hourly").fetchall()[0][0]
    assert stg == raw * 168   # 7 days × 24 hours


def test_air_unnest_keeps_every_hour():
    con = duckdb.connect("khazri.duckdb", read_only=True)
    raw = con.sql("SELECT count(*) FROM raw_air").fetchall()[0][0]
    stg = con.sql("SELECT count(*) FROM stg_air_hourly").fetchall()[0][0]
    assert stg == raw * 120   # 5 days × 24 hours
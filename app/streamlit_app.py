import duckdb
import streamlit as st

con = duckdb.connect("khazri.duckdb", read_only=True)
best = con.sql("select * from best_hour_tomorrow").df()
accuracy = con.sql("select * from forecast_accuracy").df()
tomorrow = con.sql("""
    select spot, valid_time + interval 4 hour as baku_time, wind_speed, feels_like
    from stg_weather_hourly
    where slot = (select max(slot) from stg_weather_hourly)
        and cast(valid_time + interval 4 hour as date) = current_date + 1
""").df()
con.close()

st.title("Khazri 🌬️")
st.write("The best hour to run tomorrow in Baku")
if best.empty:
    st.info("No good hour tomorrow: it's too windy, too cold or the air isn't clean enough.")
else:
    st.dataframe(best)

st.subheader("Wind tomorrow, hour by hour")
st.line_chart(tomorrow, x="baku_time", y="wind_speed", color="spot", x_label="Baku time", y_label="Wind (km/h)")
st.caption("Khazri only picks hours with wind up to 20 km/h.")

st.subheader("Feels-like temperature tomorrow")
st.line_chart(tomorrow, x="baku_time", y="feels_like", color="spot", x_label="Baku time", y_label="Feels like (°C)")
st.caption("Khazri only picks hours between 5 and 15 °C in winter.")

st.subheader("How far off are the forecasts?")
st.line_chart(accuracy, x="days_ahead", y="wind_mae", x_label="Days ahead", y_label="Average wind error (km/h)")
st.caption("Compared with the weather model's own estimate, not a real sensor.")
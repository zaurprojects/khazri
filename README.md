# Khazri 🌬️

**Find the best time to train outside in Baku.**

Khazri is a data pipeline that collects weather and air-quality forecasts for outdoor training spots in Baku, scores each hour for how good it is for a run or workout, and sends a short Telegram alert with the best time windows.

> 🚧 **Work in progress.** I'm building this project in public, step by step, as my data engineering portfolio project. Follow the commits to see how it grows.

## The problem

Baku is known for its strong wind (the *khazri*, which gave this project its name), hot summers and days with poor air quality. If you train outdoors, checking several apps to decide *when* to go out is slow and easy to get wrong.

## The idea

1. **Extract**: pull hourly weather and air-quality forecasts for selected Baku training spots (e.g. Baku Boulevard).
2. **Transform**: clean the data and give each hour a "training score" based on wind, temperature, rain and air quality.
3. **Load**: store the results in a database so they can be queried and analysed over time.
4. **Alert**: send the best training windows of the day to a Telegram chat.

## Tech stack

- Python
- SQL
- Git and GitHub
- Telegram Bot API

*(More tools will be added as the project grows.)*

## Roadmap

- [x] Project setup and repository structure
- [x] Fetch forecast data for one location
- [ ] Clean and store data in a database
- [ ] Training score logic
- [ ] Support several Baku training spots
- [ ] Telegram alerts
- [ ] Scheduling (run automatically every day)
- [ ] Tests and documentation

## Author

**Zaur**, aspiring data engineer based in Baku.
[GitHub](https://github.com/zaurprojects) · [Portfolio](https://zaurprojects.github.io)
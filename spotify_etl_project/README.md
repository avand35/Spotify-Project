# 🎧 Spotify Data Engineering Project

This is a personal data engineering project where I built a complete ETL pipeline to extract, transform, and load Spotify data into a PostgreSQL database. It demonstrates my hands-on skills with Python, database design, and automation.

---

## 📌 Project Overview

- **Dataset:** Publicly available Spotify track data (600K+ songs)
- **Source:** [Kaggle Dataset](https://www.kaggle.com/datasets/vatsalmavani/spotify-dataset/data)
- **Goal:** Design an automated ETL process that:
  - Extracts multiple `.csv` files from a local `data/` folder
  - Dynamically creates database tables
  - Loads data into PostgreSQL
  - Prepares the setup for scheduling via Airflow

---

## 🧰 Tech Stack

| Tool         | Usage                           |
|--------------|----------------------------------|
| Python       | Main scripting language          |
| Pandas       | Data manipulation                |
| psycopg2     | PostgreSQL connection + queries  |
| PostgreSQL   | Data warehouse                   |
| dotenv       | Secrets and environment configs  |
| Airflow      | ETL orchestration                |

---

## 📂 Project Structure


This project implements an end-to-end data engineering and machine learning pipeline that ingests historical weather data, performs feature engineering and
forecasting, and presents results through a React-based analytics dashboard. The system is designed to resemble a real internal analytics tool, emphasizing
clean data flow, explainable modeling, and modular system design rather than black-box approaches.

Historical daily weather data is ingested from the Open-Meteo Historical Weather API and processed using Python. The data pipeline performs cleaning,
aggregation, and transformation steps using Pandas, producing structured CSV and JSON artifacts that can be consumed by both the machine learning pipeline
and the frontend dashboard. The pipeline is intentionally modular, with separate scripts responsible for data ingestion, cleaning, and model training.

Feature engineering focuses on creating interpretable time-series features, including rolling 7-day and 14-day average temperatures to capture
short- and medium-term trends, as well as calendar-based features such as month and day-of-year to model seasonality.
These features are used to train a regression model that predicts the next-day average temperature. The model is trained using a chronological
train/test split to prevent data leakage and evaluated using Mean Absolute Error (MAE), providing a clear and interpretable performance metric.

Model outputs, including predictions and evaluation metrics, are exported as JSON files and served directly to the frontend.
The dashboard is built using React and styled with CSS to resemble a lightweight internal analytics tool. It visualizes historical temperature
trends using charting components and displays the latest machine learning prediction alongside its evaluation metric, allowing users to easily
interpret both past data and forecasted results.

Overall, this project demonstrates end-to-end system thinking across data ingestion, transformation, machine learning, and frontend visualization.
It highlights practical data engineering workflows, applied machine learning with explainable features, and full-stack integration, making it suitable
as a foundation for scalable analytics and forecasting applications.
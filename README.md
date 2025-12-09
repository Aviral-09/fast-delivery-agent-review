# 🚚 Fast Delivery Agent Review Dashboard

A comprehensive data analytics dashboard built with **Streamlit** and **Plotly** to analyze the performance of fast delivery agents (e.g., Blinkit, Zepto, Swiggy Instamart). This project visualizes key metrics such as customer ratings, delivery times, order accuracy, and sentiment analysis.

## 📊 Features

*   **Interactive Dashboard**: A modern, dark-themed UI with high-contrast visibility.
*   **Key Performance Indicators (KPIs)**: Real-time metrics for Avg Rating, Avg Delivery Time, Order Accuracy, and Total Orders.
*   **Advanced Filtering**: Filter data by **Agent (Platform)**, **City**, **Order Type**, or search by **Order ID**.
*   **Visualizations**:
    *   **Agent Ratings**: Bar chart comparing average ratings across platforms.
    *   **Delivery Time Impact**: Line chart showing how delivery duration affects customer ratings.
    *   **Sentiment Analysis**: Donut chart breaking down customer reviews into Positive, Neutral, and Negative.
    *   **City Performance**: Geographical performance insights.
*   **Review Explorer**: Browse individual customer reviews with full details.

## 🛠️ Tech Stack

*   **Python**
*   **Streamlit** (Web Framework)
*   **Plotly Express** (Interactive Charts)
*   **Pandas** (Data Manipulation)
*   **WordCloud** (Text Analysis)

## 🚀 Installation & Setup

1.  **Clone the repository**:
    ```bash
    git clone https://github.com/Aviral-09/fast-delivery-agent-review.git
    cd fast-delivery-agent-review
    ```

2.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

3.  **Generate Data (Optional)**:
    If the dataset is missing or you want new random data, run:
    ```bash
    python generate_dataset.py
    ```

4.  **Run the Dashboard**:
    ```bash
    streamlit run app.py
    ```

## 📂 Project Structure

*   `app.py`: Main Streamlit application code.
*   `generate_dataset.py`: Python script to generate synthetic delivery data.
*   `delivery_agent_reviews.csv`: The dataset used for analysis.
*   `requirements.txt`: List of Python dependencies.

## 🎨 UI/UX

The dashboard features a **High Contrast Dark Mode** design (`#0f172a` background) with neon accents to ensure readability and a premium feel.

---
*Created by Aviral*

# Sentiment Analysis App

This is a simple web-based sentiment analysis app built with Streamlit and TextBlob. It allows users to input any text (such as news headlines or statements) and quickly see the sentiment of the text — whether it’s positive, negative, or neutral — along with polarity and subjectivity scores.

It’s designed as a learning project to demonstrate how text sentiment can be analyzed and visualized in real-time, and serves as a foundation for more advanced financial sentiment or trading applications.

<p align="center">
  <img src="image.png" alt="Sentiment App Screenshot" width="500">
</p>

## Wanna see how this works?

1. Clone the repo

2. Create and activate a venv

   `python3 -m venv venv`

   `source venv/bin/activate   # Linux/macOS`

   `venv\Scripts\activate      # Windows`

3. Install deps

   `pip install -r requirements.txt`

4. Run the App

   `streamlit run main.py`

## Future Improvements

- replace TextBlob with an actual finance specific model for better accuracy
- add live news scraping
- intergrate stock price predicitions or TA (yes ik booo) based on sentiment
- Get much better at everything and actually make something worth posting on GH

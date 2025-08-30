import streamlit as st
from textblob import TextBlob

def create_main_section():
    st.title("Sentiment Analysis App")

def create_text_input():
    return st.text_area(
        "Type or paste text here:",
        value="Blackstone has been invloved in a major fraud case along with Apple, Microsoft and Tesla",
        height=150,
        key="user_input_text"
    )

def analyze_sentiment(text):

    # handle empty input
    if not text:
        return 0.0, 0.0, "Neutral"
    # process text with textblob
    blob = TextBlob(text)
    polarity = blob.sentiment.polarity # -1 (neg) to 1 (pos)
    subjectivity = blob.sentiment.subjectivity # 0 (objective) to 1 (subjective)

    # classify based on polarity
    if polarity > 0.1:
        sentiment_label = "positive"
        symbol = "+"
    elif polarity < -0.1:
        sentiment_label = "negative"
        symbol = "-"
    else:
        sentiment_label = "neutral"
        symbol = "+-"

    return sentiment_label, symbol, polarity, subjectivity

def perform_analysis(text):
    
    if not text:
        st.warning("Please enter some text before running")
        return
    
    with st.spinner("Analyzing..."):
        sentiment, symbol, polarity, subjectivity = analyze_sentiment(text)


    st.subheader("Analysis Results: ")

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            label = "Overall Sentiment",
            value=f"{sentiment} {symbol}"
        )
    
    with col2:
        st.metric(
            label = "Polarity Score",
            value = f"{polarity:.2f}",
            help="ranges from -1 (very -) to +1 (very +), closer to 0 is more neutral"
        )

    st.metric(
        label = "Subjectivity Score",
        value = f"{subjectivity:.2f}",
        help="Ranges from 0 (very objective) to 1 (very subjective)"
    )

def main():
    create_main_section()
    user_text = create_text_input() 
    

    if st.button("Analyze"):
        perform_analysis(user_text)

if __name__ == "__main__":
    main()
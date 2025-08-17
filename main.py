
import nltk
from transformers import pipeline
import numpy as np
import pandas as pd
from textblob import TextBlob

# Download necessary NLTK data (only needs to be done once)
try:
    nltk.data.find('tokenizers/punkt')
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('punkt')
    nltk.download('stopwords')


# Sample news articles (replace with actual news API calls in a real application)
news_articles = [
    {"title": "Stock Market Soars to New Highs", "content": "The stock market experienced a significant surge today, reaching record highs.", "source": "Financial Times"},
    {"title": "Local Bakery Wins National Award", "content": "The charming local bakery, 'Sweet Surrender,' won a prestigious national award for its innovative pastries.", "source": "Local News"},
    {"title": "Severe Weather Warning Issued", "content": "A severe weather warning has been issued for the region, with heavy rain and strong winds expected.", "source": "National Weather Service"},
    {"title": "New Study Reveals Surprising Health Benefits of Coffee", "content": "A recent study suggests that moderate coffee consumption may have several health benefits.", "source": "Medical Journal"},
    {"title": "Political Tensions Rise in the Region", "content": "Political tensions are escalating in the region, raising concerns about potential conflict.", "source": "International News"}
]

# Synthetic user sentiment preferences (replace with actual user profile data)
user_preferences = {
    "positive": 0.7,  # 70% preference for positive news
    "negative": 0.2,  # 20% preference for negative news
    "neutral": 0.1   # 10% preference for neutral news
}

# Function to analyze sentiment using TextBlob
def analyze_sentiment(text):
    analysis = TextBlob(text)
    polarity = analysis.sentiment.polarity
    if polarity > 0.1:
        return "positive"
    elif polarity < -0.1:
        return "negative"
    else:
        return "neutral"

# Sentiment analysis pipeline using transformers (optional, for more advanced analysis)
classifier = pipeline("sentiment-analysis")

# Process news articles and filter based on user preferences
def filter_news(articles, preferences):
    filtered_articles = []
    for article in articles:
        sentiment = analyze_sentiment(article["content"]) #or classifier(article["content"])[0]["label"]
        if sentiment == "positive" and np.random.rand() < preferences["positive"]:
            filtered_articles.append(article)
        elif sentiment == "negative" and np.random.rand() < preferences["negative"]:
            filtered_articles.append(article)
        elif sentiment == "neutral" and np.random.rand() < preferences["neutral"]:
            filtered_articles.append(article)
    return filtered_articles

# Aggregate and display news based on filtered results
personalized_news = filter_news(news_articles, user_preferences)

print("Personalized News Feed:")
for article in personalized_news:
    print(f"Title: {article['title']}\nSource: {article['source']}\n---")

#Further development would involve integrating a real-time news API, a more sophisticated sentiment analysis model, and a mechanism for dynamically updating user preferences based on their engagement with the news feed.  Error handling and more robust data structures would also be beneficial.
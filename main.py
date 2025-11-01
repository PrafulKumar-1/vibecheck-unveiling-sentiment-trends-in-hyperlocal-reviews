import pandas as pd
import nltk
from nltk.sentiment.vader import SentimentIntensityAnalyzer
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.preprocessing import MinMaxScaler

# Download required NLTK data (only needs to be done once)
try:
    nltk.data.find('sentiment/vader_lexicon')
except LookupError:
    nltk.download('vader_lexicon')

# Sample data (replace with your actual data source)
data = {
    'Business': ['Coffee Shop A', 'Coffee Shop B', 'Restaurant X', 'Restaurant Y', 'Grocery Store P', 'Grocery Store Q'],
    'Neighborhood': ['Downtown', 'Downtown', 'Uptown', 'Uptown', 'Suburb', 'Suburb'],
    'Review': [
        "Great coffee and atmosphere!",
        "Okay coffee, a bit overpriced.",
        "Delicious food, excellent service.",
        "Food was bland, service was slow.",
        "Good selection, reasonable prices.",
        "Limited selection, a bit expensive."
    ]
}

df = pd.DataFrame(data)

# Initialize Sentiment Analyzer
analyzer = SentimentIntensityAnalyzer()

# Function to get sentiment scores
def get_sentiment_scores(text):
    return analyzer.polarity_scores(text)

# Apply sentiment analysis
df['Sentiment_Scores'] = df['Review'].apply(get_sentiment_scores)
df['Compound'] = df['Sentiment_Scores'].apply(lambda x: x['compound'])

# Categorize sentiment
def categorize_sentiment(score):
    if score > 0.05:
        return 'Positive'
    elif score < -0.05:
        return 'Negative'
    else:
        return 'Neutral'

df['Sentiment'] = df['Compound'].apply(categorize_sentiment)

# Aggregate sentiment by neighborhood
neighborhood_sentiment = df.groupby('Neighborhood')['Compound'].mean().reset_index()

# Normalize sentiment scores to a 0-1 range for better visualization
scaler = MinMaxScaler()
neighborhood_sentiment['Normalized_Sentiment'] = scaler.fit_transform(neighborhood_sentiment[['Compound']])

# Visualization
plt.figure(figsize=(10, 6))
sns.barplot(x='Neighborhood', y='Normalized_Sentiment', data=neighborhood_sentiment, palette='viridis')
plt.title('Average Sentiment by Neighborhood')
plt.ylabel('Normalized Sentiment Score (0-1)')
plt.xlabel('Neighborhood')
plt.ylim(0, 1)  # Ensure y-axis is between 0 and 1
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# Aggregate sentiment by business
business_sentiment = df.groupby('Business')['Compound'].mean().reset_index()

# Normalize sentiment scores to a 0-1 range for better visualization
business_sentiment['Normalized_Sentiment'] = scaler.fit_transform(business_sentiment[['Compound']])

# Visualization
plt.figure(figsize=(12, 6))
sns.barplot(x='Business', y='Normalized_Sentiment', data=business_sentiment, palette='mako')
plt.title('Average Sentiment by Business')
plt.ylabel('Normalized Sentiment Score (0-1)')
plt.xlabel('Business')
plt.ylim(0, 1)  # Ensure y-axis is between 0 and 1
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.show()
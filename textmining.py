import pandas as pd
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score
data = {
'text': [
'Get free coupons now!',
'Hey, are we meeting for coffee?',
'Win a $1000 prize today',
"Don't forget the meeting at 5",
'Congratulations, you won a gift card!',
'Can you send me the report by tomorrow?',
'URGENT: Your account has been compromised. Click here.',
'Lunch was great, let us do it again soon.'
],
'label': ['spam', 'ham', 'spam', 'ham', 'spam', 'ham', 'spam', 'ham']
}
df = pd.DataFrame(data)
tfidf = TfidfVectorizer(stop_words='english', ngram_range=(1,2))
X = tfidf.fit_transform(df['text'])
y = df['label']
X_train, X_test, y_train, y_test = train_test_split(
X, y, test_size=0.25, random_state=42, stratify=y
)
model = MultinomialNB()
model.fit(X_train, y_train)
predictions = model.predict(X_test)
print(f"Model Accuracy: {accuracy_score(y_test, predictions) * 100:.2f}%")
print("Actual labels: ", list(y_test))
print("Predicted labels:", list(predictions))
scores = cross_val_score(model, X, y, cv=4)
print("Cross-validation scores:", scores)
print(f"Mean CV Accuracy: {scores.mean() * 100:.2f}%")
test_msg = ["You have a free credit score update waiting"]
test_seq = tfidf.transform(test_msg)
print(f"Prediction for '{test_msg[0]}': {model.predict(test_seq)[0]}")
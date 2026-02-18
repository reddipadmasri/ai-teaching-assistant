from sentence_transformers import SentenceTransformer
from sklearn.linear_model import LogisticRegression

# Load embedding model
model = SentenceTransformer('all-MiniLM-L6-v2')



train_queries = [
    "Explain backpropagation",
    "Can you explain gradient descent?",
    "Give me an example of neural networks",
    "Show me an example of optimization",
    "I don't understand backpropagation",
    "Why is gradient descent not converging?",
    "Revise optimization techniques",
    "Help me revise neural networks",
    "What is backpropagation?",
    "Clarify loss functions",
    "Give basic explanation of CNN",
    "Advanced derivation of backpropagation",
    "Introduction to neural networks",
    "Derive gradient descent formula",
    "Basic concepts of optimization",
    "Explain convolutional neural networks",
    "Advanced neural network architectures",
    "Revise gradient descent",
    "I am confused about loss functions",
    "Give an example of backpropagation"
]

# Intent labels
train_labels_intent = [
    "Explanation",
    "Explanation",
    "Example",
    "Example",
    "Doubt clarification",
    "Doubt clarification",
    "Revision",
    "Revision",
    "Explanation",
    "Doubt clarification",
    "Explanation",
    "Explanation",
    "Explanation",
    "Explanation",
    "Explanation",
    "Explanation",
    "Explanation",
    "Revision",
    "Doubt clarification",
    "Example"
]

# Topic labels
train_labels_topic = [
    "Backpropagation",
    "Gradient Descent",
    "Neural Networks",
    "Optimization",
    "Backpropagation",
    "Gradient Descent",
    "Optimization",
    "Neural Networks",
    "Backpropagation",
    "Neural Networks",
    "Neural Networks",
    "Backpropagation",
    "Neural Networks",
    "Gradient Descent",
    "Optimization",
    "Neural Networks",
    "Neural Networks",
    "Gradient Descent",
    "Neural Networks",
    "Backpropagation"
]



X_train = model.encode(train_queries)



intent_classifier = LogisticRegression(max_iter=1000)
intent_classifier.fit(X_train, train_labels_intent)

topic_classifier = LogisticRegression(max_iter=1000)
topic_classifier.fit(X_train, train_labels_topic)



def classify_query(query):
    embedding = model.encode([query])

    # ML Predictions
    intent = str(intent_classifier.predict(embedding)[0])
    topic = str(topic_classifier.predict(embedding)[0])

    # Difficulty Logic
    query_lower = query.lower()

    if "basic" in query_lower or "introduction" in query_lower:
        difficulty = "Beginner"
    elif "advanced" in query_lower or "derive" in query_lower:
        difficulty = "Advanced"
    else:
        difficulty = "Intermediate"

    return {
        "intent": intent,
        "topic": topic,
        "difficulty_level": difficulty
    }

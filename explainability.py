def explain_prediction(model, email_text, top_n=10):

    # Extract the trained pipeline components
    vectorizer = model.steps[0][1]
    classifier = model.steps[-1][1]

    # Convert the email into TF-IDF features
    features = vectorizer.transform([email_text])

    # Retrieve feature names and model coefficients
    feature_names = vectorizer.get_feature_names_out()
    coefficients = classifier.coef_[0]

    # Calculate individual feature contributions
    contributions = features.multiply(coefficients).tocoo()

    spam_words = []
    legitimate_words = []

    for index, score in zip(
        contributions.col, contributions.data
    ):
        word = feature_names[index]

        if score > 0:
            spam_words.append((word, float(score)))

        elif score < 0:
            legitimate_words.append((word, float(score)))

    # Rank features by their influence
    spam_words.sort(
        key=lambda x: x[1], reverse=True
    )

    legitimate_words.sort(
        key=lambda x: x[1]
    )

    return {
        "spam_words": spam_words[:top_n],
        "legitimate_words": legitimate_words[:top_n]
    }
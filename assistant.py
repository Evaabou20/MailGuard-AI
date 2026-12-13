
def get_response(question, analysis=None):

    question = question.lower().strip()

    # Explain the latest email classification
    if any(word in question for word in [
        "why", "flagged", "explain", "contribution"
    ]):

        if not analysis:
            return "Please scan an email first so I can explain the results."

        probability = analysis["spam_probability"]

        classification = (
            "spam" if analysis["prediction"] == 1
            else "likely legitimate"
        )

        spam_words = analysis.get("spam_words", [])
        legitimate_words = analysis.get("legitimate_words", [])

        response = (
            f"Your email was classified as **{classification}**, "
            f"with a spam probability of **{probability:.2f}%**.\n\n"
        )

        if spam_words:
            response += "**Features supporting spam:**\n"

            for word, score in spam_words[:5]:
                response += f"- {word}\n"

        if legitimate_words:
            response += "\n**Features supporting legitimacy:**\n"

            for word, score in legitimate_words[:5]:
                response += f"- {word}\n"

        response += (
            "\nThese features influenced the model's prediction, "
            "but they do not independently prove that an email "
            "is safe or malicious."
        )

        return response

    # Explain probability
    elif "probability" in question or "confidence" in question:

        if analysis:
            return (
                f"Your latest email has a spam probability of "
                f"**{analysis['spam_probability']:.2f}%** "
                f"and a model confidence of "
                f"**{analysis['confidence']:.2f}%**. "
                "These are model estimates, not guarantees."
            )

        return "Please scan an email first to obtain a probability score."

    # Security recommendations
    elif any(word in question for word in [
        "what should", "safe", "suspicious", "recommend"
    ]):
        return (
            "Here are my security recommendations:\n\n"
            "- Avoid clicking unexpected links.\n"
            "- Verify the sender independently.\n"
            "- Never share passwords through email.\n"
            "- Report suspicious messages when appropriate."
        )

    elif "phishing" in question:
        return (
            "Phishing is a cyberattack where attackers "
            "impersonate trusted organizations to steal "
            "personal or financial information."
        )

    elif "link" in question:
        return (
            "Verify the domain independently before opening "
            "a link. I cannot confirm whether a website is safe."
        )

    elif "password" in question:
        return (
            "Use strong, unique passwords and enable "
            "multi-factor authentication. Never share "
            "your password through email."
        )

    elif "spam" in question:
        return (
            "Spam refers to unwanted or unsolicited emails. "
            "Some spam messages contain scams or malicious links."
        )

    elif question in ["hi", "hello", "hey"]:
        return (
            "Hello! I'm your MailGuard AI Security Assistant. "
            "How can I help you today?"
        )

    else:
        return (
            "I can explain email classifications, model "
            "confidence, feature contributions, phishing, "
            "and cybersecurity recommendations."
        )
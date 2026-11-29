from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def check_duplicate(new_report, old_reports):

    if not old_reports:
        return None, 0

    documents = old_reports + [new_report]

    vectorizer = TfidfVectorizer()

    vectors = vectorizer.fit_transform(documents)

    similarities = cosine_similarity(
        vectors[-1],
        vectors[:-1]
    )[0]

    best_index = similarities.argmax()

    best_score = similarities[best_index]

    return best_index, best_score
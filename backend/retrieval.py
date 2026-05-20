from sklearn.metrics.pairwise import cosine_similarity
import numpy as np


def retrieve_answer(user_embedding, question_embeddings, answers):

    similarity = cosine_similarity(
        [user_embedding],
        question_embeddings
    )

    index = np.argmax(similarity)

    score = similarity[0][index]

    if score < 0.4:
        return 'Sorry, I could not understand your question.'

    return answers[index]
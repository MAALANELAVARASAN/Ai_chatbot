import pandas as pd

from embeddings import generate_embeddings
from retrieval import retrieve_answer


def chatbot_response(user_question, domain):

    file_path = f'../faq_data/{domain}.csv'

    data = pd.read_csv(file_path)

    questions = data['question'].tolist()

    answers = data['answer'].tolist()

    question_embeddings = generate_embeddings(questions)

    user_embedding = generate_embeddings([user_question])[0]

    response = retrieve_answer(
        user_embedding,
        question_embeddings,
        answers
    )

    return response
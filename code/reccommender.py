
import numpy as np
import pandas as pd
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity


HOBBIES_PATH = "data/hobbies descriptions.csv"
STUDENTS_PATH = "data/student_hobby_survey.xlsx"

MODEL_NAME = "all-MiniLM-L6-v2"
STUDENT_NAME_COL = "Student"
HOBBY_NAME_COL = "Hobby"
HOBBY_TEXT_COL = "Description"


# Load data
hobbies = pd.read_csv(HOBBIES_PATH)
students = pd.read_excel(STUDENTS_PATH)


# Use all string columns except the student name as text input
text_cols = [
    col for col in students.columns
    if students[col].dtype == "object" and col != STUDENT_NAME_COL
]

students["combined_response"] = (
    students[text_cols]
    .fillna("")
    .astype(str)
    .agg(" ".join, axis=1)
    .str.replace(r"\s+", " ", regex=True)
    .str.strip()
)


# Embed text
model = SentenceTransformer(MODEL_NAME)

hobby_embeddings = model.encode(
    hobbies[HOBBY_TEXT_COL].fillna("").astype(str).tolist(),
    show_progress_bar=True,
    convert_to_numpy=True,
)

student_embeddings = model.encode(
    students["combined_response"].tolist(),
    show_progress_bar=True,
    convert_to_numpy=True,
)


# Student-to-hobby similarity
similarity_matrix = cosine_similarity(student_embeddings, hobby_embeddings)


def get_ranked_hobbies_for_student(student_name, top_k=5):
    student_idx = students.index[students[STUDENT_NAME_COL] == student_name][0]
    scores = similarity_matrix[student_idx]
    top_idx = np.argsort(scores)[::-1][:top_k]

    return pd.DataFrame({
        "rank": np.arange(1, len(top_idx) + 1),
        "hobby": hobbies.iloc[top_idx][HOBBY_NAME_COL].values,
        "description": hobbies.iloc[top_idx][HOBBY_TEXT_COL].values,
        "similarity": scores[top_idx],
    })

#print("Available students:", students[STUDENT_NAME_COL].unique())

#df=get_ranked_hobbies_for_student("Student 3", top_k=5)
#print(df[["hobby", "similarity"]])

print(students.loc[students[STUDENT_NAME_COL] == "Student 1", "combined_response"].iloc[0])
print(students.loc[students[STUDENT_NAME_COL] == "Student 2", "combined_response"].iloc[0])



# 04_sentence_embedding.py

from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np
import matplotlib.pyplot as plt
from util.print_util import pp

# 다국어 문장 임베딩 모델 불러오기
model = SentenceTransformer(
    "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
)

# 검색 대상 문서
documents = [
    "강아지는 사람과 함께 생활하는 반려동물이다.",
    "고양이는 집에서 기르는 동물이다.",
    "자동차는 도로를 이동하는 교통수단이다.",
    "파이썬은 인공지능 개발에 활용된다.",
    "반려견은 사람과 정서적 교감을 나눈다."
]

# 사용자 질문
query = "사람이 집에서 기르는 애완동물"

# 전체 문서를 임베딩 벡터로 변환
document_vectors = model.encode(documents)

# 질문을 임베딩 벡터로 변환
query_vector = model.encode([query])

# 임베딩 벡터의 크기 확인
pp("문서 벡터 Shape:", document_vectors.shape)
pp("질문 벡터 Shape:", query_vector.shape)

# 첫 번째 문서 벡터의 일부 출력
pp("벡터 일부:", document_vectors[0][:10])

# 질문과 각 문서의 코사인 유사도 계산
scores = cosine_similarity(
    query_vector,
    document_vectors
)[0]

# 유사도 기준 내림차순 정렬
indices = np.argsort(scores)[::-1]

# 검색 결과 출력
for index in indices:
    pp(f"{scores[index]:.4f} | {documents[index]}")

# 그래프에 사용할 문서 번호 생성
labels = [f"Doc {i + 1}" for i in range(len(documents))]

# 문서별 유사도 막대그래프 생성
plt.figure(figsize=(9, 5))
plt.barh(labels, scores)

# 그래프 제목 및 축 설정
plt.title("Semantic Similarity")
plt.xlabel("Cosine Similarity")
plt.ylabel("Documents")
plt.grid(axis="x", alpha=0.3)

# 그래프 출력
plt.tight_layout()
plt.show()

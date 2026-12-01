import numpy as np
from util.print_util import pp

# 비교할 두 개의 벡터 생성
a = np.array([1, 2]) # 리스트 > 넘파이 배열
b = np.array([2, 3])

# 두 벡터의 내적 계산
dot_product = np.dot(a, b) # 내적 = 1*2 + 2*3 = 8

# 각 벡터의 크기(L2 Norm) 계산
norm_a = np.linalg.norm(a) # 벡터 A의 크기
norm_b = np.linalg.norm(b)

# 코사인 유사도 계산
# 코사인 유사도 = (A·B) / (||A|| * ||B||)
similarity = dot_product / (norm_a * norm_b)

# 부동소수점 계산 오차 방지
# 코사인 유사도 값이 -1과 1 사이에 있도록 제한
similarity = np.clip(similarity, -1, 1)

# 두 벡터 사이의 각도 계산
# 각도 = arccos(코사인 유사도)
# np.degrees() 함수를 사용하여 라디안을 도 단위로 변환
angle = np.degrees(np.arccos(similarity))

# 유클리드 거리 계산
# 유클리드 거리 = ||A - B|| = sqrt((x2 - x1)^2 + (y2 - y1)^2)
distance = np.linalg.norm(a - b)

# 계산 결과 출력
pp("벡터 A:", a)
pp("벡터 B:", b)
pp("내적:", dot_product)
pp("벡터 A 크기:", norm_a)
pp("벡터 B 크기:", norm_b)
pp(f"코사인 유사도: {similarity:.4f}")
pp(f"벡터 사이 각도: {angle:.2f}도")
pp(f"유클리드 거리: {distance:.4f}")
# 리스트와 내장함수를 이용한 데이터 집계
views = [123, 98, 256, 175, 300]
print("sum: ", sum(views))
print("length: ", len(views))
print("평균 조회수: %.2f" %(sum(views)/len(views)))
print(f"평균 조회수: {sum(views)/len(views):.2f}")
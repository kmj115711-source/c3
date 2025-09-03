# 논리 연산자로 조건식 만들기

# and : 두항이 모두 참이면 결과가 참 (이항)
# 두항은 bool 결과도 bool
print(True and True) #true
print(True and False) #false

# or
print(True or False) #true
print(False or False) #false

# 변수를 사용해서 조건식 만들기
age = 20 #나이
money = 10000 #소지금
# 나이가 20살 이상이고, 소지금이 20000원 이상이면 참 
# 두 조건을 모두 만족하면 True(참)
print(age >= 20 and money >= 20000 ) #false

# not : 부정 연산자 (단항)
# bool 값을 반대로 바꿈
print(not True) #false


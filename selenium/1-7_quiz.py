# 1. while문을 이용하여 사용자에게 'exit'를 입력받기 전까지 계속 입력받기
while('true'):
    answer = input('입력을 종료하려면 "exit"를 입력하십시오: ')
    if answer == 'exit':
        break


# 2. 문자열 '반복입니다.'를 5번 반복 출력하기
for a in range(0, 5):
    print('반복입니다.')


# 3. 사용자에게 입력받은 정수가 홀수인지 짝수인지 판별하여 결과를 출력하기
number = int(input('정수를 입력해주세요: '))

if number % 2 == 0:
    print('짝수입니다.')
elif number % 2 == 1:
    print('홀수입니다.')


# 4. 1~10 사이의 정수 1개를 입력받아 해당 구구단 단을 출력하기
number2 = int(input('1~10 사이의 정수를 입력해주세요: '))

for i in range(1, 10):
    print(f'{number2} x {i} = {number2 * i}')


# 5. 하나의 정수를 입력받아 '입력 받았습니다.' 문구를 출력하고, 입력한 정수가 50 이상인 경우에만 '출력합니다.'를 출력하기
num = int(input('정수를 입력해주세요: '))

print('입력 받았습니다.')

if num >= 50:
    print('출력합니다.')
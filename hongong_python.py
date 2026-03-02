print("IDLE에서 파이썬 코드를")
print("작성해서 출력해 보는")
print("예제입니다")

print(type("안녕하세요"))
print("\"안녕하세요\"라고 말했습니다.")

# 슬레시 문자.이스케이프/줄바꿈/탭

print("이름\n나이\n지역")
print("이름\t나이\t지역")

print("""이름
      나이
      지역
      """)
print("""이름
      나이
      지역""")
print("""\t이름
      나이
      지역""")

print("""이름\
      나이
      지역\
      """)
print("""\
      이름
      나이
      지역\
      """)
print("""
      이름
      나이
      지역
      """)
print("안녕"+"하세요")
print("안녕"+"!")
print("안녕하세요"+"1")
print("감사합니다... " * 3)

print("문자 선택 연산자에 대해 알아보겠습니다.")
print("안녕하세요"[0])
print("안녕하세요"[1])
print("안녕하세요"[2])
print("안녕하세요"[3])
print("안녕하세요"[4])
# print("안녕하세요"[21])

print("안녕하세요"[0:3])
print("안녕하세요"[3:5])
print("안녕하세요"[1:])
print("안녕하세요"[0:])
print("안녕하세요"[:3])
print("안녕하세요"[:4])
print("안녕하세요"[:5])
# 포인트! 첫 숫자는 포함하되, 마지막 숫자 지점은 포함하지 않는다.
# 포인트2! 앞의 출력 부분에서 [] 인덱스를 이용해서 뽑아낼 수 있다.
# 인덱싱과 슬라이싱
print(len("안녕하세요"))

# 소수점이 없는 숫자 = 정수형 = int
# 소수점이 있는 숫자 = 실수형 = float

print(0)
print(type(0))
print(type(0.00))

print("5 + 7 = ", 5+7)
print("10 // 5 = ", 10//5)
print("10 // 3 = ", 10//3)
print("10 % 3 = ", 10%3)
print("10 / 3 = ", 10/3)
# // = 정수 몫 출력, % = 나머지 출력, / = 일반적 나누기
print("2 ** 4 = ", 2**4)
print("2 * 4 = ", 2*4)
# ** = 제곱, * = 일반적 곱하기

print("안녕"+"하세요")
print("안녕","하세요")
print(("안녕" + "하세요")*3)
pi = 3.14159265
print(pi)
print(type(pi))
print(pi + 2)
r = 10
print("원의 둘레 = ", 2*pi*r)
print("원의 넓이 = ", pi*r*r )
# input
input("인사말을 입력하세요> ")
string = input("입력 >  ")
print("자료 : ", string)
print("자료형 : ", type(string))
# CAST, int(), float()
string_a = int(input("입력A > "))
string_b = int(input("입력B > "))
print("숫자자료 : ", string_a + string_b)
# 자료형 변환 : int() , float() , str()
a = str(52)
b = str(52.125)
print(type(a), a)
print(type(b), b)
print(type(a))
print(a + b)
raw_input = input("inch 단위의 숫자를 입력하세요 > ")
inch = int(raw_input)
cm = inch * 2.54
print(inch, "inch는 cm 단위로", cm, "cm입니다.")
a = input("문자열 입력 > ")
b = input("문자열 입력 > ")
print(a, b)
a = b
b = a
print (a, b)
# FORMAT배우기
string_a = "{}".format(10)
print(type(string_a), string_a)
string_a = "{}만 원".format(5000)
string_b = "파이썬 열공하여 연봉 {}만 원 만들기".format(4000)
string_c = "{} {} {}".format(3000,4000,5000)
string_d = "{} {} {}".format(1, "문자열", True)
print(string_a)
print(string_b)
print(string_c)
print(string_d)
output_a = "{:d}".format(52)
output_b = "{:5d}".format(52)
output_c = "{:10d}".format(52)
output_d = "{:05d}".format(52)
output_e = "{:05d}".format(52)
print(output_a)
print(output_b)
print(output_c)
print(output_d)
print(output_e)
# {:d} : 정수, Decimal
# {:f} : 실수, Float
# {:s} : 문자열, String
# {:b} : 2진수, Binary
# {:x} : 16진수, Hexadecimal
# {:g} : 일반적인, general
output_a = "{:f}".format(52.125)
output_b = "{:15f}".format(52.125)
output_c = "{:+15f}".format(52.125)
output_d = "{:+015f}".format(52.125)
print(output_a)
print(output_b)
print(output_c)
print(output_d)
output_a = "{:15.3f}".format(52.125)
output_b = "{:15.1f}".format(52.125)
print(output_a)
print(output_b)
# upper, lower, 비파괴적함수
a = "abcdefg"
print(a.upper())
print(a.lower())
# STRIP, 공백 지우기/ strip() lstrip() rstrip() -> l과 r은 거의 사용하지 않는다.
input_a = """
      안녕하세요
문자열의 함수를 알아보기
"""
print(input_a)
print(input_a.strip())
# isOO()
print("TrainA10".isalnum())
print("10".isdigit())
# 특정문자찾기 find() rfind()
pr_a = "안녕,안녕하세요".find("안녕")
print(pr_a)
pr_b = "안녕,안녕하세요".rfind("안녕")
print(pr_b)
# IN 연산자 알아보기
print("안녕" in "안녕하세요")
print("잘자요" in "안녕하세요")
print("14" in "3.14159265357698")
# 문자열 가르기 split()

from mpmath import mp
mp.dps = 100000000
pi_string = str(mp.pi)
print(type(pi_string))
if "75624022" in pi_string:
    print("찾았다")
else:
      print("없습니다.")

from mpmath import mp
mp.dps = 5000000
my_phone = "75624022"

print(f"원주율 {mp.dps}자리를 계산 중입니다... 잠시만 기다려 주세요.")

pi_string = str(mp.pi). replace(".","")
if my_phone in pi_string:
    pos = pi_string.find(my_phone)
    print(f"축하합니다! {my_phone}을(를) 찾았습니다.")
    print(f"위치 : 원주율 {pos}번째 자리에서 시작.")

else:
    print(f"아쉽게도 {mp.dps}자리 안에는 {my_phone}이 없습니다.")
# 쉽게쓰고 리스트로 데이터세트 만들기
a = "10 20 30 40 50".split(" ")
print(a)
b = "1, 2, 3, 4, 5".split(",")
print(b)
print(f"""1 + 2 = {3+4}
2 + 3 = {2+3}
3 + 4 = {3+4}""")
a = "apple"
b = "banana"
print(f"""a로 시작하는 {a}
b로 시작하는 {b}
c로 시작하는 것은?""")
# 도전문제 1
pi = float(3.141592) # 라고하자
r = 5
vol = (4/3) * pi * (r**3)
sur = 4 * pi * (r ** 2)
print(f"반지름을 {r} 이라고 할 때,\n구의 부피는 {vol}이고,\n구의 겉넓이는 {sur}입니다.")
b_len = float(input("밑변의 길이를 입력해 주세요 : "))
h_len = float(input("높이의 길이를 입력해 주세요 : "))
s_len = float(((b_len**2)+(h_len**2))**(1/2))
print(f"빗변의 길이는 {s_len}입니다.")

# IF
if True:
    print("True입니다")
    print("정말 Ture네요")
number = int(input("정수입력 >"))
if number > 0:
    print("양수")
if number < 0:
    print("음수")
if number == 0:
    print("0")
import datetime
now = datetime.datetime.now()
print(now.year, "년")
print(now.month, "월")
print(now.day, "일")
print(now.hour, "시")
print(now.minute, "분")
print(now.second, "초")
import datetime
now = datetime.datetime.now()
print(f"{now.year}년 {now.month}월 {now.day}일 {now.hour}시 {now.minute}분 {now.second}초")
import datetime
now = datetime.datetime.now()
if now.hour < 12:
    print(f"현재 시각은 {now.hour}시로 오전입니다!")
if now.hour >=12:
    print(f"현재 시각은 {now.hour}시로 오후입니다!")
number = input("정수입력 >")
last = int(number[-1])
if last == 0 or last == 2 or last == 4 \
or last == 6 or last == 8:
    print("짝수입니다")
if last == 1 or last == 3 or last == 5 \
or last == 7 or last == 9:
    print("홀수입니다")
number = input("정수입력 > ")
last = number[-1]
if last in "02468":
    print("짝수입니다")
if last in "13579":
    print("홀수입니다")
number = int(input("정수입력 > "))
if number % 2 == 0:
    print("짝수입니다")
if number % 2 ==1:
    print("홀수입니다")
score = float(input("학점입력 > "))
if score == 4.5:
    print("신")
elif 4.2 <= score:
    print("교수님의 사랑")
elif 3.5 <= score:
    print("현 체제의 수호자")
elif 2.8 <= score:
    print("일반인")
elif 2.3 <= score:
    print("일탈을 꿈꾸는 소시민")
elif 1.75 <= score:
    print("오락문화의 선구자")
elif 1.0 <= score:
    print("천민")
else:
    print("시대를 앞서가는 혁명의 씨앗")
# 조건식이 2개면 if/if OR if/else
# 조건식이 3개 이상이면 if/elif...elif/else
# IF식은 위에서 아래로 흐른다는 것을 생각하며 효율적인 코드 작성하기
# PASS 이해하기
NotImplementedError 
number = int(input("정수입력>"))
if number > 0:
    pass
else:
    pass

# 도전문제 1

import datetime
now = datetime.datetime.now()

ans = input("입력 : ")
if "안녕" in ans:
    print("안녕하세요.")
elif "몇 시" in ans:
    print(f"지금은 {now.hour}시 입니다." )
else:
    print(f"{ans}")

# 도전문제 2
num = int(input("정수를 입력해주세요 > "))
if num % 2 == 0:
    print(f"{num}은 2로 나누어지는 숫자입니다.")
else:
    print(f"{num}은 2로 나누어지는 숫자가 아닙니다.")
if num % 3 == 0:
    print(f"{num}은 3으로 나누어지는 숫자입니다.")
else:
    print(f"{num}은 3으로 나누어지는 숫자가 아닙니다.")
if num % 4 == 0:
    print(f"{num}은 4로 나누어지는 숫자입니다.")
else:
    print(f"{num}은 4로 나누어지는 숫자가 아닙니다.")
if num % 5 == 0:
    print(f"{num}은 5로 나누어지는 숫자입니다.")
else:
    print(f"{num}은 5로 나누어지는 숫자가 아닙니다.")
# LIST
list_a = [1,2,3]
list_b = [4,5,6]
print("#리스트")
print("list_a = ", list_a)
print("list_b = ", list_b)
print(type(list_a))
print("#리스트 기본 연산자")
print("list_a + list_b = ", list_a + list_b)
print("list_a * 3 = ", list_a * 3)
print()
print("# 길이구하기")
print("len(list_a) = ", len(list_a))
list_c = [[1,2,3],[4,5,6],[7,8,9,10]]
print(list_c)
print(type(list_c))
# APPEND 와 INSERT 알아보기
list_a.append(4)
list_a.append(5)
print(list_a)
list_a.insert(0,10)
print(list_a)
# 한꺼번에 넣기 EXTEND // APPEND -> INSERT -> EXTEND
list_a.extend([6,7,8])
print(list_a)
# list 내의 제거 -> del, pop, remove, clear
list_a = [0,1,2,3,4,5]
del list_a[1]
print(list_a)
list_a.pop(2)
print(list_a)
list_b = [0,1,2,3,4,5,6]
del list_b[3:6]
print(list_b)
list_b.remove(6)
print(list_b)
list_b.clear()
print(list_b)
# SORT 알아보기 - 파괴적 함수
list_s = [123,50,32,259,101,456]
list_s.sort()
print(list_s)
# FOR 알아보기
for i in range(100):
    print("출력")
array = [273,32,103,57,52]
for element in array:
    print(element)
print(array)
print(element)

# 예제 2
numbers = [273, 103, 5, 32, 65, 9, 72, 800, 99]
for number in numbers:
    if number >= 100:
        print("- 100 이상의 수 : ", number)
    
# 예제 3
numbers = [273, 103, 5, 32, 65, 9, 72, 800, 99]

for number in numbers:
    if number % 2 == 0:
        print(f"{number}은 짝수입니다.")
    else:
        print(f"{number}은 홀수입니다.")
    if number < 10:
        print(f"{number}은 1자리수입니다.")
    elif number < 100:
        print(f"{number}은 2자리수입니다.")
    else:
        print(f"{number}은 3자리수 이상의 수입니다.")

# 예제 4
numbers = [1,2,3,4,5,6,7,8,9]
output = [[],[],[]]
print(output)
for number in numbers:
    output[(number-1) % 3].append(number)
print(output)

# 예제 5, 4-3 보고 다시풀어보기
numbers = [1,2,3,4,5,6,7,8,9]
for i in range (0, len(numbers) // 2):
    # j가 1,3,5,7이 나오려면
    # 어떤 식을 활용해야 할까요?
    j = i * 2 + 1
    print(f"i = {i}, j = {j}")
    numbers[j] = numbers[j] ** 2
print(numbers)

# 딕셔너리 이해하기
dict_a = {
    "name" : "어벤져스 엔드게임",
    "type" : "히어로 무비"
}
print(dict_a)
print(dict_a["name"])
print(dict_a["type"])
dict_b = {
    "director" : ["안소니 루소", "조 루소"],
    "cast" : ["아이언맨","타노스", "토르", "닥터스트레인지", "헐크"]
    }
print(dict_b)

dictionary = {}
print("요소 추가 이전 : ", dictionary)
dictionary["name"] = "새로운 이름"
dictionary["head"] = "새로운 정신"
dictionary["body"] = "새로운 몸"
print("요소 추가 이후 : ", dictionary)
del dictionary["body"]
del dictionary["head"]
print("요소 삭제 이후 : ", dictionary)
# IN / GET / FOR 이용한 키워드
# IN 키워드
dictionary = {
    "name" : "7D 건조 망고",
    "type" : "당절임",
    "ingredient" : ["망고", "설탕", "메타중아황산나트륨", "치자황색소"],
    "origin" : "필리핀"
}
key = input("> 접근하고자 하는 키")
if key in dictionary:
    print(dictionary[key])
else:
    print("존재하지 않는 키에 접근하고 있습니다.")

# GET 함수 
value = dictionary.get("존재하지 않는 키")
print("값", value)

if value == None:
    print("존재하지 않는 키에 접근했었습니다.")

# FOR 반복문 활용하기
for key in dictionary:
    print("key", ":", dictionary[key])

print(dictionary)

# 확인문제 2
pets = [
    {"name" : "구름", "age" : 5},
    {"name" : "초코", "age" : 3},
    {"name" : "아지", "age" : 1},
    {"name" : "호랑이", "age" : 1}
]
print("# 우리 동네 애완 동물들")
for pet in pets:
    print(f"{pet['name']} {pet['age']}살")

# 확인문제 3 / 빈도수 계산 문제. 자주 이용되니 많이 익히기 **
numbers = [1,2,6,8,4,3,2,1,9,5,4,9,7,2,1,3,5,4,8,9,7,2,3]
counter ={}
for number in numbers:
    if number not in counter:
        counter[number] = 0
    counter[number] += 1

print(counter)

# 확인문제 3 확장성 문제 / 히스토그램 그려보기

numbers = [1,2,6,8,4,3,2,1,9,5,4,9,7,2,1,3,5,4,8,9,7,2,3]
counter = {}
for number in numbers:
    if number not in counter:
        counter[number] = ""
    counter[number] += "ㅁ"
for key in sorted(counter.keys()):
    print(f"{key} : {counter[key]}")

# 확인문제 4 / 난이도 있는 반복문-조건문 활용 문제..
character = {
    "name" : "기사",
    "level" : 12,
    "items" : {
        "sword" : "불꽃의 검",
        "armor" : "풀플레이트"
    },
    "skill" : ["베기", "세게 베기", "아주 세게 베기"]
}
for key in character:
    if type(character[key]) is dict:
        for 키 in character[key]:
            print(f"{키} : {character[key][키]}")
    elif type(character[key]) is list:
        for 요소 in character[key]:
            print(f"skill : {요소}")
    else:
        print(f"{key} : {character[key]}")

# RANGE 이해하기
a = range(0, 5)
print(a)
print(list(range(5)))
a= list(range(5))
print(a)

# FOR과 RANGE
for i in range(5):
    print(str(i) + "=반복 변수")
print()
for i in range(5,10):
    print(str(i) + "=반복 변수")
print()
for i in range(0,10,3):
    print(str(i) + "=반복 변수")
print()
array = [273,32,103,57,52]
for element in array:
    print(element)
# 몇번째 작업을 수행하고 있는가? / len 부분은 0,1,2,3,4 / array_a[]에서 요소가 꺼내짐
array_a = [273,32,103,57,52]
for i in range(len(array_a)):
    print(f"{i}번째 반복 : {array_a[i]}")

# FOR 역 반복문 / 0-1 을 -1로 써도 상관 없다. 강조의 표현 ex ) 10+1
for i in range(4, 0 - 1, -1):
    print(f"현재 반복 변수 : {i}")

# REVERSED()를 이용한 역반복문
for i in reversed(range(5)):
    print(f"현재 반복 변수 : {i}")

# 피라미드 예제는 보류.

# WHILE 반복문 알아보기
i = 0
while i < 10:
    print(f"{i}번째 반복입니다.")
    i += 1

list_test = [1,2,1,2]
value = 2
while value in list_test:
    list_test.remove(value)
print(list_test)

import time
print(time.time())
number = 0
target_tick = time.time() + 5
while time.time() < target_tick:
    number += 1
print(f"5초 동안 {number}번 반복했습니다.")

# BREAK / CONTINUE 키워드
i = 0
while True:
    print(f"{i}번째 반복문입니다.")
    i = i + 1
    input_text = input("> 종료하시겠습니까? {y/n} : ")
    if input_text in ["y", "Y"]:
        print("반복을 종료합니다.")
        break

# CONTINUE 키워드 알아보기
numbers = [5, 15, 6, 20, 7, 25]
for number in numbers:
    if number < 0:
        continue
    print(number)

# 확인문제 2
key_list = ["name", "hp", "mp", "level"]
value_list = ["기사", 200, 30, 5]
character = {}
for i in range(0,4):
    character[key_list[i]] = value_list[i]
print(character)

# 확인문제 3
limit = 10000
i = 1
sum_value = 0
while sum_value <= limit:
    sum_value += i
    i += 1

print(f"{i-1}를 더할 때 {limit}을 넘으며 그 때의 값은 {sum_value}입니다.")

# 최대값 구하기 예제와 코드(고정적)
a = [27, 53, 103, 273, 32]
now_max = a[0]
for i in a:
    if now_max < i:
        now_max = i
print(now_max)

numbers = [103,52,273, 32, 77]
print(min(numbers))
print(max(numbers))
print(sum(numbers))

# ENUMERATE() 이해하기

exlist = ["요소A", "요소B", "요소C"]
i = 0
for item in exlist:
    print(f"{i}번째 요소는 {item}입니다.")
    i += 1

exlist = ["요소A", "요소B", "요소C"]
for i in range(len(exlist)):
    print(f"{i}번째 요소는 {exlist[i]}입니다.")

exlist = ["요소A", "요소B", "요소C"]
print(list(enumerate(exlist)))
print()

# ENUMERATE() 일반적으로 활용하기
for i, value in enumerate(exlist):
    print(f"{i}번째 요소는 {value}입니다.")

exdic = {
    "keyA" : "ValA",
    "KeyB" : "ValB",
    "KeyC" : "ValC",
}
# .itmes() 함수 활용해보기
print(exdic.items())
# FOR 반복문과 ITEMS() 함수 조합하기 / 딕셔너러를 언패킹하는 표준적인 방법
for key, element in exdic.items():
    print(f"exdic[{key}] = {element}")

# 리스트 안에 FOR문 대입해보기
array = []
for i in range(0,20,2):
    array.append(i*i)
print(array)

array = [i * i for i in range(0, 20, 2)]
print(array)

# IF문도 대입해보기
array = ["사과", "자두", "초콜릿", "바나나", "체리"]
output = [fruit for fruit in array if fruit != "초콜릿"]
print(output)

# 함수 알아보기
def print_3_times():
    print("안녕하세요")
    print("안녕하세요")
    print("안녕하세요")
print_3_times()
print()
def print_n_times(value,n):
    for i in range(n):
        print(value)
print_n_times("안녕하세요",5)

# 가변 매개변수 알아보기
def print_n_times(n,*values):
    for i in range(n):
        for value in values:
            print(value)
        print()
print_n_times(3,"사과","오렌지","포도")

# 기본 매개변수 알아보기
def print_n_times(value, n=2):
    for i in range(n):
        print(value)
print_n_times("안녕하세요")

# 키워드 매개변서 알아보기 -> 가변 매개변수와 기본 매개변수를 동시에 쓸 수 있는 방법 : 키워드 매개변수

def print_n_times(*values, n=2):
    for i in range(n):
        for value in values:
            print(value)
        print()
print_n_times("사과", "딸기", "포도", n=3)

# 리턴 RETRUN 알아보기
def sum_all(start,end):
    output = 0
    for i in range(start, end+1):
        output += i
    return output
print(sum_all(0,100))
print(sum_all(5,10))

# 확인문제 2
def mul(*values):
    output = 1
    for value in values:
        output *= value
    return output
print(mul(5,7,9,10))

# 재귀함수 알아보기 - 팩토리얼
def factorial(n):
    output = 1
    for i in range(1,n+1):
        output *= i
    return output
print("1! : ", factorial(1))
print("2! : ", factorial(2))
print("3! : ", factorial(3))
print("4! : ", factorial(4))
print("5! : ", factorial(5))

def factorial(n):
    if n == 0:
        return 1
    else:
        return n * factorial(n-1)
print("1! : ", factorial(1))
print("2! : ", factorial(2))
print("3! : ", factorial(3))
print("4! : ", factorial(4))
print("5! : ", factorial(5))

# 메모화, 재귀함수의 속도 문제 해결방법
dictionary = {
    1 : 1,
    2 : 1
}
def fibonacci(n):
    if n in dictionary:
        return dictionary[n]
    else:
        output = fibonacci(n-1) + fibonacci(n-2)
        dictionary[n] = output
        return output
print(fibonacci(50))

# 리스트 평탄화 나중에 다시 이해해보기

# 튜플 알아보기(TUPLE)
tuple_test = (10,20,30)
print(tuple_test[0])
print(tuple_test[1])
print(tuple_test[2])
print(type(tuple_test))

# 튜플의 괄호 생략
tuple_test = 10,20,30,40
print(tuple_test)
print(type(tuple_test))
print()
a,b,c = 10, 20, 30
print(a)
print(b)
print(c)
print(type(a))
print()

# 람다와 콜백함수
def call_10_times(func):
    for i in range(10):
        func()
def print_hello():
    print("안녕하세요")
call_10_times(print_hello)

# FILTER()함수 / MAP()함수 알아보기
def power(item):
    return item * item
def under_3(item):
    return item < 3
list_input_a = [1,2,3,4,5]

output_a = map(power, list_input_a)
print(output_a)
print(list(output_a))
print()
output_b = filter(under_3, list_input_a)
print(output_b) # 메모리 주소값이 나온다.
print(list(output_b)) # 리스트화 한 후 실제 결과물이 나온다.

# 람다 이해하기, 함수 간단하게 쓰는 방법
# def 대신 lanbda 사용하기
power = lambda x: x * x
under_3 = lambda x : x < 3
list_input_a = [1,2,3,4,5]

output_a = map(power, list_input_a)
print(output_a)
print(list(output_a))
output_b = filter(under_3, list_input_a)
print(output_b)
print(list(output_b))

# 인라인 람다
list_input_a = [1,2,3,4,5]
output_a = map(lambda x : x * x, list_input_a)
print(output_a)
print(list(output_a))
print()
output_b = filter(lambda x : x < 3, list_input_a)
print(output_b)
print(list(output_b))
print()

# 파일처리 알아보기 : 파일열고닫기 / WITH키워드 / 한줄씩읽기
file = open("basic.txt", "w")
file.write("Hello Python Programming...!")
file.close()

with open("basic.txt", "w") as file:
    file.write("Hello Python Programming...!")

with open("basic.txt", "r") as file:
    contents = file.read()
print(contents)

# 파일 생성 / WITH 활용

import random
hanguls = list("가나다라마바사아자차카타파하")
with open("info.txt", "w") as file:
    for i in range(1000):
        name = random.choice(hanguls) + random.choice(hanguls)
        weight = random.randrange(40, 100)
        height = random.randrange(140, 200)
        file.write("{}, {}, {}\n".format(name, weight, height))

with open("info.txt", "r") as file:
    for line in file:
        (name, weight, height) = line.strip().split(",")
        if (not name) or (not weight) or (not height):
            continue
        bmi = int(weight) / ((int(height) / 100) ** 2)
        result = ""
        if 25 <= bmi:
            result = "과체중"
        elif 18.5 <= bmi:
            result = "정상 체중"
        else:
            result = "저체중"
        print('\n'.join([
            "이름:{}",
            "몸무게:{}",
            "키:{}",
            "BMI:{}"
            "결과:{}"
            ]).format(name,weight,height,bmi,result))
        print()

# 예외처리 알아보기 / 구문오류 & 예외처리
user_input_a = input("정수입력 > ")
if user_input_a.isdigit():
    number_input_a = int(user_input_a)
    print("원의 반지름 : ", number_input_a)
    print("원의 둘레 : ", 2 * 3.14 * number_input_a)
    print("원의 넓이 :", 3.14 * number_input_a * number_input_a)
else:
    print("정수를 입력하지 않았습니다.")

# TRY EXCEPT 구문
try:
    number_input = int(input("정수입력 > "))
    print("반지름", number_input)
    print("둘레", 2 * 3.14 * number_input)
    print("넓이", 3.14 * number_input * number_input)
except:
    print("오류가 발생했습니다.")

list_input = ["52", "273", "32", "스파이", "103"]
list_number = []
for item in list_input:
    try:
        float(item)
        list_number.append(item)
    except:
        pass
print(f"{list_input} 내부 숫자만 가지고 온다면 {list_number}")

# TRY EXCEPT ELSE 구문
try:
    number_input = int(input("정수입력 > "))
except:
    print("오류가 발생했습니다.")
else:
    print("반지름", number_input)
    print("둘레", 2 * 3.14 * number_input)
    print("넓이", 3.14 * number_input * number_input)

# FINALLY 구문 이해하기
try:
    number_input = int(input("정수 입력 > "))
    print("반지름", number_input)
    print("둘레", 2 * 3.14 * number_input)
    print("넓이", 3.14 * number_input * number_input)
except:
    print("정수를 입력하지 않았습니다.")
else:
    print("예외가 발생하지 않았습니다.")
finally:
    print("프로그램은 종료되었습니다.")

# 파일 닫혔는지 확인하기 : CLOSED
try:
    file = open("info.txt", "w")
    file.close()
except:
    print("오류가 발생했습니다.")
print("# 파일 닫혔는지 확인하기")
print("file.closed : ", file.closed)

# TRY 구문 내에서 RETURN 사용해보기
def test():
    print("test() 함수의 첫 줄입니다.")
    try:
        print("try 구문이 실행되었습니다.")
        return
        print("try구문의 return키워드 뒤 입니다.")
    except:
        print("except 구문이 실행되었습니다.")
    else:
        print("else구문이 실행되었습니다.")
    finally:
        print("finally구문이 실행되었습니다.")
    print("test()함수의 마지막 줄 입니다.")
test()

# finally 키워드 활용
def write_text_file(filename, text):
    try:
        file = open(filename, "w")
        return
        file.write(text)
    except:
        print("오류가 발생했습니다.")
    finally:
        file.close()
write_text_file ("text.txt", "안녕하세요!")

except Exception as exception:
    print("type(exception) : ", type(exception))
    print("exception:", exception)

# ValueError / IndexError
list_number = [52, 273, 32, 72, 100]
try:
    number_input = int(input("정수 입력 > "))
    print(f"{number_input}번째 요소 : {list_number[number_input]}")
except ValueError:
    print("정수를 입력해 주세요!")
except IndexError:
    print("리스트의 인덱스를 벗어났어요!")

# 모든 예외 잡기 / 예외 발생시키기
list_number = [52, 273, 32, 72, 100]
try:
    number_input = int(input("정수 입력 >"))
    print(f"{number_input}번째 요소 : {list_number[number_input]}")
    예외.발생시키기()
except ValueError as exception:
    print("정수 입력 에러가 발생했습니다.")
    print(type(exception), exception)
except IndexError as exception:
    print("인덱스 에러가 발생했습니다.")
    print(type(exception), exception)
except Exception as exception:
    print("파악하지 못한 에러가 발생했습니다.")
    print(type(exception), exception)

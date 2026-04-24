import itertools
import webbrowser
operation = """
 Список операций
Отрицание: ~A или !A
Конъюнкция: A & B  или  A * B
Дизъюнкция: A | B или A + B
 XOR/сложение по|2|:A ^ B
Импликация: A -> B
Эквиваленция:A <-> B
       """
print('*'*40)
print(operation)

expression = input("Введите логическое выражение:")
print('*'*40)

f = expression.replace('->', 'not or').replace('<->', '==').replace('^', '!=')
f = f.replace('&', ' and ').replace('|', ' or ').replace('!', ' not ')
f = f.replace('+', ' or ').replace('*', ' and ')

temp = expression.replace('(', ' ').replace(')', ' ').replace('->', ' ').replace('<->', ' ')
temp = temp.replace('&', ' ').replace('|', ' ').replace('!', ' ').replace('^', ' ')
temp = temp.replace('+', ' ').replace('*', ' ')

all_variables = temp.split()
variables = []
for word in all_variables:
    if word not in ['and', 'or', 'not'] and word not in variables:
        variables.append(word)

variables.sort()
n = len(variables)

if n == 0:
    print("В введенном выражениии нет переменных")
else:
    for var in variables:
        print(var, end=" | ")
    print("L")
    print("<>" * (n * 2))

    try:
        combinations = list(itertools.product([0, 1], repeat=n))
        for combo in combinations:
            context = {}
            for i in range(n):
                context[variables[i]] = combo[i]
            result = eval(f, {"__builtins__": {}}, context)
            for val in combo:
                print(val, end=" | ")
            print(int(result))
    except:
        print("\nМолаг Бал вамт не доволен логическое выражение введено неверно")
print('*'*40)
print('THATS THAT') #MFDoom-THAT's THAT
webbrowser.open('https://youtu.be/Q_mSiKhXqaM?si=vy0pIJwqeQhH3B_E')

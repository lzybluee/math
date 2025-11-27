import random


def get_expression(numbers, signs, unknown=False, equation=True):
    if equation:
        index = random.randint(0, len(numbers) - 2) if unknown else -1
        answer = numbers[index]
        numbers[index] = '（  ）'
    else:
        answer = numbers[-1]
        numbers[:] = numbers[:-1]
        signs[:] = signs[:-1]

    exp = ''
    for i, num in enumerate(numbers):
        if i < len(signs):
            exp += f'{num} {signs[i]} '
        else:
            exp += num

    return exp, int(answer)


def gen_basic_number(zero):
    numbers = list(range(11)) if zero else list(range(1, 11))
    weights = [i + 1 for i in numbers]
    return random.choices(numbers, weights=weights)[0]


def check_result(result):
    if result < 0 or result > 10:
        return False
    elif result == 0:
        return random.randint(0, 2) == 0
    return True


def gen_expression_tokens(n, zero=True):
    while True:
        numbers = []
        signs = []

        result = gen_basic_number(zero)
        numbers.append(str(result))

        flag = True
        for _ in range(n - 1):
            signs.append(random.choice(['+', '-']))
            numbers.append(str(gen_basic_number(zero)))
            result = eval(f'{result}{signs[-1]}{numbers[-1]}')
            if not check_result(result):
                flag = False
                break

        if flag:
            numbers.append(str(result))
            signs.append('=')
            return numbers, signs
        else:
            continue


def gen_equation(answers, n, unknown):
    exp, answer = get_expression(*gen_expression_tokens(n), unknown)
    answers.append(f'{answer}, ')
    return exp


def gen_inequality(answers, n):
    exp_l, answer_l = get_expression(*gen_expression_tokens(n), equation=False)
    exp_r, answer_r = get_expression(*gen_expression_tokens(n), equation=False)
    if answer_l > answer_r:
        answers.append('＞,')
    elif answer_l < answer_r:
        answers.append('＜,')
    else:
        answers.append('＝,')
    return f'{exp_l} （  ） {exp_r}'


def gen_word_problem(answers, same=True):
    while True:
        numbers, signs = gen_expression_tokens(3, False)
        if same == (signs[0] == signs[1]):
            break

    problem = f'河里有{numbers[0]}只鸭，先游{'来' if signs[0] == '+' else '走'}了{numbers[1]}只，又游{'来' if signs[1] == '+' else '走'}了{numbers[2]}只。\n'

    if signs[0] == signs[1]:
        if signs[0] == '+':
            problem += '''一共游来了多少只鸭？
算式：______________________________（只）  答：一共游来了（  ）只鸭\n'''
        else:
            problem += '''一共游走了多少只鸭？
算式：______________________________（只）  答：一共游走了（  ）只鸭\n'''

        exp = f'{numbers[1]} + {numbers[2]}'
        answers.append(f'{exp} = {eval(exp)}, ')

    problem += '''现在河里有多少只鸭？
算式：______________________________（只）  答：现在河里有（  ）只鸭\n'''

    exp, answer = get_expression(numbers, signs, False, False)
    answers.append(f'{exp} = {answer}')

    return problem


def gen_test():
    answers = []

    print('计算：\n')
    for i in range(5):
        print(gen_equation(answers, 2, False))
    answers.append('\n')
    print()

    for i in range(5):
        print(gen_equation(answers, 3, False))
    answers.append('\n')
    print()

    for i in range(5):
        print(gen_equation(answers, 2, True))
    answers.append('\n')
    print()

    for i in range(5):
        print(gen_equation(answers, 3, True))
    answers.append('\n\n')

    print('填写＞、＜或＝：\n')
    for i in range(5):
        print(gen_inequality(answers, 2))
    answers.append('\n')
    print()

    for i in range(5):
        print(gen_inequality(answers, 3))
    answers.append('\n\n')

    print('应用题：\n')
    for i in range(2):
        print(gen_word_problem(answers))
        answers.append('\n')

    for i in range(2):
        print(gen_word_problem(answers, False))
        answers.append('\n')

    print('答案：')
    print(''.join(answers))


if __name__ == '__main__':
    gen_test()

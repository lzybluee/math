import random


class Test:
    def __init__(self):
        self.answers = []

    @staticmethod
    def get_expression(numbers, signs, unknown=False, equation=True):
        if equation:
            index = random.randint(0, len(numbers) - 2) if unknown else -1
            answer = numbers[index]
            numbers[index] = '(  )'
        else:
            answer = numbers.pop()
            del signs[-1]

        exp = ''
        for i, num in enumerate(numbers):
            if i < len(signs):
                exp += f'{num} {signs[i]} '
            else:
                exp += num

        return exp, int(answer)

    @staticmethod
    def gen_basic_number(zero):
        numbers = list(range(0 if zero else 1, 11))
        weights = [i + 1 for i in numbers]
        return random.choices(numbers, weights=weights)[0]

    @staticmethod
    def check_result(result):
        if result < 0 or result > 10:
            return False
        elif result == 0:
            return random.randint(0, 3) == 0
        return True

    @staticmethod
    def gen_expression_tokens(n, zero=True):
        while True:
            numbers = []
            signs = []

            result = Test.gen_basic_number(zero)
            numbers.append(str(result))

            passed = True
            for _ in range(n - 1):
                signs.append(random.choice(['+', '-']))
                numbers.append(str(Test.gen_basic_number(zero)))
                result = eval(f'{result}{signs[-1]}{numbers[-1]}')
                if not Test.check_result(result):
                    passed = False
                    break

            if passed:
                signs.append('=')
                numbers.append(str(result))
                return numbers, signs
            else:
                continue

    def gen_equation(self, n, unknown):
        exp, answer = self.get_expression(*self.gen_expression_tokens(n), unknown=unknown)
        self.answers.append(f'{answer}, ')
        return exp

    def gen_inequality(self, n):
        exp_l, answer_l = self.get_expression(*self.gen_expression_tokens(n), equation=False)
        exp_r, answer_r = self.get_expression(*self.gen_expression_tokens(n), equation=False)
        if answer_l > answer_r:
            self.answers.append('＞,')
        elif answer_l < answer_r:
            self.answers.append('＜,')
        else:
            self.answers.append('＝,')
        return f'{exp_l}  (  )  {exp_r}'

    def gen_word_problem(self, same=True):
        while True:
            numbers, signs = self.gen_expression_tokens(3, False)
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
            self.answers.append(f'{exp} = {eval(exp)}, ')

        problem += '''现在河里有多少只鸭？
    算式：______________________________（只）  答：现在河里有（  ）只鸭\n'''

        exp, answer = self.get_expression(numbers, signs, equation=False)
        self.answers.append(f'{exp} = {answer}')

        return problem

    def gen_test(self):
        seed = random.randint(10000000, 99999999)
        print(f'Seed {seed}\n')
        random.seed(seed)

        print('计算：\n')
        for i in range(5):
            print(self.gen_equation(2, False))
        self.answers.append('\n')
        print()

        for i in range(5):
            print(self.gen_equation(3, False))
        self.answers.append('\n')
        print()

        for i in range(5):
            print(self.gen_equation(2, True))
        self.answers.append('\n')
        print()

        for i in range(5):
            print(self.gen_equation(3, True))
        self.answers.append('\n\n')

        print('填写＞、＜或＝：\n')
        for i in range(5):
            print(self.gen_inequality(2))
        self.answers.append('\n')
        print()

        for i in range(5):
            print(self.gen_inequality(3))
        self.answers.append('\n\n')

        print('应用题：\n')
        for i in range(2):
            print(self.gen_word_problem())
            self.answers.append('\n')

        for i in range(2):
            print(self.gen_word_problem(False))
            self.answers.append('\n')

        print('答案：')
        print(''.join(self.answers))


if __name__ == '__main__':
    test = Test()
    test.gen_test()

def open_questions_file(filename):
    questions = []
    with open(filename, 'r', encoding='utf-8') as file:
        for line in file:
            line = line.strip()
            if not line:  
                continue
            if '|' not in line:
                print(f"Предупреждение: пропущена строка без '|': {line}")
                continue
           
            question, answer = line.split('|', 1)
            questions.append((question.strip(), answer.strip()))
    return questions

questions = open_questions_file('вопросы.txt')

if not questions:
    print("Нет вопросов для теста.")
else:
    score = 0
    for question, correct_answer in questions:
        user_answer = input(f"{question}\nВаш ответ: ")
        if user_answer.strip().lower() == correct_answer.lower():
            print("Верно!")
            score += 1
        else:
            print("Неверно")

   
    print(f"\nВаш результат: {score} из {len(questions)}")

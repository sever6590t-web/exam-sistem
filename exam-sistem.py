import json
import os

student_name = input("Ваше имя: ")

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
    print("Нет вопросов для теста. Результаты не сохраняются.")
else:
    score = 0
    for question, correct_answer in questions:
        user_answer = input(f"{question}\nВаш ответ: ")
        if user_answer.strip().lower() == correct_answer.lower():
            print("Верно!")
            score += 1
        else:
            print("Неверно")

    print(f"\n{student_name}, ваш результат: {score} из {len(questions)}")

    # Сохраняем результат в JSON
    results_file = "test_results.json"

    if os.path.exists(results_file):
        with open(results_file, "r", encoding="utf-8") as f:
            all_results = json.load(f)
    else:
        all_results = []

    all_results.append({"name": student_name, "score": score})

    with open(results_file, "w", encoding="utf-8") as f:
        json.dump(all_results, f, ensure_ascii=False, indent=4)

    print("Результат добавлен в список")

import json
import os
from datetime import datetime

student_name = input("Ваше имя: ")

start_time_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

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

    end_time_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    fmt = "%Y-%m-%d %H:%M:%S"
    start_dt = datetime.strptime(start_time_str, fmt)
    end_dt = datetime.strptime(end_time_str, fmt)
    test_time = int((end_dt - start_dt).total_seconds())

    minutes = test_time // 60
    seconds = test_time % 60

    print(f"\n{student_name}, ваш результат: {score} из {len(questions)}")
    print(f"Время прохождения теста: {minutes} мин {seconds} сек")

    results_file = "test_results.json"

    if os.path.exists(results_file):
        with open(results_file, "r", encoding="utf-8") as f:
            all_results = json.load(f)
    else:
        all_results = []

    result_entry = {
        "name": student_name,
        "score": score,
        "total_questions": len(questions),
        "start_at": start_time_str,
        "end_at": end_time_str,
        "test_time_seconds": test_time
    }

    all_results.append(result_entry)

    with open(results_file, "w", encoding="utf-8") as f:
        json.dump(all_results, f, ensure_ascii=False, indent=4)

    print("Результат добавлен в список")

   
    top_results = sorted(all_results, key=lambda x: x["score"], reverse=True)[:3]
    print("\nТоп-3 лучших результата:")
    for i, res in enumerate(top_results, 1):
        print(f"{i}. {res['name']}: {res['score']} из {res['total_questions']} "
              f"(время: {res['test_time_seconds']//60} мин)")

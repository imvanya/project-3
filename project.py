import os

def get_ects_grade(score):
    if score >= 90:
        return 'A'
    elif score >= 82:
        return 'B'
    elif score >= 74:
        return 'C'
    elif score >= 64:
        return 'D'
    elif score >= 60:
        return 'E'
    elif score >= 35:
        return 'FX'
    else:
        return 'F'

def load_grades(filename='grades.csv'):
    grades = []
    if os.path.exists(filename):
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                for line in f:
                    line = line.strip()
                    if line:
                        parts = line.split(';')
                        if len(parts) == 3:
                            discipline, date, score = parts
                            grades.append({
                                'discipline': discipline,
                                'date': date,
                                'score': int(score)
                            })
        except Exception as e:
            print(f"Помилка при читанні файлу: {e}")
    return grades

def save_grade(grade, filename='grades.csv'):
    try:
        with open(filename, 'a', encoding='utf-8') as f:
            f.write(f"{grade['discipline']};{grade['date']};{grade['score']}\n")
    except Exception as e:
        print(f"Помилка при збереженні: {e}")

def add_grade(grades):
    print("\n=== Додавання нової оцінки ===")
    discipline = input("Введіть назву дисципліни: ").strip()
    date = input("Введіть дату (наприклад, 2025-10-20): ").strip()
    
    while True:
        try:
            score = int(input("Введіть бал (0-100): "))
            if 0 <= score <= 100:
                break
            else:
                print("Бал має бути від 0 до 100!")
        except ValueError:
            print("Будь ласка, введіть число!")
    
    grade = {
        'discipline': discipline,
        'date': date,
        'score': score
    }
    
    grades.append(grade)
    save_grade(grade)
    print(f"✓ Оцінку додано: {discipline} — {date} — {score} — {get_ects_grade(score)}")

def view_all_grades(grades):
    if not grades:
        print("\nНемає жодної оцінки.")
        return
    
    print("\n=== Всі оцінки ===")
    for g in grades:
        ects = get_ects_grade(g['score'])
        print(f"{g['discipline']} — {g['date']} — {g['score']} — {ects}")

def view_average_by_discipline(grades):
    if not grades:
        print("\nНемає жодної оцінки.")
        return
    
    discipline = input("\nВведіть назву дисципліни: ").strip()
    
    discipline_grades = [g['score'] for g in grades if g['discipline'].lower() == discipline.lower()]
    
    if not discipline_grades:
        print(f"Оцінок з дисципліни '{discipline}' не знайдено.")
        return
    
    avg = sum(discipline_grades) / len(discipline_grades)
    ects = get_ects_grade(round(avg))
    print(f"\nСередній бал з '{discipline}': {avg:.2f} ({ects})")

def view_overall_average(grades):
    if not grades:
        print("\nНемає жодної оцінки.")
        return
    
    avg = sum(g['score'] for g in grades) / len(grades)
    ects = get_ects_grade(round(avg))
    print(f"\nЗагальний середній бал: {avg:.2f} ({ects})")

def main():
    print("=" * 50)
    print("   ЖУРНАЛ ОЦІНОК З ПЕРЕРАХУНКОМ У ECTS")
    print("=" * 50)
    
    grades = load_grades()
    print(f"Завантажено оцінок: {len(grades)}")
    
    while True:
        print("\n" + "=" * 50)
        print("МЕНЮ:")
        print("1. Додати нову оцінку")
        print("2. Переглянути всі оцінки")
        print("3. Середній бал по дисципліні")
        print("4. Загальний середній бал")
        print("5. Вийти")
        print("=" * 50)
        
        choice = input("Виберіть опцію (1-5): ").strip()
        
        if choice == '1':
            add_grade(grades)
        elif choice == '2':
            view_all_grades(grades)
        elif choice == '3':
            view_average_by_discipline(grades)
        elif choice == '4':
            view_overall_average(grades)
        elif choice == '5':
            print("\nДо побачення!")
            break
        else:
            print("\nПомилка. Спробуйте ще раз.")


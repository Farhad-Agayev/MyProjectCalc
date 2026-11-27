students = []
grades = []

def add_student(students, grades,name,grade):
    if name in students:
        raise ValueError("takogo studenta net")



    if not 0<= grade <=100:
        raise ValueError("ocenka doljna bit bolwe 100")

    students.append(name)
    grades.append(grade)



def show_students(students,grades):
    for i in range(len(students)):
        print((students[i],  grades[i]))



def find_student(students, grades,  name):
    if name not in students:
        raise ValueError("student ne nayden!!")

    index = students.index(name)
    print(name,  grades[index])



def update_grade(students, grades, name,new_grade):
    if name not in students:
        raise ValueError("student nenaydet!!!!")

    if not 0 <= new_grade <= 100:
        raise ValueError("ocenka doljan bit viwe 0 do 100")


    index = students.index(name)
    grades[index] = new_grade




def delete_student(students,grades,name):
    if name not in students:
        raise ValueError("student nenaydet!!!!")
    index = students.index(name)

    students.pop(index)
    grades.pop(index)


def average_grade(grades):
    if len(grades) == 0:
        return("net ocenok")

    average = sum(grades) / len(grades)
    print("Средний балл:", average)


def best_student(students, grades):
    if len(grades) == 0:
        print("net takix studentov")
        return

    max_grade = max(grades)
    index = grades.index(max_grade)

    print("best:", students[index])
    print("ocenka:", max_grade)


def passed_students(students,grades):
    for i in range(len(students)):
        if grades[i] >= 50:
            print(students[i] ,grades[i])


while True:
    print("1. Добавить студента \n2. Показать всех студентов \n3. Найти студента \n4. Изменить оценку \n5. Удалить студента"
          "\n6. Средний балл \n0. Выход")

    choice = input("Выберите число: ")


    if choice == "1":
        name = input("imya studenta: ")
        try:
            grade = int(input("ocenkka: "))
            add_student(students, grades, name, grade)
            print("student dobavlen!")
        except ValueError as error:
            print("error:", error)

    elif choice == "2":
        show_students(students, grades)

    elif choice == "3":
        name = input("imay dlya poiska: ")
        try:
            find_student(students, grades, name)
        except ValueError as error:
            print("error:", error)

    elif choice == "4":
        name = input("imya studenta: ")
        try:
            new_grade = int(input("novaya ocenka: "))
            update_grade(students, grades, name, new_grade)
            print("ocenka uspewno izmenena!!!!")
        except ValueError as error:
            print("error:", error)

    elif choice == "5":
        name = input("imya dlya udaleniya: ")
        try:
            delete_student(students, grades, name)
            print("student uspewno udalen!")
        except ValueError as error:
            print("error:", error)

    elif choice == "6":
        average_grade(grades)

    elif choice == "0":
        print("porgramma zakrivayetsa!")
        break

    else:
        print("neverniy punkt")





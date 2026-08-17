

class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def _average_grade(self):
        if  self.grades:
            sum_grades = sum([sum(grades) for grades in self.grades.values()])
            total_grades = sum([len(grades) for grades in self.grades.values()])
            return sum_grades / total_grades
        else:
            return 0

    def add_course(self, course_name):
        self.finished_courses.append(course_name)
    
    def rate_lecture(self, lecturer, course, grade):
        if isinstance(lecturer, Lecturer) and course in lecturer.courses_attached and course in self.courses_in_progress:
            if course in lecturer.grades:
                lecturer.grades[course] += [grade]
            else:
                lecturer.grades[course] = [grade]
        else:
            return "Ошибка"
        
    def __str__(self):
        return f'-------------------\nИмя: {self.name}\nФамилия: {self.surname}\nСредняя оценка за лекции: {self._average_grade()}\n\
Курсы в процессе изучения: {', '.join(self.courses_in_progress)}\nЗавершенные курсы: {', '.join(self.finished_courses)}\n-------------------'

    def __eq__(self, other):
        return  self._average_grade() == other._average_grade()
    
    def __lt__(self, other):
        return self._average_grade() < other._average_grade()
    
    def __le__(self, other):
        return self._average_grade() <= other._average_grade()
    
    def __gt__(self, other):
        return self._average_grade() > other._average_grade()
    
    def __ge__(self, other):
        return self._average_grade() >= other._average_grade()
    
    def __ne__(self, other):
        return self._average_grade() != other._average_grade()
    

class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []
        

class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}

    def _average_grade(self):
        if  self.grades:
            sum_grades = sum([sum(grades) for grades in self.grades.values()])
            total_grades = sum([len(grades) for grades in self.grades.values()])
            return sum_grades / total_grades
        else:
            return 0
    
    def __str__(self):
        return f'-------------------\nИмя: {self.name}\nФамилия: {self.surname}\nСредняя оценка за лекции: {self._average_grade()}\n-------------------'
    
    def __eq__(self, other):
        return  self._average_grade() == other._average_grade()
    
    def __lt__(self, other):
        return self._average_grade() < other._average_grade()
    
    def __le__(self, other):
        return self._average_grade() <= other._average_grade()
    
    def __gt__(self, other):
        return self._average_grade() > other._average_grade()
    
    def __ge__(self, other):
        return self._average_grade() >= other._average_grade()
    
    def __ne__(self, other):
        return self._average_grade() != other._average_grade()
    

class Reviewer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)

    def __str__(self):
        return f'-------------------\nИмя: {self.name}\nФамилия: {self.surname}\n-------------------'
        
    def rate_hw(self, student, course, grade):
        if isinstance(student, Student) and course in self.courses_attached and course in student.courses_in_progress:
            if course in student.grades:
                student.grades[course] += [grade]
            else:
                student.grades[course] = [grade]
        else:
            return "Ошибка"
        


def Average_hw_grade(students, course_name):
    sum_grades = 0
    total_grades = 0
    for student in students:
        if course_name in student.courses_in_progress and course_name in student.grades:
            sum_grades += sum(student.grades[course_name])
            total_grades += len(student.grades[course_name])
        else:
            "Ошибка"
    if total_grades == 0:
        return f'На курсе {course_name} нет оценок за дз'
    else:
        return f'Средняя оценка дз курса по {course_name}: {sum_grades / total_grades}'
    
def Average_lecture_grade(lecturers, course_name):
    sum_grades = 0
    total_grades = 0
    for lector in lecturers:
        if course_name in lector.courses_attached and course_name in lector.grades:
            sum_grades += sum(lector.grades[course_name])
            total_grades += len(lector.grades[course_name])
        else:
            "Ошибка"
    if total_grades == 0:
        return f'На курсе {course_name} нет оценок за лекции'
    else:
        return f'Средняя оценка лекций курса по {course_name}: {sum_grades / total_grades}'


student1 = Student('Vasya', 'Pupkin', 'male')
student2 = Student('Anna', 'Armani', 'female')
lecturer1 = Lecturer('Victor', 'Pupkin')
lecturer2 = Lecturer('Roman', 'Vlasov')
reviewer1 = Reviewer('Pupa', 'VanDerSar')
reviewer2 = Reviewer('Lupa', 'VanDerSar')
print(student1)
print(student2)
print(lecturer1)
print(lecturer2)
print(reviewer1)
print(reviewer2)

student1.courses_in_progress = ['Java', 'C++']
student2.courses_in_progress = ['Python', 'C++']
lecturer1.courses_attached = ['Python', 'Java']
lecturer2.courses_attached = ['Python', 'C++']
reviewer1.courses_attached = ['Python', 'Java', 'C++']
reviewer2.courses_attached = ['Python']


student1.add_course('Python')
student2.add_course('Java')
print(student1.rate_lecture(lecturer1,'Python', 10))
print(student2.rate_lecture(lecturer1,'Python', 10))
print(student1.rate_lecture(lecturer2,'C++', 2))
print(student2.rate_lecture(lecturer2,'C++', 10))
print(reviewer1.rate_hw(student1, 'Java', 10))
print(reviewer2.rate_hw(student1, 'Python', 9))
print(reviewer1.rate_hw(student2, 'Python', 5))
print(reviewer1.rate_hw(student1, 'C++', 2))
print(reviewer1.rate_hw(student1, 'C++', 10))
print(reviewer1.rate_hw(student2, 'C++', 7))
print(student1 <= student2)
print(lecturer1 > lecturer2)


print(student1)
print(student2)
print(lecturer1)
print(lecturer2)
print(reviewer1)
print(reviewer2)

print(Average_hw_grade([student1, student2], 'C++'))

print(Average_lecture_grade([lecturer1, lecturer2], 'Python'))
print(Average_lecture_grade([lecturer1, lecturer2], 'C++'))
print(Average_lecture_grade([lecturer1, lecturer2], 'Java'))
import unittest
import tkinter as tk
import sys
sys.path.append(r"C:\Users\hamza\OneDrive\Pictures\Assignments B2\APA block 2\test.py")
from tkinter import ttk, filedialog
import csv
import threading  # Import threading module for multithreading


class myStudent:
    def __init__(self, moduleName, quiz, project, finalExam, practicalExam):
        self.moduleName = moduleName
        self.quiz = quiz
        self.project = project
        self.finalExam = finalExam
        self.practicalExam = practicalExam
      
    def calculate_Final_mark(self):
        return self.quizPercentage() + self.projectPercentage() + self.practicalPercentage() + self.finalExamPercentage()
        
    def quizPercentage(self):
        return self.quiz * 0.1
           
    def projectPercentage(self):
        return self.project * 0.2
    
    def practicalPercentage(self):
        return self.practicalExam * 0.2
    
    def finalExamPercentage(self):
        return self.finalExam * 0.5

class GUIResults:
    def __init__(self, window):
        self.window = window
        window.title("Grade Calculator ")
        window.config(bg="light blue")
        self.filePath = tk.StringVar()
        self.fileLabel = ttk.Label(window, text="CSV File : ")
        self.fileLabel.grid(row=0, column=0, padx=10, pady=10)
        self.fileEntry = ttk.Entry(window, textvariable=self.filePath)
        self.fileEntry.grid(row=0, column=1, padx=10, pady=10)
        
        self.loadButton = ttk.Button(window, text="Load CSV File", command=self.load_file)
        self.loadButton.grid(row=1, column=1, padx=10, pady=10)
        
        self.calculateButton = ttk.Button(window, text="Calculate Grades", command=self.calculate_grades)
        self.calculateButton.grid(row=2, column=1, padx=10, pady=10)
        
        self.output = tk.Text(window, height=20, width=50)
        self.output.grid(row=3, column=0, columnspan=3, padx=10, pady=10)
        
    def load_file(self):
        try:
            fileLocation = filedialog.askopenfilename(filetypes=[("CSV Files", "*.csv")])
            if fileLocation:
                self.filePath.set(fileLocation)
        except Exception as e:
            print(f"Error loading file: {str(e)}")
    
    def calculate_grades(self):
        fileLocation = self.filePath.get()
        try:
            read_student = read_student_data(fileLocation)
            if read_student:
                self.output.delete('1.0', tk.END)  # Clear previous content
                self.output.insert(tk.END, "Student Grade will be displayed in 3 seconds:\n")
                # This start a new thread to delay displaying the grades
                threading.Thread(target=self.multithreading, args=(read_student,)).start()
        except Exception as e:
            print(f"Error calculating grades: {str(e)}")
    
    def multithreading(self, students):
        import time
        time.sleep(3)  
        student_grades = calculate_grades(students)
        self.display_student_grades(student_grades)
    
    def display_student_grades(self, student_grades):
        for name, grade in student_grades.items():
            self.output.insert(tk.END, f"{name} : {grade:.2f}\n")

def read_student_data(fileLocation):
    students = []
    try:
        with open(fileLocation, 'r') as file:
            reader = csv.reader(file)
            next(reader) 
            for row in reader:
                moduleName, quiz, project, finalExam, practicalExam = row
                students.append(myStudent(moduleName, float(quiz), float(project), float(finalExam), float(practicalExam)))
        return students
    except Exception as e:
        print(f"Error opening/reading file: {str(e)}")

def calculate_grades(students):
    grades = {}
    for student in students:
        grades[student.moduleName] = student.calculate_Final_mark()
    return grades

def main():
    window = tk.Tk()
    gui= GUIResults(window)
    window.mainloop()

if __name__ == '__main__':
    main()

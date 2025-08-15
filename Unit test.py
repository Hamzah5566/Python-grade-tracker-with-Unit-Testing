import unittest
import sys
sys.path.append(r"C:\Users\hamza\OneDrive\Pictures\Assignments B2\APA block 2")
import Spydercodeassignmentblock2 as Assign
class Test(unittest.TestCase):
    def test_quizPercentage(self):
            self.student = Assign.myStudent.quizPercentage(self)
            self.assertEqual(self.student,8.5 )
            
    def test_projectPercentage(self):
         self.student=Assign.myStudent.projectPercentage(self)
         self.assertEqual(self.student,18)
  
                    
    def test_practicalExam(self):
        self.student=Assign.myStudent.practicalPercentage(self)
        self.assertEqual(self.student,16.4)
        
    def test_finalExam(self):
           self.student=Assign.myStudent.finalExamPercentage(self)
           self.assertEqual(self.student,39)    


if __name__=="__main__":
    unittest.main()

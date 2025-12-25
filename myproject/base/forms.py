from django import forms
from.models import Student_management,Grade

class StudentForm(forms.ModelForm):
    class Meta:
        model=Student_management
        fields=['name','rollno','course','student_grade','image','video']

class GradeForm(forms.ModelForm):
    class Meta:
        model=Grade
        fields=['category']

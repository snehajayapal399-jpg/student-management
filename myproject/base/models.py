from django.db import models

# Create your models here.
class Grade(models.Model):
    category = models.CharField(max_length=100)

    def __str__(self):
        return self.category
    

class Student_management(models.Model):
    name=models.CharField(max_length=100)
    rollno=models.CharField(max_length=100)
    course=models.CharField(max_length=100)
    student_grade= models.ForeignKey(Grade,on_delete=models.CASCADE)
    image = models.ImageField(upload_to='article_images',null=True,blank=True)
    video = models.FileField(upload_to='article_videos',null=True,blank = True)

    is_deleted = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
    


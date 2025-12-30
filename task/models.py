from django.db import models

# class User(models.Model):
#     username=models.CharField(max_length=100)
#     email=models.EmailField()
#     age=models.IntegerField()

#     def __str__(self):
#         return self.username
# 
#
class Blog(models.Model):
    title=models.CharField(max_length=100)
    description=models.CharField(max_length=100) 

    def __str__(self):
        return self.title



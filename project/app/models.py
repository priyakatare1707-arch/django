from django.db import models

# Create your models here.
class Department(models.Model):
    Dep_name = models.CharField(max_length=70,null=True,blank=True)
    Dep_desc = models.CharField(max_length=100, null=True, blank=True)
    Dep_head = models.CharField(max_length=70, null=True, blank=True)

    # def __str__(self):
    #     return self.Dep_name


class Employee(models.Model):
    Name = models.CharField(max_length=50,null=True, blank=True)
    Email = models.EmailField(null=True, blank=True)
    Contact = models.CharField(max_length=15,null=True, blank=True)
    Image = models.ImageField(upload_to='image',null=True, blank=True)
    Code = models.CharField(max_length=20,null=True)
    Dept = models.CharField(max_length=40, null=True, blank=True)

    # def __str__(self):
    #     return self.Name


class Query(models.Model):
    Name = models.CharField(max_length=50)
    Email = models.EmailField()
    Dept = models.CharField(max_length=40)
    Query = models.TextField()
    Status = models.CharField(max_length=20, default="pending")

    # def __str__(self):
    #     return self.Name
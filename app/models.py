from django.conf import settings
from django.db import models
from django.utils import timezone

class Shop_Detail(models.Model):
    company_name = models.CharField(max_length=30,unique=True)
    email = models.EmailField(max_length=30)
    phone_number = models.CharField(max_length=30)
    country = models.CharField(max_length=30)
    state = models.CharField(max_length=30)
    city = models.CharField(max_length=30)
    company_address = models.CharField(max_length=200)
    username = models.CharField(max_length=200,unique=True)
    password = models.CharField(max_length=200)
    image = models.FileField('Upload Image',upload_to='documents/',null=True)
    def __str__(self):
    	return self.company_name
class Public_Detail(models.Model):
    email = models.EmailField(max_length=30)
    phone_number = models.CharField(max_length=30)
    country = models.CharField(max_length=30)
    state = models.CharField(max_length=30)
    city = models.CharField(max_length=30)
    address = models.CharField(max_length=200)
    username = models.CharField(max_length=200,unique=True)
    password = models.CharField(max_length=200)
    image = models.FileField('Upload Image',upload_to='documents/',null=True)
    def __str__(self):
        return self.username
class Service_Detail(models.Model): 
    company_id = models.ForeignKey(Shop_Detail, on_delete=models.CASCADE,null=True)
    service_name = models.CharField(max_length=30)
    price = models.CharField(max_length=30)
    description = models.CharField(max_length=30)
    def __str__(self):
        return self.service_name
class Worker_Detail(models.Model):
    service_id =  models.ForeignKey(Service_Detail, on_delete=models.CASCADE,null=True)
    company_id = models.ForeignKey(Shop_Detail, on_delete=models.CASCADE,null=True)
    worker_name = models.CharField(max_length=30)
    email = models.EmailField(max_length=30)
    phone_number = models.CharField(max_length=30)
    permanent_address = models.CharField(max_length=200)
    username = models.CharField(max_length=200,unique=True)
    password = models.CharField(max_length=200)
    designation = models.CharField(max_length=200)
    doj = models.DateField(null=True)
    def __str__(self):
        return self.worker_name
class Send_query(models.Model):
    public_id =  models.ForeignKey(Public_Detail, on_delete=models.CASCADE,null=True)
    company_id = models.ForeignKey(Shop_Detail, on_delete=models.CASCADE,null=True)
    addr = models.CharField(max_length=1000)
    v_type = models.CharField(max_length=30)
    model_name = models.CharField(max_length=30)
    msg = models.CharField(max_length=200)
    date = models.DateField(default=timezone.now(),null=True) 
    def __str__(self):
        return self.public_id.username
class Allocate_Worker(models.Model):
    company_id = models.ForeignKey(Shop_Detail, on_delete=models.CASCADE,null=True)
    complain_id = models.ForeignKey(Send_query, on_delete=models.CASCADE,null=True)
    worker_id = models.ForeignKey(Worker_Detail, on_delete=models.CASCADE,null=True)
    status = models.CharField(max_length=30)
    msg = models.CharField(max_length=2000)
    payment = models.CharField(max_length=30)

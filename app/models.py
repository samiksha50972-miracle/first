from django.db import models
from django import forms
#from django.forms import Form

from django.core.validators import MaxLengthValidator

from django.forms import ValidationError

def check_for_a(value):
    if value.lower().startswith('a'):
        raise forms.ValidationError('starts with a')

# Create your models here.
from django.db import models

# Create your models here.
class Topic(models.Model):
    topic_name=models.CharField(primary_key=True,validators=[MaxLengthValidator(5),check_for_a])   


class Webpage(models.Model):
    topic_name=models.ForeignKey('Topic',on_delete=models.CASCADE) #foreign key
    name=models.CharField()
    url=models.URLField()
    email=models.EmailField()


class access_records(models.Model):
    name=models.ForeignKey('Webpage',on_delete=models.CASCADE)
    author=models.CharField()
    date=models.DateField()


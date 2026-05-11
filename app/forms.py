from django import forms
from app.models import *
from django.forms import Form

from django.core.validators import MaxLengthValidator,RegexValidator   #build-in method

def check_for_a(value):
    if value.lower().startswith('a'):
        raise forms.ValidationError('starts with a')
    

def check_for_len(value):
    if len(value)<5:
        raise forms.ValidationError('length less than 5')



class ContactForm(forms.Form):
    name=forms.CharField(validators=[check_for_a,check_for_len])
    email=forms.EmailField(validators=[check_for_a])
    age=forms.IntegerField()
    mobile=forms.CharField(max_length=10,validators=[RegexValidator('^[6-9][0-9]{9}$')])
    
class TopicForm(forms.Form):
    topicname=forms.CharField(validators=[MaxLengthValidator(5)])




    
class WebpageForm(forms.Form):
    topicname=forms.ModelChoiceField(queryset=Topic.objects.all())
    name=forms.CharField()
    email=forms.EmailField()
    url=forms.URLField()
    reEnterEmail=forms.EmailField()
    
    def clean(self):
        em=self.cleaned_data['email']
        rem=self.cleaned_data['reEnterEmail']
        if em!=rem:
            raise forms.ValidationError('Not matched') 
        





class AccessForm(forms.Form):
    name=forms.ModelChoiceField(queryset=Webpage.objects.all())
    author=forms.CharField()
    date=forms.DateField()



class TopicModelForm(forms.ModelForm):
    class Meta():
        model=Topic
        fields='__all__'



class WebpageModelForm(forms.ModelForm):
    class Meta():
        model=Webpage
        fields='__all__'
        #fields=['topic_name']
        #widgets={'topic_name':forms.RadioSelect}
        help_texts={'topic_name':'Select any topic'}
        labels={'name':'WebpageName'}
    reEnterEmail=forms.EmailField()
    
    def clean(self):
        em=self.cleaned_data['email']
        rem=self.cleaned_data['reEnterEmail']
        if em!=rem:
            raise forms.ValidationError('Not matched') 





class AccessModelForm(forms.ModelForm):
    class Meta():
        model=access_records
        fields='__all__'        
    

class ContactDetails(forms.Form):
    name=forms.CharField()
    age=forms.IntegerField()
    address=forms.CharField(widget=forms.Textarea())
    gender=forms.CharField(widget=forms.RadioSelect)
        

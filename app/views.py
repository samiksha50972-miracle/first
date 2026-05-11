from django.shortcuts import render
from app.forms import *
from django.http import HttpResponse
from app.models import *
# Create your views here.
def contact(request):
    ECDFO=ContactForm()
    d={'ECDFO':ECDFO}
    if request.method=='POST':
        CDFDO=ContactForm(request.POST)
        if CDFDO.is_valid():
            return HttpResponse(str(CDFDO.cleaned_data))
        else:
            return HttpResponse('Invalid data')
    return render(request,'contact.html',d)


def insert_topic(request):
    if request.method=='POST':
       TDFDO=TopicForm(request.POST)
       if TDFDO.is_valid():
            topicname=TDFDO.cleaned_data['topicname']
            TTO=Topic.objects.get_or_create(topic_name=topicname)
            if TTO[1]:
               return HttpResponse('created')
            return HttpResponse('present')
       return HttpResponse('Invalid')    
    ETDFO=TopicForm()
    d={'ETDFO':ETDFO}
    return render(request,'insert_topic.html',d)



def insert_webpage(request):
    if request.method=='POST':
        WDFDO=WebpageForm(request.POST)
        if WDFDO.is_valid():
            TO=WDFDO.cleaned_data['topicname']
            name=WDFDO.cleaned_data['name']
            email=WDFDO.cleaned_data['email']
            url=WDFDO.cleaned_data['url']
            TWO=Webpage.objects.get_or_create(topic_name=TO,name=name,email=email,url=url)
            if TWO[1]:
                return HttpResponse('created')
            return HttpResponse('present')
        return HttpResponse('Invalid')
    EWDFO=WebpageForm()
    d={'EWDFO':EWDFO}
    return render(request,"insert_webpage.html",d)

 

def insert_access(request):
    if request.method=='POST':
        ADFDO=AccessForm(request.POST)
        if ADFDO.is_valid():
            WO=ADFDO.cleaned_data['name']
            author=ADFDO.cleaned_data['author']
            date=ADFDO.cleaned_data['date']
            TAO=access_records.objects.get_or_create(name=WO,author=author,date=date)
            if TAO[1]:
                return HttpResponse('ACCESS OBJ CREATED')
            return HttpResponse('PRESENT')
        return HttpResponse('Invalid')
    EADFO=AccessForm()
    d={'EADFO':EADFO}
    return render(request,'insert_access.html',d)


def insert_topic_mf(request):
    if request.method=='POST':
        TMFDO=TopicModelForm(request.POST)
        if TMFDO.is_valid():
            TMFDO.save()
            return HttpResponse('created')
        else:
            return HttpResponse('invalid')
    ETMFO=TopicModelForm()
    D={'ETMFO': ETMFO}
    return render(request,'insert_topic_mf.html',D)


def insert_webpage_mf(request):
    if request.method=='POST':
        WMFDO=WebpageModelForm(request.POST)
        if WMFDO.is_valid():
            WMFDO.save()
            return HttpResponse('creted')
        else:
            return HttpResponse('invalid')
            
    EWMFO=WebpageModelForm()
    d={'EWMFO':EWMFO}
    return render(request,'insert_webpage_mf.html',d)


def insert_access_mf(request):
    if request.method=='POST':
        AMFDO=AccessModelForm(request.POST)
        if AMFDO.is_valid():
            AMFDO.save()
            return HttpResponse('creted')
        else:
            return HttpResponse('invalid')

    EAMFO=AccessModelForm()
    d={'EAMFO':EAMFO}
    return render(request,'insert_access_mf.html',d)


def ContactDetails(request):
    ECDFO=ContactDetails()
    d={'ECDFO':ECDFO}
    return render(request,"ContactDetails.html",d)
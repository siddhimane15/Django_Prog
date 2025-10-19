from django.core import paginator
from django.http import HttpResponse
from django.shortcuts import render,redirect
from .forms import UserForm
from service.models import Service
from news.models import News
from django.core.paginator import Paginator
def homePage(request):
    data={
        'title':'Home Page',
        'bdata':'Welcome to Wscubetech',
        'clist':['Python','Django','Flask','JavaScript','HTML','CSS'],
        'number':[10,20,30,40,50,60,70,80,90],
        'student_details':[
            {'name':'Siddhi ','age':24,'course':'Python'},
            {'name':'Shweta','age':25,'course':'Django'},
            {'name':'Aditi','age':26,'course':'Flask'},
            {'name':'Harsh','age':27,'course':'JavaScript'},
          
        ]

    }
    return render (request,"index.html",data)






def aboutUs(request):
    return HttpResponse("Welcome to Wscubetech")

def Course(request):
    return HttpResponse("Welcome to Wscubetech")

def courseDetails(request,courseid):
    return HttpResponse(courseid)


def userform(request):
    return render(request,"userform.html")


def marksheet(request):
    if request.method=='POST':
        s1=eval(request.POST.get('sub1'))
        s2=eval(request.POST.get('sub2'))
        s3=eval(request.POST.get('sub3'))
        s4=eval(request.POST.get('sub4'))
        s5=eval(request.POST.get('sub5'))
        t=s1+s2+s3+s4+s5
        p=t*100/500
        if p>=60:
            d="first div"
        elif p>=48:
            d="second div"
        elif p>=35:
            d="third div"

        else:
            d="fail"            
        data={
            'total':t,
            'percentage':p,
            'division':d
        }
        print(t)

    return render(request,"marksheet.html")



def saveevenodd(request):
    c=''
    if request.method=='POST':
        if request.POST.get('num1')=="":
            return render(request,"evenodd.html",{'error':True})
        
        n=eval(request.POST.get('num1'))
        if n%2==0:
            c="Even Number"
        else:
            c="Odd Number"  
    return render(request,"evenodd.html",{'c':c})
          



def calculator(request):
    c=""
    try:
        if request.methods=="POST":
            n1=eval(request.POST.get('num1'))
            n2=eval(request.POST.get('num2'))
            opr=request.POST.get('opr')
            if opr=="+":
                c=n1+n2
            elif opr=="-":
                c=n1-n2
            elif opr=="*":
                c=n1*n2
            elif opr=="/":
                c=n1/n2
    
    except:
        c="Invalid opr....."  
        print(c)
    return render(request,"calculator.html")





from django.shortcuts import render,redirect
from .forms import Login,Registration

''' 
def user (req):

    return render (req,"reg.html")
def user2 (req):

    return render (req,"index.html")
'''
'''
def users (req):
    user= "rihan"
    age = 12

    person_details = [{"name":"Rohan", "age": 24,"gender":"male" }, {"name":"siva", "age": 14,"gender":"male" } ,{"name":"karab", "age": 44,"gender":"male" }]
    
    return render (req,"app.html",context={"user_details":person_details,"user_name":user ,"user_age":age})
'''
'''
def home(req):

    return render(req,"home.html")

def about(req):

    return render(req,"about.html")
def redirect_fun(req):

    return redirect('home')
'''
def Log(req):
    if req.method == "POST":
        form = Login(req.POST)
        if form.is_valid():
            user_name = form.cleaned_data["user_name"]
            password =form.cleaned_data["password"]


            if user_name == "rohan" and password == "1234567":
                login_details = f"User_name:{user_name} Password:{password}"
                
                return render(req,"view.html",context={"login_details":login_details})
    else:

            form = Login()

    return render(req,"apps.html",context={"form":form})        







def demo(request): 
    if request.method == "POST":
        form = Registration(request.POST)
        if form.is_valid():
            name = form.cleaned_data["name"]
            age = form.cleaned_data["age"]
            gmail = form.cleaned_data["gmail"]
            password = form.cleaned_data["password"]
            gender = form.cleaned_data["gender"]
            address= form.cleaned_data["address"]

            user_details = f"Name:{name} Age:{age} Gmail:{gmail} Password:{password} Gender:{gender} Address:{address}"

            return render(request, "view.html", context={"user_details": user_details})
    else:
        form=Registration()
    return render(request, "reg1.html", context={"form": form})



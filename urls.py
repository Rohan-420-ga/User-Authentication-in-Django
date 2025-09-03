from django.urls import path
from . import views
'''
urlpatterns = [
    path("",views.user),
    path("user2",views.user2)
    
    

]

urlpatterns = [
    path("",views.users),
    
    
    

]
'''
'''
urlpatterns = [
    path("",views.home,name="home"),
    path("about",views.about,name="about"),
    path("redirect",views.redirect_fun,name="redirect")
]
'''
urlpatterns = [
    path("",views.Log,name="home"),
    path("registration", views.demo, name="reg")]

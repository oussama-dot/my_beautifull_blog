from django.shortcuts import render , redirect , get_object_or_404
from django.http import HttpResponse
from .models import Blog
from .forms import postForm
def posts(request ):
    blog_posts =  Blog.objects.all()
    context = {
        "blog_posts" : blog_posts ,
       
        
    }

    return HttpResponse(render(request , "form/home.html", context)
) 
def new_post(request):
    if request.method == "POST":
      form = postForm(request.POST)
      if form.is_valid :
          form.save()
        
    
    else : 
      form = postForm()
      
    context = {
        'form' : form
    }
    
    return HttpResponse(render(request, 'form/new_post.html', context) ) 
def details(request , id) :
    blog = Blog.objects.get(id = id)
    context = {
        "blog" : blog
    }
    return render(request, 'form/details.html' , context)

from django.shortcuts import get_object_or_404, redirect
from .models import Blog

def delete_post(request, id):
    if request.method == "POST":
        post = get_object_or_404(Blog, id=id)
        post.delete()
        return redirect("home")   # "home" must match the name in urls.py
    else:
        return HttpResponse("Invalid request")

from django.shortcuts import render
from django.http import HttpResponseRedirect
from django.urls import reverse
from .models import *
from .forms import commentform
from django.views.generic.edit import CreateView
from django.views.generic import ListView,DetailView
from django.views import View

class Home(ListView):
    model=Posts
    template_name="blog/home.html"
    context_object_name="last3post"
    def get_queryset(self):
        return self.model.objects.all().order_by("-date")[:3]

class ALL_Posts(ListView):
    model=Posts
    ordering=["-date"]
    template_name="blog/posts.html"
    context_object_name="all_posts"
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["readlaterlist"]=self.request.session.get("readpostlater")
        return context
    
    
class detailpost(DetailView):
    model=Posts
    template_name="blog/detailedpost.html"
    context_object_name="postdetail"
    
    def get_context_data(self, **kwargs):
        
        context= super().get_context_data(**kwargs)
        context["commentform"]=commentform()
        context["postcomment"]=self.object.usercomments.all()
        context["readlaterlist"]=self.request.session.get("readpostlater",[])

        return context
    
class addcomments(CreateView):
    model=comments
    form_class=commentform
    template_name = "blog/detailedpost.html"
    def form_valid(self, form):
        post=Posts.objects.get(slug=self.kwargs["slug"])
        form.instance.post=post
        return super().form_valid(form)
    
    def get_context_data(self, **kwargs):
        
        context= super().get_context_data(**kwargs)
        context["commentform"]=context["form"]
        context["postdetail"]=Posts.objects.get(slug=self.kwargs["slug"])
        return context
    
    def get_success_url(self):
        return reverse("detailed_post",args=[self.kwargs["slug"]])
    
class readlater(View):
    def post(self,req,slug):
        readlaterlist=req.session.get("readpostlater",[])
        if slug in readlaterlist:
            unreadpostid=readlaterlist.index(slug)
            del readlaterlist[unreadpostid]
        else:
            readlaterlist.append(slug)
        req.session["readpostlater"]=readlaterlist
        return HttpResponseRedirect("posts")
    
    def get(self,req,slug):
        readlaterlist=req.session.get("readpostlater",[])
        posts=Posts.objects.all()
        return render(req,"blog/posts.html",{"readlaterlist":readlaterlist,"all_posts":posts})
    

class readlaterlist(ListView):
      model=Posts
      template_name="blog/ReadLater.html"
      context_object_name="readlater_posts"
      
      def get_queryset(self):
        queryset=super().get_queryset()
        readlaterlist=self.request.session.get("readpostlater",[])
        queryset=queryset.filter(slug__in=readlaterlist)
        return queryset
      
      
      
        
    



    
    
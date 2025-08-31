from django.core.paginator import Paginator
from django.shortcuts import render
from django.views import View
from .models import *
import math
# Create your views here.
class IndexView(View):
    def get(self,request,num=1):
        num = int(num)
        #查询数据库中所有的帖子信息
        postList = Post.objects.all().order_by('-created')
        page_obj = Paginator(postList,1)
        #获取某一页数据
        page_post= page_obj.page(num)

        #获取每一页显示页码数列表[2....]
        begin = num- int(math.ceil(10.0/2))
        if begin<1:
            begin = 1
        end = begin + 9
        if end >page_obj.num_pages:
            end = page_obj.num_pages
        if end<10:
            begin = 1
        else:
            begin = end - 9
        page_list = range(begin,end+1)

        return render(request,'index.html',{'postList':page_post,'page_list':page_list})


class DetialView(View):
    def get(self,request,postid):
        postid = int(postid)

        post_obj = Post.objects.get(id=postid)
        return render(request,'detial.html',{'post_obj':post_obj})


def getPostByCid(request,categoryid):
    categoryid = int(categoryid)
    c_post = Post.objects.filter(category_id=categoryid)
    return render(request,'postlist.html',{'c_post':c_post})


def getPostBycreated(request,year=1,month=1):
    year = int(year)
    month = int(month)
    if year==1 and month==1:
        c_post = Post.objects.all()
    else:
        c_post = Post.objects.filter(created__year=year,created__month=month)

    return render(request,'postlist.html',{'c_post':c_post})
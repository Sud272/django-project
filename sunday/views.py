from django.http import HttpResponse
from django.http import JsonResponse    #means key value pair vuntay
from django.shortcuts import render

def about_page(request):
    return HttpResponse('Hello Anjali')

def shopping_page(request):
    data ={'city' : 'hyderabad'}         #idhi jason response dhi
    return JsonResponse(data)

#html page chestunna

def showing_html(request):                                         
    return render(request,'home.html')

def story_page(request):
    return render(request,'story.html')

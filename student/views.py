from django.http import HttpResponse
from django.shortcuts import render
import string

punc = string.punctuation
alphabets = list(string.ascii_letters)

def about_me(request):
    return HttpResponse("this page is about me")

def home(request):
    return HttpResponse("this is the home page")

def template(request):
    return render(request, 'first.html')

def removepunc(request):
    jtext = request.POST.get('text', 'nahi mila')
    check = request.POST.get('removepunc', 'off')
    check1 = request.POST.get('capitalize', 'off')
    check2 = request.POST.get('newlineremover', 'off')
    check3 = request.POST.get('spaceremover', 'off')
    check4 = request.POST.get('wordcounter', 'off')

    if jtext == 'nahi mila':
        return HttpResponse(jtext)

    purpose = "The Edited Text is"

    if check == 'on':
        analyzed_text = ""
        for i in jtext:
            if i not in punc:
                analyzed_text = analyzed_text + i
        jtext = analyzed_text

    if check1 == 'on':
        analyzed_text = ""
        for i in jtext:
            analyzed_text = analyzed_text + i.upper()
        jtext = analyzed_text

    if check2 == 'on':
        analyzed_text = ""
        for i in jtext:
            if i != '\n' and i != '\r':
                analyzed_text = analyzed_text + i
        jtext = analyzed_text

    if check3 == 'on':
        analyzed_text = ""
        for index, char in enumerate(jtext):
            if index == len(jtext)-1 or not (jtext[index] == " " and jtext[index+1] == " "):
                analyzed_text = analyzed_text + char
        jtext = analyzed_text

    if check4 == 'on':
        words = jtext.split()
        jtext = len(words)

    if check != 'on' and check1 != 'on' and check2 != 'on' and check3 != 'on' and check4 != 'on':
        return HttpResponse("Please select at least one operation")

    params = {'purpose': purpose, 'analyzed_text': jtext}
    return render(request, 'analyze.html', params)
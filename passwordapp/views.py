from django.shortcuts import render
from django.core.mail import send_mail
from django.http import HttpResponse
from dotenv import load_dotenv
import os

def emailfunc(request):
    load_dotenv()
    send_mail(
        'Test Email from タイトル',
        '本文。どうもこんにちは。ひかきんです。',
        os.getenv('EMAIL_HOST_USER'),
        ['hanibuchikouto003@gmail.com'],
        fail_silently=False)
    return HttpResponse('')
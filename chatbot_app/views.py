# from django.shortcuts import render

# Create your views here.
from django.shortcuts import render
from django.http import JsonResponse
from .nlp_chatbot import chatbot_response, greeting

def index(request):
    return render(request, 'chat.html')

def get_response(request):
    user_message = request.GET.get('message')

    if greeting(user_message) is not None:
        bot_reply = greeting(user_message)
    else:
        bot_reply = chatbot_response(user_message)

    return JsonResponse({'response': bot_reply})

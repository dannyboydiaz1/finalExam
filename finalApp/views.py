from django.shortcuts import render
from django.http import HttpResponse
import random

# Create your views here.
# def home(request):
#     return HttpResponse("Hello, world! This is the home page.")

def index(request):
    return render(request, 'index.html')

#create view function that renders index template and returns it to the browser
#initalize score to zero
def random(request):
    score = 0
    
    #generate a readom number to use as an index to retrieve a random question from the questions list
    random_index = random.randint(0, len(questions) - 1)    


    questions = [
    {"country": "France", "capital": "Paris"},
    {"country": "Canada", "capital": "Montreal"},
    {"country": "Brazil", "capital": "Brasilia"},
    {"country": "Monaco", "capital": "Monaco"},
    {"country": "Spain", "capital": "Madrid"},
    {"country": "Singapore", "capital": "Singapore"},
    {"country": "Japan", "capital": "Tokio"},
    {"country": "Israel", "capital": "Jerusalem"},
    {"country": "China", "capital": "Beijing"},
    {"country": "Australia", "capital": "Canberra"},
]
    #retrieve a random question from the python dictionary and display the country name and flag in the html template


    # random_index = random.randint(0, len(questions) - 1)
    country = questions[random_index]["country"]
    flag = questions[random_index]["capital"]


    #pass the selected question, score, and index to html template
    context = {
        "country": country,
        "flag": flag,
        "score": score,
        "index": random_index
    }
    return render(request, 'index.html', context)


def submission(request):
    #handle form submission and update score based on user input
    if request.method == "POST":
        user_answer = request.POST.get("answer")
        index = int(request.POST.get("index"))
        correct_answer = questions[index]["capital"]

        if user_answer.lower() == correct_answer.lower():
            score = 1
        else:
            score = 0

        context = {
            "score": score,
            "country": questions[index]["country"],
            "flag": questions[index]["capital"]
        }
        return render(request, 'index.html', context)

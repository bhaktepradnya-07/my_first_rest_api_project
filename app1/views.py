# from django.http import JsonResponse
from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response



# Create your views here.
@api_view(['GET'])
def get_all_data_view(request):
    # data={"message":"hello from api!"

    # }
    db=[
  {"roll": 1, "name": "Rahul Sharma", "marks": 85},
  {"roll": 2, "name": "Sneha Patil", "marks": 92},
  {"roll": 3, "name": "Amit Verma", "marks": 76},
  {"roll": 4, "name": "Priya Nair", "marks": 88},
  {"roll": 5, "name": "Rohan Mehta", "marks": 67},
  {"roll": 6, "name": "Anjali Deshmukh", "marks": 95},
  {"roll": 7, "name": "Vikram Singh", "marks": 73},
  {"roll": 8, "name": "Neha Kulkarni", "marks": 89},
  {"roll": 9, "name": "Sagar Joshi", "marks": 81},
  {"roll": 10, "name": "Kiran Pawar", "marks": 78},
  {"roll": 11, "name": "devesh Pawar", "marks": 88}

]

    return Response(db)
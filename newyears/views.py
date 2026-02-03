import datetime
from django.shortcuts import render

def index(request):
    now = datetime.datetime.now()
    return render(request, "newyears/index.html",
                  {
                      "newyear": now.month == 1 and now.day == 1
                  })

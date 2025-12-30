from django.shortcuts import render
from .models import Calculation

def calculator_view(request):
    result = ""
    expression = ""

    if request.method == "POST":
        expression = request.POST.get("expression", "")
        try:
            result = str(eval(expression))
            Calculation.objects.create(expression=expression, result=result)
        except:
            result = "Error"

    history = Calculation.objects.all().order_by('-created_at')[:10]

    return render(request, "app/calculator.html", {
        "result": result,
        "expression": expression,
        "history": history,
    })

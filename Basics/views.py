from django.shortcuts import render

# Create your views here.

def Sum(request):
    if request.method == "POST":
        number1 = int(request.POST.get("txt_num1"))
        number2 = int(request.POST.get("txt_num2"))
        result = number1 + number2
        return render(request,"Basics/Sum.html",{'result':result})
    else:
        return render(request,"Basics/Sum.html")


def largest(request):
    if request.method == "POST":
        number1 = int(request.POST.get("txt_num1"))
        number2 = int(request.POST.get("txt_num2"))
        number3 = int(request.POST.get("txt_num3"))
        if number1 > number2 and number1 > number3:
            largest = number1
        elif number2 > number1 and number2 >number3:
            largest = number2
        elif number3 >number1 and number3 > number2:
            largest = number3
        return render(request,"Basics/largest.html",{'abcd':largest})
    else:
        return render(request,"Basics/largest.html")       


def calculators(request):
    if request.method == "POST":
        number1 = int(request.POST.get("txt_num1"))
        number2 = int(request.POST.get("txt_num2"))
        button = request.POST.get("btn_submit")
        if button=='+':
            result = number1 + number2
        elif button=='-':
            result = number1 - number2
        elif button=='/':
            result = number1 / number2
        elif button=='*':
            result = number1 * number2
        return render(request,"Basics/calculators.html",{'result':result})
    else:
        return render(request,"Basics/calculators.html")

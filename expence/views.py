from django.shortcuts import render,redirect
from django.http import HttpResponse
from .models import Expence

# Create your views here.
def expence(request):
    data=Expence.objects.all()
    return render(request,"expence.html",{'data':data})
def expence_entry(request):
    if request.method=="POST":
        payee=request.POST['payee']
        amount=request.POST['amount']
        purpose=request.POST['purpose']
        dt=request.POST['date']
        exp=Expence(payee=payee,amount=amount,purpose=purpose,dt=dt)
        exp.save()
    return redirect('expences')
def expense_delete(request,id):
    exp = Expence.objects.get(id=id)
    exp.delete()
    return redirect('expences') 
def expense_edit(request,id):
    exp = Expence.objects.get(id=id)
    return render(request,'edit_expence.html',{'data':exp})
def expence_update(request):
    if request.method=="POST":
        id=request.POST['id']
        payee=request.POST['payee']
        amount=request.POST['amount']
        purpose=request.POST['purpose']
        dt=request.POST['date']
        exp = Expence.objects.get(id=id)
        exp.payee = payee
        exp.amount = amount
        exp.purpose = purpose
        exp.dt = dt
        exp.save()
    return redirect('expences') 

    
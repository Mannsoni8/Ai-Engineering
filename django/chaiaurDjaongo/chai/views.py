from django.shortcuts import render
from .models import ChaiVarity,Store
from django.shortcuts import get_object_or_404
from .form import ChaiVarityFrom
# Create your views here.
def all_chai(request):
    chais = ChaiVarity.objects.all()
    return render(request,'chai/all_chai.html',{"chais":chais})
def chai_detail(request,chai_id):
    chai = get_object_or_404(ChaiVarity,pk=chai_id)
    return render(request,'chai/chai_detail.html',{'cahi':chai})
def chai_store_view(request):
    stores = None
    if request.method == 'POST':
        form = ChaiVarityFrom(request.POST)
        if form.is_valid():
            form.cleaned_data['chai_varity']
            stores = Store.objects.filter(chai_varieties=chai_varity)  
    else:
        form = ChaiVarityFrom()        
    return render(request,'chai/chai_stores.html',{'stores':stores,'form':form})
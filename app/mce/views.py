from django.views.generic import ListView,CreateView,UpdateView,DeleteView
from django.urls import reverse_lazy
from .models import cad_info

class cadlistview(ListView):
    model=cad_info
    template_name='student_list.html'
    context_object_name='cadents'
class cadcreateview(CreateView):
    model=cad_info
    template_name='form.html'
    fields=['name','age','phonenumber','email','address']
    success_url=reverse_lazy('student_list1')
class cadupdateview(UpdateView):
    model=cad_info
    template_name='form.html'
    fields=['name','age','phonenumber','email','address']
    success_url=reverse_lazy('student_list1')
class caddeleteview(DeleteView):
    model=cad_info
    template_name='Delete.html'
    success_url=reverse_lazy("student_list1")

# Create your views here.

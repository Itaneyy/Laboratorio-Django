from django.shortcuts import redirect, render
from . import models
from django.contrib.auth.decorators import login_required, permission_required
# Create your views here.
def principal(request):
   equipamentos = models.Equipamento.objects.filter(disponivel=True).order_by('-id')[:3]
   return render(request,'equipamentos/index.html',{'lista':equipamentos})

def lista(request):
   categorias = models.Categoria.objects.all()
   equipamentos = models.Equipamento.objects.filter(disponivel=True)

   categoria_id = request.GET.get('categoria','')

   if categoria_id.isdigit():
      equipamentos = equipamentos.filter(categoria__id=categoria_id)
   else:
      categoria_id = ''

      #Nem precisa haha
      # return render(request,'equipamentos/lista.html',{
      #    'lista': equipamentos,
      #    'categorias':categorias,
      #    'categoria_selecionada': categoria_id
      # })
      
   return render(request,'equipamentos/lista.html',{
            'lista': equipamentos,
            'categorias':categorias,
            'categoria_selecionada': categoria_id
         })
   

def detalhe(request,id):
   equipamento = models.Equipamento.objects.get(pk=id)
   return render(request,'equipamentos/detalhe.html',{'equipamento':equipamento})

@login_required
@permission_required('equipamentos.add_solicitacao',raise_exception=True)
def solicitar(request,id):
   equipamento = models.Equipamento.objects.get(pk=id)
   if not equipamento.disponivel:
      return redirect('equipamentos:detalhe',id=id)
   if request.method =='POST':
      models.Solicitacao.objects.create(equipamento = equipamento,usuario=request.user)
      return redirect('equipamentos:principal')
   return render(request,'equipamentos/solicitar.html',{'equipamento':equipamento})

@login_required
@permission_required('equipamentos.view_solicitacao', raise_exception=True)
def minhas_solicitacoes(request):
    solicitacoes = models.Solicitacao.objects.filter(usuario=request.user)
    return render(request, 'equipamentos/minhas_solicitacoes.html', {'lista': solicitacoes})

   
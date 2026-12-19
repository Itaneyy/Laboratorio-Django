from django.db import models
from django.contrib.auth.models import User
# Create your models here.
class Categoria(models.Model):
    nome = models.CharField(max_length=100,unique=True)
    descricao = models.TextField(blank=True,null=True)

    class Meta:
        db_table = 'equipamentos_categoria'
        verbose_name = 'Categoria'
        verbose_name_plural = 'Categorias'
        ordering=['nome']

    def __str__(self):
        return self.nome

class Equipamento(models.Model):
    nome = models.CharField(max_length=100)
    descricao = models.TextField()
    categoria =models.ForeignKey(Categoria,on_delete=models.PROTECT)
    disponivel = models.BooleanField(default=True)

    class Meta:
        db_table = 'equipamentos_equipamento'
        verbose_name = 'Equipamento'
        verbose_name_plural = 'Equipamentos'
        ordering=['nome']

    def __str__(self):
        return self.nome

class Solicitacao(models.Model):
    equipamento = models.ForeignKey(Equipamento,on_delete=models.CASCADE)
    usuario = models.ForeignKey(User,on_delete=models.CASCADE)
    data_solicitacao = models.DateTimeField(auto_now=True)
    atendida = models.BooleanField(default=False)

    class Meta:
        db_table = 'equipamentos_solicitacao'
        verbose_name = 'Solicitação'
        verbose_name_plural = 'Solicitações'
        ordering=['-data_solicitacao']

    def __str__(self):
        return f'{self.usuario} - {self.equipamento}'

     
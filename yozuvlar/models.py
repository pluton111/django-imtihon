from django.db import models

class Muallif(models.Model):
    ism = models.CharField(max_length=100)
    bio = models.TextField()
    tugilgan_sana = models.DateField()
    def __str__(self):
        return self.ism
class Yozuv(models.Model):
    sarlavha = models.CharField(max_length=200)
    matn = models.TextField()
    yaratilgan_vaqt = models.DateTimeField(auto_now_add=True)
    kayfiyat_vaqti = models.TimeField()
    muallif = models.ForeignKey(Muallif,on_delete=models.CASCADE)
    def __str__(self):
        return self.sarlavha
    class Meta:
        ordering = ["-yaratilgan_vaqt"]
from django.db import models
import uuid

# Create your models here.
class Gene(models.Model):
    name = models.CharField(max_length=100)

class Variant(models.Model):
    chromosome = models.CharField(max_length=2)
    pos = models.PositiveIntegerField()
    assembly = models.CharField(max_length=10, db_default="hg19")
    aa = models.CharField(max_length=100)
    cdot = models.CharField(max_length=100)
    transcript = models.CharField(max_length=100)
    gene = models.ForeignKey(Gene, on_delete=models.CASCADE)
    case = models.ForeignKey(Case, on_delete=models.CASCADE)

class Diagnosis(models.Model):
    name = models.CharField(max_length=100)

class Case(models.Model):
    uu_id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    diagnosis = models.ForeignKey(Diagnosis, on_delete=models.CASCADE)

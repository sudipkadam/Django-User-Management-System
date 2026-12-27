from django.db import models

class UserInfo(models.Model):

    user_id = models.AutoField(primary_key=True)
    username = models.CharField(max_length=100, unique=True)
    password = models.CharField(max_length=128)
    mobileno = models.BigIntegerField(unique=True)
    Createdat = models.DateField(auto_now_add=True)

    class Meta:
        db_table = 'userinfo'

    def _str_(self):
        return self.username
from django.db import models


# Create your models here.
class Department(models.Model):
    """部门表"""
    title = models.CharField(verbose_name='标题', max_length=32)


class UserInfo(models.Model):
    """员工表"""
    name = models.CharField(verbose_name="姓名", max_length=16)
    password = models.CharField(verbose_name="密码", max_length=64, default="")
    age = models.IntegerField(verbose_name="年龄")
    account = models.IntegerField(verbose_name="薪资", default=3000)
    creat_time = models.DateTimeField(verbose_name="入职时间", default="")
    depart = models.CharField(verbose_name="部门", max_length=16, default="")
    gender = models.CharField(verbose_name="性别", max_length=16, default="")


class admin(models.Model):
    """管理员表"""
    userID = models.CharField(verbose_name="工号", max_length=10, primary_key=True)
    pwd = models.CharField(verbose_name="密码", max_length=10)

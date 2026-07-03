from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.http import HttpResponse
from django import forms
from management import models


# Create your views here.
def depart_list(request):
    """部门列表"""
    queryset = models.Department.objects.all()
    return render(request, 'depart_list.html', {'queryset': queryset})


class UserModelForm1(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for name, field in self.fields.items():
            field.widget.attrs = {"class": "form-control"}

    class Meta:
        model = models.Department
        fields = ["title"]


def depart_add(request):
    """添加部门"""
    if request.method == "GET":
        form = UserModelForm1()
        return render(request, 'depart_add.html', {"form": form})
    form = UserModelForm1(data=request.POST)
    if form.is_valid():
        form.save()
        return redirect('/depart/list/')
    else:
        return render(request, 'depart_add.html', {"form": form})


def depart_delete(request):
    """删除部门"""
    nid = request.GET.get('nid')
    models.Department.objects.filter(id=nid).delete()
    return redirect("/depart/list/")


def depart_edit(request, nid):
    """修改部门"""
    if request.method == "GET":
        row_object = models.Department.objects.filter(id=nid).first()
        form = UserModelForm1(instance=row_object)
        return render(request, 'depart_edit.html', {'form': form})
    row_object = models.Department.objects.filter(id=nid).first()
    form = UserModelForm1(data=request.POST, instance=row_object)
    if form.is_valid():
        form.save()
        return redirect('/depart/list/')
    return render(request, 'depart_edit.html', {"form": form})


def user_list(request):
    """员工管理"""
    queryset = models.UserInfo.objects.all()
    return render(request, 'user_list.html', {'queryset': queryset})


class UserModelForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for name, field in self.fields.items():
            field.widget.attrs = {"class": "form-control"}

    class Meta:
        model = models.UserInfo
        fields = ["name", "password", "age", "account", "creat_time", "gender", "depart"]

    #        widgets = {
    #            "name": forms.TextInput(attrs={"class": "form-control"})
    #        }


def user_add(request):
    """添加用户"""
    if request.method == "GET":
        form = UserModelForm()
        return render(request, 'user_add.html', {"form": form})
    form = UserModelForm(data=request.POST)
    if form.is_valid():
        form.save()
        return redirect('/user/list/')
    else:
        return render(request, 'user_add.html', {"form": form})


def user_delete(request):
    """删除部门"""
    nid = request.GET.get('nid')
    models.UserInfo.objects.filter(id=nid).delete()
    return redirect("/user/list/")


def user_edit(request, nid):
    """编辑员工"""
    if request.method == "GET":
        row_object = models.UserInfo.objects.filter(id=nid).first()
        form = UserModelForm(instance=row_object)
        return render(request, 'user_edit.html', {'form': form})
    row_object = models.UserInfo.objects.filter(id=nid).first()
    form = UserModelForm(data=request.POST, instance=row_object)
    if form.is_valid():
        form.save()
        return redirect('/user/list/')
    return render(request, 'user_edit.html', {"form": form})


class loginForm(forms.Form):
    userID = forms.CharField(label="工号", widget=forms.TextInput(attrs={"class": "form-control"}))
    # password=forms.CharField(label="密码",widget=forms.TextInput(attrs={"class":"form-control"}))
    pwd = forms.CharField(label="密码", widget=forms.TextInput(attrs={"class": "form-control"}))

    def clean_password(self):
        pwd = self.cleaned_data.get("password")


def login_view(request):
    # 如果用户已登录，直接跳转到主页（或您定义的其他页面）
    if request.user.is_authenticated:
        return redirect('/depart/list/')  # 请改为您实际的主页URL名称

    error = None
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        # 使用Django认证系统验证用户
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            # 登录成功后重定向，例如到首页
            return redirect('/depart/list/')  # 请确保您有名为 'home' 的URL
        else:
            error = '用户名或密码错误，请重新输入。'

    return render(request, 'login.html', {'error': error})


def home(request):
    return HttpResponse("登录成功！欢迎回来。")


'''def login(request):
    """登录"""
    if request.method == "GET":
        form = loginForm
        return render(request, 'login.html', {'form': form})
    form = loginForm(data=request.POST)
    if form.is_valid():
        # 验证成功 获取用户对象 如果用户名密码为错，则返回为空
        print(form)
        print(form.cleaned_data)
        admin_object = models.admin.objects.filter(**form.cleaned_data).first()
        if not admin_object:
            form.add_error("pwd", "用户名或密码错误")
            return render(request, 'login.html', {'form': form})
        # 用户名或者密码正确
        # 网站生成随机字符串，写到用户浏览器的cookie中，再写入到session中
        admin_name = models.UserInfo.objects.filter(id=admin_object.userID).first().name
        admin_class = models.UserInfo.objects.filter(id=admin_object.userID).first().depart
        request.session["info"] = {'name': admin_name, 'class': admin_class}
        return redirect("/user/list/")
    return render(request, 'login.html', {'form': form})'''

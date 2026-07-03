from django.utils.deprecation import MiddlewareMixin
from django.shortcuts import redirect

'''class Auth(MiddlewareMixin):
    def process_request(self,request):
        # 0 排除不需要登陆就能访问的页面
        if request.path_info=="/login/":
            return
        # 1.读取当前访问的用户的session信息，如果能读到，说明已读到
        info=request.session.get("info")
        # 如果有返回值 HttpResponse render redirect
        if info:
            return
        # 2.没有登陆
        return redirect('/login/')

    def process_response(self,request,response):
        return response

from django.utils.deprecation import MiddlewareMixin
from django.shortcuts import redirect'''


class Auth(MiddlewareMixin):
    '''
    登录验证中间件
    '''

    def process_request(self, request):
        # 排除不需要登录就能访问的页面（可扩展列表）
        exempt_urls = ['/login/', '/admin/']  # 根据实际需要添加
        if request.path_info in exempt_urls:
            return

        # 检查用户是否已通过认证
        if not request.user.is_authenticated:
            return redirect('/login/')
        # 已登录则放行

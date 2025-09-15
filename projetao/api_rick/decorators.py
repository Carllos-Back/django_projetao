from django.shortcuts import redirect
from django.http import HttpResponseForbidden
from django.conf import settings

def group_required(group_name):
    """
    Decorator para restringir acesso a um grupo específico.
    - Se o usuário não estiver logado: redireciona para LOGIN_URL.
    - Se estiver logado mas não estiver no grupo: retorna 403.
    """
    def decorator(view_func):
        def _wrapped_view(request, *args, **kwargs):
            if not request.user.is_authenticated:
                # Redireciona para a página de login definida em settings.LOGIN_URL
                return redirect(f'{settings.LOGIN_URL}?next={request.path}')

            if not request.user.groups.filter(name=group_name).exists():
                return HttpResponseForbidden("Você não tem acesso a este app.")

            return view_func(request, *args, **kwargs)
        return _wrapped_view
    return decorator

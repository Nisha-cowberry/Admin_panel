
def user_role_department(request):
    if not request.user.is_authenticated:
        return {}
    user = request.user
    roles = list(user.roles.values_list('name', flat=True))  
    return {
        'roles': roles,
        'department': user.department.lower() if user.department else '',
    }

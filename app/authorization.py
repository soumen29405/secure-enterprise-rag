ROLES = {"employee", "security"}
def authorized(document, role):
    return role in ROLES and role in document.roles

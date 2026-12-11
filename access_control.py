ROLE_PERMISSIONS = {
    "admin": {"view_audit", "run_pipeline", "view_protected"},
    "engineer": {"run_pipeline", "view_protected"},
    "analyst": {"view_protected"},
}

def require_permission(role, permission):
    """Small teaching example; production authorization belongs server-side."""
    allowed = ROLE_PERMISSIONS.get(role, set())
    if permission not in allowed:
        raise PermissionError(f"Role {role!r} cannot perform {permission!r}")
    return True

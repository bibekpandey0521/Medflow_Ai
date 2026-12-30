from sqlalchemy import select
from sqlalchemy.orm import Session
from app.models.roles import Role
from app.models.permission import Permission
from app.models.role_permissions import RolePermission
from app.seeders.rbac_data import ROLES, PERMISSIONS,ROLE_PERMISSIONS


def seed_roles(db: Session) -> None:
    for role_data in ROLES:
        statement = select(Role).where(
            Role.name == role_data["name"]
        )
        existing_role = db.scalar(statement)
        if existing_role is not None:
            print(f"Role already exists: {existing_role.name}")
            continue
        role = Role(**role_data)
        db.add(role)
        print(f"Role prepared: {role.name}")
    db.flush()

def seed_permissions(db: Session) -> None:
    for permission_data in PERMISSIONS:
        statement = select(Permission).where(
            Permission.name == permission_data["name"]
        )
        existing_permission = db.scalar(statement)
        if existing_permission is not None:
            print(f"Permission already exists: {existing_permission.name}")
            continue
        permission = Permission(**permission_data)
        db.add(permission)
        print(f"Permission prepared: {permission.name}")
    db.flush()
def seed_role_permissions(db: Session) -> None:
    for role_name, permission_names in ROLE_PERMISSIONS.items():
        role = db.scalar(
            select(Role).where(Role.name == role_name)
        )
        if role is None:
            raise ValueError(f"Role not found: {role_name}")
        for permission_name in permission_names:
            permission = db.scalar(
                select(Permission).where(
                    Permission.name == permission_name
                )
            )
            if permission is None:
                raise ValueError(
                    f"Permission not found: {permission_name}"
                )
            existing_mapping = db.get(
                RolePermission,
                (role.id, permission.id)
            )
            if existing_mapping is not None:
                print(
                    f"Mapping already exists: "
                    f"{role_name} -> {permission_name}"
                )
                continue
            mapping = RolePermission(
                role_id=role.id,
                permission_id=permission.id
            )
            db.add(mapping)
            print(
                f"Mapping prepared: "
                f"{role_name} -> {permission_name}"
            )
    db.flush()
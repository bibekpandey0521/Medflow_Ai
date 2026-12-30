import app.models

from app.db.session import SessionLocal

from app.seeders.rbac_seeder import (
    seed_roles,
    seed_permissions,
    seed_role_permissions
)


def main() -> None:
    db = SessionLocal()
    try:
        print("Starting RBAC Seeder...")

        seed_roles(db)
        seed_permissions(db)
        seed_role_permissions(db)

        db.commit()

        print("RBAC seeding completed successfully.")

    except Exception as e:

        db.rollback()

        print("RBAC seeding failed.")
        print(f"Error type: {type(e).__name__}")
        print(f"Error message: {e}")

        raise

    finally:
        db.close()


if __name__ == "__main__":
    main()
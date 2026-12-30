ROLES = [
    {
        "name" : "doctor",
        "description" : "HealthCare Professional"
    },
    {
        "name" : "patient",
        "description": "Registered patient"
    },
    {
       "name" : "admin",
       "description": "System administrator" 
    }
]

PERMISSIONS = [
    # Patient permissions
    {
        "name": "patient.read_assigned",
        "description": "View assigned patients"
    },

    # Medical record permissions
    {
        "name": "medical_record.read_assigned",
        "description": "View assigned patient medical records"
    },
    {
        "name": "medical_record.read_own",
        "description": "View own medical records"
    },
    {
        "name": "medical_record.create",
        "description": "Create medical records"
    },

    # Prescription permissions
    {
        "name": "prescription.create",
        "description": "Create prescriptions"
    },
    {
        "name": "prescription.read_assigned",
        "description": "View assigned patient prescriptions"
    },
    {
        "name": "prescription.read_own",
        "description": "View own prescriptions"
    },

    # Appointment permissions
    {
        "name": "appointment.create",
        "description": "Book appointments"
    },
    {
        "name": "appointment.read_own",
        "description": "View own appointments"
    },
    {
        "name": "appointment.read_assigned",
        "description": "View assigned appointments"
    },
    {
        "name": "appointment.update_assigned",
        "description": "Update assigned appointments"
    },

    # User management permissions
    {
        "name": "user.create",
        "description": "Create users"
    },
    {
        "name": "user.read",
        "description": "View users"
    },
    {
        "name": "user.update",
        "description": "Update users"
    },

    # Role management permissions
    {
        "name": "role.read",
        "description": "View roles"
    },
    {
        "name": "role.assign",
        "description": "Assign authorized roles to users"
    },

    # Permission management
    {
        "name": "permission.read",
        "description": "View permissions"
    }
]
ROLE_PERMISSIONS = {
    "doctor":[
        "patient.read_assigned",
        "medical_record.read_assigned",
        "medical_record.create",
        "prescription.create",
        "prescription.read_assigned",
        "appointment.read_assigned",
        "appointment.update_assigned"
    ],
    "patient":[
        "medical_record.read_own",
        "prescription.read_own",
        "appointment.create",
        "appointment.read_own"
    ],   
    "admin" : [
        "user.create",
        "user.read",
        "user.update",
        "role.read",
        "role.assign",
        "permission.read"
    ]
}
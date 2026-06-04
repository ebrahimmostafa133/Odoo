{
    'name': 'Hospitals Management System (HMS)',
    'version': '17.0.1.0.0',
    'depends': ['base'],
    'author': 'Ibrahim Mostafa',
    'summary': 'Hospital Management System to manage patient data.',
    'description': """
        HMS is an application for Odoo to manage patients, histories, CR ratio, blood types, PCR tests, and demographic data.
    """,
    'data': [
        'views/hms_patient_views.xml',
        'views/hms_department_views.xml',
        'views/hms_doctor_views.xml',
    ],
    'application': True,
    'installable': True,
}

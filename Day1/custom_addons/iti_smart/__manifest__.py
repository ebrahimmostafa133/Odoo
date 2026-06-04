{
    'name': 'ITI Smart',
    'version': '17.0.1.0.0',
    'depends': ['base'],
    'author': 'Ibrahim Mostafa',
    'summary': 'ITI Student Management Module',
    'description': """
        ITI Smart is a student management application for Odoo.
        Helps track student registrations, ages, birthdates, salaries, cvs, and genders.
    """,
    'data': [
        'views/iti_student_views.xml',
    ],
    'application': True,
    'installable': True,
}

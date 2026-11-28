{
    'name': 'Hospital & Laboratory Management',
    'version': '19.0.1.0.0',
    'summary': 'Custom Hospital and Laboratory Management Module',
    'category': 'Healthcare',
    'author': 'Ahmad Zakir',
    'license': 'LGPL-3',
    'depends': ['base'],
    'data': [
        'views/hospital_patient_views.xml',
        'views/hospital_lab_test_views.xml',
        'views/hospital_menus.xml',
        'views/hospital_department_views.xml',
        'views/hospital_doctor_views.xml',
        'views/hospital_lab_request_views.xml',
    ],
    'installable': True,
    'application': True,
}

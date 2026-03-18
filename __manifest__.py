{
    'name': 'Internship Management',
    'version': '1.0',
    'summary': 'Sistem Manajemen Magang Siswa',

    'depends': ['base', 'mail'], 

  'data': [
        'security/security.xml',          # Security XML duluan
        'security/ir.model.access.csv',   # Baru Access CSV
        'views/ir_sequence.xml',
        'views/student_views.xml',
        'views/teacher_views.xml',
        'views/dudi_views.xml',
        'views/internship_views.xml',
        'views/logbook_views.xml',
        'views/dashboard_views.xml',
        'security/ir_rule.xml',
        'views/menu.xml',
    ],
    
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}
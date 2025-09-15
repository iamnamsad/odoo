{
    'name': 'HR RBAC Extension',
    'version': '15.0.1.0.0',
    'category': 'Human Resources',
    'summary': 'Extends HR with Role-Based Access Control',
    'description': """
        Extends the base HR module with RBAC features for employees.
    """,
    'author': 'Your Company',
    'depends': ['hr'],  # Core 'hr' loads first
    'data': [
        'security/rbac_security.xml',
        'security/ir.model.access.csv',
        'data/rbac_data.xml',
        'views/rbac_views.xml',
        'views/hr_employee_views.xml',
    ],
    'demo': ['data/hr_demo.xml'],  # This line caused the error (file missing)
    'installable': True,
    'auto_install': False,
    'application': False,
    'license': 'LGPL-3',
}
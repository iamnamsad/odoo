{
    'name': 'HR with RBAC Extension',
    'version': '15.0.1.0.0',
    'category': 'Human Resources',
    'summary': 'Extends HR with Role-Based Access Control',
    'description': """
        Extends the base HR module with RBAC features for employees.
    """,
    'author': 'Your Company',
    'depends': ['hr'],  # <-- Only 'hr' (core module). No 'base' (implicit). NO self-refs!
    'data': [
        'security/rbac_security.xml',
        'security/ir.model.access.csv',
        'data/rbac_data.xml',
        'views/rbac_views.xml',
        'views/hr_employee_views.xml',  # Your inheritance
        # Add other views/menus if needed; no core HR files
    ],
    'demo': ['data/hr_demo.xml'],  # Optional
    'installable': True,
    'auto_install': False,
    'application': False,  # Set to False to avoid auto-load
    'license': 'LGPL-3',
}
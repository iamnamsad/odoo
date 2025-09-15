from odoo import models, fields, api

class RBACMainRole(models.Model):
    _name = 'rbac.main.role'
    _description = 'Main Role'
    
    name = fields.Char(string='Main Role Name', required=True)
    code = fields.Char(string='Code', required=True)
    description = fields.Text(string='Description')
    subrole_ids = fields.One2many('rbac.subrole', 'main_role_id', string='Subroles')
    employee_ids = fields.One2many('hr.employee', 'main_role_id', string='Employees')
    employee_count = fields.Integer(string='Employee Count', compute='_compute_employee_count', store=True)
    
    @api.depends('employee_ids')
    def _compute_employee_count(self):
        for main_role in self:
            main_role.employee_count = len(main_role.employee_ids)

class RBACSubrole(models.Model):
    _name = 'rbac.subrole'
    _description = 'Subrole'
    
    name = fields.Char(string='Subrole Name', required=True)
    code = fields.Char(string='Code', required=True)
    main_role_id = fields.Many2one('rbac.main.role', string='Main Role', required=True)
    description = fields.Text(string='Description')
    employee_ids = fields.One2many('hr.employee', 'subrole_id', string='Employees')
    permission_ids = fields.One2many('rbac.permission', 'subrole_id', string='Permissions')
    employee_count = fields.Integer(string='Employee Count', compute='_compute_employee_count', store=True)
    
    @api.depends('employee_ids')
    def _compute_employee_count(self):
        for subrole in self:
            subrole.employee_count = len(subrole.employee_ids)

class RBACPermission(models.Model):
    _name = 'rbac.permission'
    _description = 'Permission'
    
    name = fields.Char(string='Permission Name', compute='_compute_name', store=True)
    subrole_id = fields.Many2one('rbac.subrole', string='Subrole', required=True)
    employee_id = fields.Many2one('hr.employee', string='Employee', related='subrole_id.employee_id')  # NEW: Inverse for permission_ids
    application_section = fields.Selection([
        ('grn', 'GRN'), ('dcs', 'DCS'), ('salary', 'Salary'), ('invoicing', 'Invoicing'),
        ('pos', 'POS'), ('attendance', 'Attendance'), ('recruitment', 'Recruitment'),
        ('payroll', 'Payroll'), ('document', 'Document Management'), ('inventory', 'Inventory'),
        ('purchase', 'Purchase'), ('sales', 'Sales'),
    ], string='Application Section', required=True)
    read_access = fields.Boolean(string='Read Access', default=False)
    write_access = fields.Boolean(string='Write Access', default=False)
    approve_access = fields.Boolean(string='Approve Access', default=False)
    
    @api.depends('application_section', 'subrole_id')
    def _compute_name(self):
        for record in self:
            record.name = f"{record.subrole_id.name} - {dict(self._fields['application_section'].selection).get(record.application_section)}"
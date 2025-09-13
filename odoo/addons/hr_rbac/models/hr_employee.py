from odoo import models, fields, api

class HREmployee(models.Model):
    _inherit = 'hr.employee'
    
    main_role_id = fields.Many2one('rbac.main.role', string='Main Role', required=True)
    subrole_id = fields.Many2one('rbac.subrole', string='Subrole', domain="[('main_role_id', '=', main_role_id)]")
    permission_ids = fields.One2many('rbac.permission', 'subrole_id', string='Permissions', compute='_compute_permissions')
    
    @api.depends('subrole_id')
    def _compute_permissions(self):
        for employee in self:
            if employee.subrole_id:
                employee.permission_ids = employee.subrole_id.permission_ids.ids
            else:
                employee.permission_ids = False
    
    @api.onchange('main_role_id')
    def _onchange_main_role_id(self):
        if self.main_role_id:
            self.subrole_id = False
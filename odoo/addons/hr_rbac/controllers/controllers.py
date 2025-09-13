from odoo import http
from odoo.http import request

class RBACController(http.Controller):
    
    @http.route('/rbac/check_permission', type='json', auth='user')
    def check_permission(self, section, access_type='read'):
        """
        Check if current user has permission for a specific section
        """
        employee = request.env.user.employee_id
        if not employee:
            return False
            
        permission = employee.permission_ids.filtered(
            lambda p: p.application_section == section
        )
        
        if not permission:
            return False
            
        if access_type == 'read':
            return permission.read_access
        elif access_type == 'write':
            return permission.write_access
        elif access_type == 'approve':
            return permission.approve_access
        
        return False
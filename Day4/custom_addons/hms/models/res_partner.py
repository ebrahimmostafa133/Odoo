from odoo import models, fields, api
from odoo.exceptions import ValidationError


class ResPartner(models.Model):
    _inherit = 'res.partner'

    related_patient_id = fields.Many2one('hms.patient', string='Related Patient')

    @api.constrains('related_patient_id')
    def _check_patient_email(self):
        for rec in self:
            if rec.related_patient_id and rec.related_patient_id.email:
                duplicate = self.search_count([
                    ('id', '!=', rec.id),
                    ('email', '=', rec.related_patient_id.email),
                ])
                if duplicate:
                    raise ValidationError('This patient email is already assigned to another customer')

    def unlink(self):
        for rec in self:
            if rec.related_patient_id:
                raise ValidationError('You cannot delete a customer linked to a patient')
        return super().unlink()

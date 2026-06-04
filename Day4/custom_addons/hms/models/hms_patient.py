import re

from odoo import models, fields, api
from odoo.exceptions import ValidationError
from datetime import date


class HMSPatientLog(models.Model):
    _name = 'hms.patient.log'
    _description = 'HMS Patient Log'

    description = fields.Text(string='Description')
    patient_id = fields.Many2one('hms.patient', string='Patient')


class HMSPatient(models.Model):
    _name = 'hms.patient'
    _description = 'HMS Patient'

    first_name = fields.Char(string='First Name', required=True)
    last_name = fields.Char(string='Last Name', required=True)
    email = fields.Char(string='Email')
    birth_date = fields.Date(string='Birth Date')
    history = fields.Html(string='History')
    cr_ratio = fields.Float(string='CR Ratio')
    blood_type = fields.Selection([
        ('A+', 'A+'),
        ('A-', 'A-'),
        ('B+', 'B+'),
        ('B-', 'B-'),
        ('O+', 'O+'),
        ('O-', 'O-'),
        ('AB+', 'AB+'),
        ('AB-', 'AB-'),
    ], string='Blood Type')
    pcr = fields.Boolean(string='PCR')
    image = fields.Image(string='Patient Image')
    address = fields.Text(string='Address')
    age = fields.Integer(string='Age', compute='_compute_age', store=True)

    department_id = fields.Many2one('hms.department', string='Department', domain=[('is_opened', '=', True)])
    department_capacity = fields.Integer(related='department_id.capacity', string='Department Capacity')
    doctor_ids = fields.Many2many('hms.doctor', string='Doctors')
    state = fields.Selection([
        ('undetermined', 'Undetermined'),
        ('good', 'Good'),
        ('fair', 'Fair'),
        ('serious', 'Serious')
    ], default='undetermined', string='State')

    log_ids = fields.One2many('hms.patient.log', 'patient_id', string='Log History')

    _sql_constraints = [
        ('hms_patient_unique_email', 'UNIQUE(email)', 'This email is already used by another patient'),
    ]

    @api.depends('birth_date')
    def _compute_age(self):
        for rec in self:
            if rec.birth_date:
                today = date.today()
                rec.age = today.year - rec.birth_date.year - (
                    (today.month, today.day) < (rec.birth_date.month, rec.birth_date.day))
            else:
                rec.age = 0

    @api.constrains('email')
    def _check_email(self):
        for rec in self:
            if rec.email and not re.match(r'^[^@\s]+@[^@\s]+\.[^@\s]+$', rec.email):
                raise ValidationError('Please enter a valid email address')

    @api.onchange('age')
    def _onchange_age(self):
        if self.age and self.age < 30:
            self.pcr = True

    @api.onchange('state')
    def _log_state(self):
        for rec in self:
            vals = {
                'description': 'State changed to %s' % (rec.state),
                'patient_id': rec._origin.id,
            }
            rec.env['hms.patient.log'].create(vals)

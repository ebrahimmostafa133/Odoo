from odoo import models, fields

class Student(models.Model):
    _name = 'iti.student'
    _description = 'ITI Student'

    name = fields.Char('Name', required=True)
    age = fields.Integer('Age')
    birth_date = fields.Date('Birth Date')
    salary = fields.Float('Salary')
    gender = fields.Selection([
        ('male', 'Male'),
        ('female', 'Female'),
    ], string='Gender')
    cv = fields.Html('CV / Resume')
    is_accepted = fields.Boolean('Is Accepted?')

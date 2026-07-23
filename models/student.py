from odoo import models, fields

class Student(models.Model):
    _name = 'thesis.student'
    _description = 'Student Information'

    name = fields.Char(string='Student Name', required=True)
    age = fields.Integer(string='Age') # 👈 Kiểm tra xem đã có dòng này chưa!
    gender = fields.Selection([
        ('male', 'Male'),
        ('female', 'Female'),
        ('other', 'Other')
    ], string='Gender')
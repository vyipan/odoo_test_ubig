from odoo import models, fields

class Teacher(models.Model):
    _name = 'intern.teacher'
    _description = 'Teacher'
    

    name = fields.Char(string="Name")
    phone = fields.Char(string="Phone")
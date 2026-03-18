from odoo import models, fields

class InternshipTeacher(models.Model):
    _name = 'internship.teacher'
    _description = 'Teacher'

    name = fields.Char(string="Name", required=True)
    phone = fields.Char(string="Phone")
    subject = fields.Char(string="Mata Pelajaran")
    nip = fields.Char(string="NIP")
    email= fields.Char(string="Email")

    # One2many ke student menggunakan teacher_id sebagai inverse
    student_ids = fields.One2many('internship.student', 'teacher_id', string="Students")
    user_id = fields.Many2one('res.users', string="Akun login")
    
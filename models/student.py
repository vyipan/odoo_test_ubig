from odoo import models, fields

class InternshipStudent(models.Model):
    _name = 'internship.student'
    _description = 'Student'

    nama = fields.Char(string="Nama", required=True)
    nis = fields.Char(string="NIS")
    class_name = fields.Selection([
        ('x', 'X'),
        ('xi', 'XI'),
        ('xii', 'XII')
    ], string="Class")
    student_id = fields.Many2one('internship.student', string="Data Siswa")
    major = fields.Selection([
        ('pplg', 'PPLG'),
        ('tkj', 'TKJ'),
        ('tbsm', 'TBSM')
    ], string="Major")

    teacher_id = fields.Many2one('internship.teacher', string="Supervisor Teacher")
    # One2many ke placement menggunakan student_id sebagai inverse
    placement_ids = fields.One2many('internship.placement', 'student_id', string="Internships")
    user_id = fields.Many2one('res.users', string="Akun login")
    # school_id = fields.Many2one('internship.school', string="Asal Sekolah")
    # school_address = fields.Text(string="Alamat Sekolah", related='school_id.address', readonly=True)
    teacher_nip = fields.Char(related='teacher_id.nip', string='NIP Teacher', readonly=True)
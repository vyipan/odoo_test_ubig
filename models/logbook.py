from odoo import models, fields, api

class InternshipLogbook(models.Model):
    _name = 'internship.logbook'
    _description = 'Logbook Magang'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    def _get_default_student(self):
        # Mencari record siswa berdasarkan user yang login
        student = self.env['internship.student'].search([('user_id', '=', self.env.user.id)], limit=1)
        return student.id if student else False
    
    def action_draft(self):
        for record in self:
            record.state = 'pending'

    def _get_default_placement(self):
        student_id = self._get_default_student()
        if student_id:
            # Mencari penempatan yang statusnya sedang aktif untuk siswa tersebut
            placement = self.env['internship.placement'].search([
                ('student_id', '=', student_id),
                ('state', '=', 'active')
            ], limit=1)
            return placement.id if placement else False
        return False

    # Field Utama
    date = fields.Date(string='Tanggal', default=fields.Date.today(), required=True)
    student_id = fields.Many2one('internship.student', string='Siswa', default=_get_default_student, readonly=True)
    student_id= fields.Many2one('internship.student', string= 'siswa', related='placement_id.student_id', store=True, readonly=True)
    placement_id = fields.Many2one('internship.placement', string='Penempatan', default=_get_default_placement, readonly=True)
    description = fields.Text(string="Description")
    
    activity = fields.Text(string='Kegiatan', required=True)
    attachment = fields.Binary(string='Foto Kegiatan')
    teacher_note = fields.Text(string='Catatan Guru') 
    
    state = fields.Selection([
        ('pending', 'Menunggu'),
        ('approved', 'Disetujui'),
        ('rejected', 'Ditolak')
    ], string='Status', default='pending', tracking=True)

    # Field Compute untuk kontrol Read-Only di XML
    is_teacher = fields.Boolean(compute='_compute_is_teacher')

    @api.depends('state')
    def _compute_is_teacher(self):
        # Mengecek apakah user yang login punya role Guru atau Admin
        is_prof = self.env.user.has_group('internship_management.group_internship_teacher') or self.env.user.has_group('base.group_system')
        for record in self:
            record.is_teacher = is_prof

    # Tombol Aksi
    def action_approve(self):
        for record in self:
            record.state = 'approved'

    def action_reject(self):
        for record in self:
            record.state = 'rejected'

    def action_pending(self):
        for record in self:
            record.state = 'pending'
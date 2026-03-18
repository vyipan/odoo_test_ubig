from odoo import models, fields, api
from odoo.exceptions import ValidationError

class InternshipPlacement(models.Model):
    _name = 'internship.placement'
    _description = 'Penempatan Magang'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    # Fields
    name = fields.Char(string='Referensi', required=True, copy=False, readonly=True, default='New')
    duration = fields.Integer(string='Durasi (hari)', compute='_compute_duration', store=True)
    logbook_ids = fields.One2many('internship.logbook', 'placement_id', string="Logbook Magang")
    
    def _get_default_student(self):
        student = self.env['internship.student'].search([('user_id', '=', self.env.user.id)], limit=1)
        return student.id if student else False

    # Core Relations
    student_id = fields.Many2one('internship.student', string='Siswa', required=True, default=_get_default_student, ondelete='cascade')
    dudi_id = fields.Many2one('internship.dudi', string='DUDI Partner', required=True, ondelete='cascade')
    teacher_id = fields.Many2one('internship.teacher', string='Guru Pembimbing', required=True)

    # Related Data
    student_nis = fields.Char(related='student_id.nis', string='NIS', readonly=True)
    major = fields.Selection(related='student_id.major', string='Jurusan', store=True)
    teacher_subject = fields.Char(related='teacher_id.subject', string='Mata Pelajaran', readonly=True)
    teacher_nip = fields.Char(related='teacher_id.nip', string='NIP Guru', readonly=True)
    teacher_email = fields.Char(related='teacher_id.email', string='Email Guru', readonly=True)
    dudi_email = fields.Char(related='dudi_id.email', string='Email Perusahaan', readonly=True)
    
    # Periode & Status
    date_start = fields.Date(string='Tanggal Mulai', required=True, default=fields.Date.today())
    date_end = fields.Date(string='Tanggal Selesai', required=True)
    state = fields.Selection([
        ('draft', 'Draft'),
        ('active', 'Active'),
        ('done', 'Done'),
        ('cancel', 'Cancelled')
    ], string='Status', default='draft', tracking=True)

    grade = fields.Integer(string='Nilai Akhir')
    notes = fields.Text(string='Catatan Pembimbing')
    is_admin_or_teacher = fields.Boolean(compute='_compute_is_admin_or_teacher')

    @api.depends('state')
    def _compute_is_admin_or_teacher(self):
        is_staff = self.env.user.has_group('internship_management.group_internship_teacher') or self.env.user.has_group('base.group_system')
        for record in self:
            record.is_admin_or_teacher = is_staff

    @api.model
    def create(self, vals):
        if vals.get('name', 'New') == 'New':
            count = self.search_count([]) + 1
            vals['name'] = f"MAGANG/{fields.Date.today().year}/{count:03d}"
        return super(InternshipPlacement, self).create(vals)

    def action_activate(self):
        for record in self: record.state = 'active'

    def action_done(self):
        for record in self: record.state = 'done'

    def action_cancel(self):
        for record in self: record.state = 'cancel'
    
    @api.constrains('date_end', 'date_start') # SUDAH DIPERBAIKI
    def _check_dates(self):
        for record in self:
            if record.date_start and record.date_end:
                if record.date_end < record.date_start:
                    raise ValidationError("Tanggal Selesai tidak boleh lebih awal dari Tanggal Mulai.")
                
    @api.depends('date_start', 'date_end')
    def _compute_duration(self):
        for record in self:
            if record.date_start and record.date_end:
                delta = record.date_end - record.date_start
                record.duration = delta.days
            else:
                record.duration = 0 # SUDAH DIPERBAIKI INDENTASINYA
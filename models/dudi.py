from odoo import models, fields

class InternshipDudi(models.Model):
    _name = 'internship.dudi'
    _description = 'DUDI Partner'

    name = fields.Char(string="Nama Perusahaan", required=True)
    address = fields.Char(string="Alamat Perusahaan")
    phone = fields.Char(string="Telepon Perusahaan")
    email = fields.Char(string="Email Perusahaan")

    placement_ids = fields.One2many('internship.placement', 'dudi_id', string="Magang")
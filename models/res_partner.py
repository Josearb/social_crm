from odoo import models, fields, api


class ResPartner(models.Model):
    _inherit = 'res.partner'

    facebook_url = fields.Char('Facebook URL')
    linkedin_url = fields.Char('LinkedIn URL')
    twitter_url = fields.Char('Twitter URL')

    profile_complete = fields.Boolean(
        'Profile Complete',
        compute='_compute_profile_complete',
        store=True
    )

    @api.depends('facebook_url', 'linkedin_url', 'twitter_url')
    def _compute_profile_complete(self):
        for partner in self:
            partner.profile_complete = all([
                partner.facebook_url,
                partner.linkedin_url,
                partner.twitter_url
            ])
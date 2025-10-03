# controllers/main.py
from odoo import http
from odoo.http import request


class WebsiteCustomers(http.Controller):

    @http.route(['/our-customers'], type='http', auth="public", website=True)
    def customers_page(self, search=None, **kw):
        domain = [('customer_rank', '>', 0), ('is_company', '=', False)]

        if search:
            domain += ['|', '|',
                       ('name', 'ilike', search),
                       ('facebook_url', 'ilike', search),
                       ('linkedin_url', 'ilike', search),
                       ('twitter_url', 'ilike', search)]

        customers = request.env['res.partner'].sudo().search(domain, limit=50)

        return request.render('social_crm.website_customers_page', {
            'customers': customers,
            'search': search or '',
        })

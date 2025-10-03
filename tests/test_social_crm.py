from odoo.tests import common, tagged


@tagged('post_install', '-at_install')
class TestSocialCRM(common.TransactionCase):

    def setUp(self):
        super(TestSocialCRM, self).setUp()
        self.Partner = self.env['res.partner']

        # Crear un partner de prueba
        self.test_partner = self.Partner.create({
            'name': 'Test Customer',
            'email': 'test@example.com',
        })

    def test_profile_complete_false(self):
        """Test que el perfil está incompleto cuando faltan redes sociales"""
        self.assertFalse(self.test_partner.profile_complete)

    def test_profile_complete_true(self):
        """Test que el perfil está completo cuando tiene todas las redes sociales"""
        self.test_partner.write({
            'facebook_url': 'https://facebook.com/test',
            'linkedin_url': 'https://linkedin.com/in/test',
            'twitter_url': 'https://twitter.com/test',
        })
        self.assertTrue(self.test_partner.profile_complete)

    def test_partial_social_media(self):
        """Test que el perfil está incompleto con solo algunas redes"""
        self.test_partner.write({
            'facebook_url': 'https://facebook.com/test',
            'linkedin_url': 'https://linkedin.com/in/test',
        })
        self.assertFalse(self.test_partner.profile_complete)

    def test_social_urls_stored(self):
        """Test que las URLs se almacenan correctamente"""
        test_urls = {
            'facebook_url': 'https://facebook.com/johndoe',
            'linkedin_url': 'https://linkedin.com/in/johndoe',
            'twitter_url': 'https://twitter.com/johndoe',
        }

        self.test_partner.write(test_urls)

        for field, url in test_urls.items():
            self.assertEqual(getattr(self.test_partner, field), url)
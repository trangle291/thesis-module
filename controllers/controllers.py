# from odoo import http


# class Thesis(http.Controller):
#     @http.route('/thesis/thesis', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/thesis/thesis/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('thesis.listing', {
#             'root': '/thesis/thesis',
#             'objects': http.request.env['thesis.thesis'].search([]),
#         })

#     @http.route('/thesis/thesis/objects/<model("thesis.thesis"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('thesis.object', {
#             'object': obj
#         })


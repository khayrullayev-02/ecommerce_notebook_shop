# #
# #
# #
# # #######################################################
# #
# # # 2 chi dizayn
# #
# #
# # from rest_framework.renderers import BrowsableAPIRenderer
# # import random
# #
# # class FancyBrowsableAPIRenderer(BrowsableAPIRenderer):
# #     template = 'rest_framework/browsable_api.html'
# #
# #     # qat'iy ranglar
# #     BACKGROUND_COLORS = ['#000000', '#8B4513', '#1a1a1a', '#0b3d91']
# #
# #     def get_context(self, *args, **kwargs):
# #         context = super().get_context(*args, **kwargs)
# #
# #         # fon rangi har doim qat'iy
# #         bg_color = random.choice(self.BACKGROUND_COLORS)
# #         form_color = '#ffffff'  # har doim oq, kontrast uchun
# #
# #         # form dizayni
# #         context['form_style'] = (
# #             f'background-color:{form_color}; '
# #             f'border:2px solid #555555; '
# #             f'border-radius:20px; '
# #             f'padding:30px; '
# #             f'margin-bottom:20px; '
# #             f'max-width:500px; '
# #             f'margin-left:auto; margin-right:auto; '
# #             f'box-shadow:0 4px 8px rgba(0,0,0,0.2);'
# #         )
# #
# #         # submit tugma dizayni
# #         context['submit_style'] = (
# #             'background-color:#ff6f61; '
# #             'color:white; '
# #             'padding:15px 30px; '
# #             'border:none; '
# #             'border-radius:10px; '
# #             'cursor:pointer; '
# #             'font-size:16px; '
# #             'font-weight:bold; '
# #             'transition:0.3s;'
# #         )
# #
# #         # rasm preview
# #         context['img_style'] = (
# #             'max-width:250px; '
# #             'max-height:250px; '
# #             'margin:15px auto; '
# #             'display:block; '
# #             'border-radius:10px;'
# #         )
# #
# #         # pufak animatsiyasi
# #         context['extra_style'] = (
# #             f'body {{ background-color:{bg_color}; overflow-x:hidden; }} '
# #             '@keyframes bubble {0% {transform: translateY(0);} 100% {transform: translateY(-100vh);}} '
# #             '.bubble {position:absolute; bottom:-50px; width:20px; height:20px; '
# #             'background:rgba(255,255,255,0.5); border-radius:50%; animation:bubble 10s linear infinite;}'
# #         )
# #
# #         return context
# #
# #     def get_form_html(self, form, style=None):
# #         html = super().get_form_html(form)
# #
# #         # form va submit style qo‘shish
# #         html = html.replace('<form', f'<form style="{self.get_context()["form_style"]}"')
# #         html = html.replace('<input type="submit"', f'<input type="submit" style="{self.get_context()["submit_style"]}"')
# #
# #         # rasm style
# #         html = html.replace('<img', f'<img style="{self.get_context()["img_style"]}"')
# #
# #         # pufaklar
# #         bubble_html = ''.join([
# #             f'<div class="bubble" style="left:{random.randint(0,90)}vw; width:{random.randint(15,30)}px; height:{random.randint(15,30)}px;"></div>'
# #             for _ in range(15)
# #         ])
# #         html += f'<div style="position:fixed; top:0; left:0; width:100%; height:100%; pointer-events:none;">{bubble_html}</div>'
# #         html += f'<style>{self.get_context()["extra_style"]}</style>'
# #
# #         return html
#
#
# from rest_framework.renderers import BrowsableAPIRenderer
#
# class UltraStyledRenderer(BrowsableAPIRenderer):
#     """
#     DRF Browsable API uchun zamonaviy qora + neon rangli dizayn
#     """
#     def get_context(self, *args, **kwargs):
#         context = super().get_context(*args, **kwargs)
#         context['extra_style'] = """
#             body {
#                 background-color: #121212;
#                 color: #f5f5f5;
#                 font-family: 'Segoe UI', Tahoma, sans-serif;
#             }
#             a, .btn-primary {
#                 background-color: #ff5722 !important;
#                 border-color: #ff5722 !important;
#                 color: white !important;
#                 font-weight: bold;
#                 border-radius: 8px;
#                 transition: all 0.3s ease;
#             }
#             a:hover, .btn-primary:hover {
#                 background-color: #e64a19 !important;
#                 border-color: #e64a19 !important;
#             }
#             input, select, textarea {
#                 background-color: #1e1e1e;
#                 color: #ffffff;
#                 border: 1px solid #ff5722;
#                 border-radius: 6px;
#                 padding: 8px;
#                 width: 100%;
#             }
#             input:focus, select:focus, textarea:focus {
#                 border-color: #ff9800;
#                 outline: none;
#                 box-shadow: 0 0 5px #ff9800;
#             }
#             table {
#                 border-collapse: collapse;
#                 width: 100%;
#                 margin-top: 15px;
#             }
#             th, td {
#                 border: 1px solid #333;
#                 padding: 10px;
#                 text-align: left;
#             }
#             th {
#                 background-color: #ff5722;
#                 color: white;
#             }
#             tr:nth-child(even) {
#                 background-color: #1e1e1e;
#             }
#             tr:nth-child(odd) {
#                 background-color: #2c2c2c;
#             }
#             code, pre {
#                 background-color: #1e1e1e;
#                 color: #ff9800;
#                 padding: 4px;
#                 border-radius: 4px;
#             }
#             .navbar {
#                 background-color: #1e1e1e !important;
#                 border-bottom: 2px solid #ff5722;
#             }
#         """
#         return context
#
#
#

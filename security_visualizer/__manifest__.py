# Copyright 2026 KOBROS-TECH LTD (http://kobros-tech.com).
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

{
    "name": "Permissions & Access Rule Visualizer",
    "version": "16.0.1.0.0",
    "category": "Tools",
    "summary": "Visualize and debug Odoo security rules and access permissions",
    "author": "KOBROS-TECH LTD",
    "maintainers": ["kobros-tech"],
    "website": "https://github.com/kobros-tech/odoo_security_visualizer/tree/16.0",
    "license": "AGPL-3",
    "depends": [
        "base",
        "web",
    ],
    "data": [
        "security/ir.model.access.csv",
        "views/security_visualizer_views.xml",
        "views/security_visualizer_menus.xml",
    ],
    "assets": {
        "web.assets_backend": [
            "security_visualizer/static/src/**/*",
        ],
        "web.assets_unit_tests": [
            "security_visualizer/static/tests/**/*",
        ],
    },
    "installable": True,
    "application": True,
    "auto_install": False,
    "images": [
        "static/description/banner.png",
    ],
}

{
    "name": "Hroof KPIs",
    "version": "19.0.1.0.0",
    "depends": ["account", "web"],
    "data": ["views/dashboard.xml"],
    "assets": {"web.assets_backend": [
        "kpis_dashboard/static/src/dashboard.js",
        "kpis_dashboard/static/src/dashboard.xml",
        "kpis_dashboard/static/src/dashboard.scss",
    ]},
    "application": True,
    "license": "LGPL-3",
}

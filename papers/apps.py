from django.apps import AppConfig

class PapersConfig(AppConfig):
    default_auto_field = 'django_mongodb_backend.fields.ObjectIdAutoField'
    name = 'papers'

    def ready(self):
        import papers.signals

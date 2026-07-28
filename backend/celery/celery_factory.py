from celery import Celery, Task
from flask import Flask

import os

REDIS_HOST = os.getenv("REDIS_HOST", "localhost")

class CeleryConfig:
    broker_url = f"redis://{REDIS_HOST}:6379/0"
    result_backend = f"redis://{REDIS_HOST}:6379/0"
    timezone = 'Asia/Kolkata'

    



def celery_init_app(app: Flask) -> Celery:
    class FlaskTask(Task):
        def __call__(self, *args: object, **kwargs: object) -> object:
            with app.app_context():
                return self.run(*args, **kwargs)

    celery_app = Celery(app.name, task_cls=FlaskTask)
    celery_app.config_from_object(CeleryConfig)
    celery_app.set_default()
    app.extensions["celery"] = celery_app
    return celery_app
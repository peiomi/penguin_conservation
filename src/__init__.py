import os
from flask import Flask
from flask_migrate import Migrate
from .api.species import bp_species
from .api.penguins import bp_penguins
from .api.habitats import bp_habitats
from .api.biodiversity import bp_biodiversity
from .api.users import bp_users
from .api.posts import bp_posts

# https://flask.palletsprojects.com/en/2.0.x/patterns/appfactories/


def create_app(test_config=None):
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_mapping(
        SECRET_KEY='dev',
        SQLALCHEMY_DATABASE_URI='postgresql://postgres@pg:5432/penguin_conservation',
        SQLALCHEMY_TRACK_MODIFICATIONS=False,
        SQLALCHEMY_ECHO=True
    )

    if test_config is None:
        app.config.from_pyfile('config.py', silent=True)
    else:
        app.config.from_mapping(test_config)

    try:
        os.makedirs(app.instance_path)
    except OSError:
        pass

    from .models import db
    db.init_app(app)
    migrate = Migrate(app, db)

    app.register_blueprint(bp_habitats)
    app.register_blueprint(bp_penguins)
    app.register_blueprint(bp_species)
    app.register_blueprint(bp_biodiversity)
    app.register_blueprint(bp_users)
    app.register_blueprint(bp_posts)

    return app
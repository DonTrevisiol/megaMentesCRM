# app/__init__.py

from flask import Flask
import click
from .db import close_db, init_db
from werkzeug.security import generate_password_hash


def create_app():
    app = Flask(__name__, template_folder="../templates", static_folder="../static")
    app.config.from_object("config.Config")

    # IMPORTANTE: SECRET KEY
    app.secret_key = "clave_ultra_secreta_megamentes"

    from .routes import main
    app.register_blueprint(main)

    app.teardown_appcontext(close_db)

    @app.cli.command("init-db")
    def init_db_command():
        init_db()
        click.echo("Base de datos inicializada...")

    @app.cli.command("create-admin")
    @click.argument("username")
    @click.argument("password")
    def create_admin(username, password):
        db = init_db.__globals__['get_db']()
        hashed_password = generate_password_hash(password)

        db.execute(
            "INSERT INTO usuarios (username, password, rol) VALUES (?, ?, ?)",
            (username, hashed_password, "admin")
        )
        db.commit()

        click.echo(f"Usuario admin '{username}' creado correctamente.")

    return app


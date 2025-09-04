"""
Main application factory.
"""

from flask import Flask
from .routes.main import main
from .config.settings import DevelopmentConfig

def create_app(config=DevelopmentConfig):
    """
    Create and configure the Flask application.
    
    Args:
        config: Configuration class to use
        
    Returns:
        Flask: The configured Flask application
    """
    app = Flask(__name__, 
                static_folder='../static',
                template_folder='../templates')
    
    app.config.from_object(config)
    
    # Register blueprints
    app.register_blueprint(main)
    
    return app

if __name__ == '__main__':
    app = create_app()
    app.run()

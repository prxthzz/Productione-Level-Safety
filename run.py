"""
Application entry point.
Runs the Flask development server.
"""

from app import create_app
from app.config import config
import logging

if __name__ == '__main__':
    # Create app instance
    app = create_app()
    
    logger = logging.getLogger(__name__)
    
    logger.info(f"Starting Flask application in {config.FLASK_ENV} mode")
    logger.info(f"Server: {config.HOST}:{config.PORT}")
    
    try:
        # Run the development server
        app.run(
            host='0.0.0.0',
            port=config.PORT,
            debug=config.FLASK_DEBUG,
            use_reloader=config.FLASK_DEBUG
        )
    except Exception as e:
        logger.error(f"Error starting server: {e}")
        raise

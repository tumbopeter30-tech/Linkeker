from app import create_app
from app.services.schedule_service import init_scheduler
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Create app instance
app = create_app(os.getenv('FLASK_ENV', 'development'))

# Initialize scheduler
init_scheduler(app)

if __name__ == '__main__':
    app.run(
        host='0.0.0.0',
        port=5000,
        debug=True
    )

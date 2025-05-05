# MySQL Database Configuration

# Database credentials - Update these with your MySQL credentials
MYSQL_HOST = 'localhost'
MYSQL_USER = 'root'  # Replace with your MySQL username
MYSQL_PASSWORD = 'Chennai%407075'  # Replace with your MySQL password (if any)
MYSQL_DB = 'cafe_management'  # The database name to use
MYSQL_PORT = 3306  # Default MySQL port

# SQLAlchemy URI for MySQL connection
SQLALCHEMY_DATABASE_URI = f"mysql+mysqlconnector://{MYSQL_USER}:{MYSQL_PASSWORD}@{MYSQL_HOST}:{MYSQL_PORT}/{MYSQL_DB}"

# Debug and Secret Key settings
DEBUG = True
SECRET_KEY = 'your-secret-key-here'  # Replace with a strong secret key for production

# Construction Management System (CMS)

A full-stack web application designed to help house owners monitor construction progress remotely and communicate with contractors. Built with Flask, SQLite (MySQL supported), and Bootstrap 5.

## Prerequisites
- Python 3.8+

## Step-by-Step Instructions to Run the Project

1. **Clone or Navigate to the Project Directory**
   Ensure you are in the `construction_management_system` folder.

2. **Create a Virtual Environment (Recommended)**
   ```sh
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install Dependencies**
   ```sh
   pip install -r requirements.txt
   ```

4. **Database Configuration**
   - Out of the box, the application is configured to use **SQLite** inside the local directory (`sqlite:///cms.db`). You do not need any additional database software.
   - The Flask app automatically creates the database file (`cms.db`) and all tables (`users`, `projects`, etc.) on the first run.
   - *(Optional)* If you wish to use MySQL instead, set an environment variable `DATABASE_URL` with your connection string (e.g. `mysql+pymysql://user:password@localhost/cms_db`). A reference schema file is provided in `database/schema.sql`.

5. **Run the Application**
   ```sh
   python run.py
   ```
   The development server will start on `http://127.0.0.1:5000/`.

6. **Initial Setup (Admin User)**
   - Open your browser and go to [http://127.0.0.1:5000/register](http://127.0.0.1:5000/register).
   - Create an account and select the **Admin** role.
   - Log in with that account. You will be redirected to the Admin dashboard where you can add Contractors, House Owners, and Projects.

## Project Structure
- `app.py`: Main application initialization and configuration.
- `models/`: Contains SQLAlchemy database models.
- `routes/`: Contains blueprints for the Authentication, Admin, Contractor, and Owner functionalities.
- `templates/`: Contains HTML templates utilizing Bootstrap 5.
- `static/`: Contains static assets like custom CSS, JS, and image uploads.
- `config.py`: Centralized configuration variables.

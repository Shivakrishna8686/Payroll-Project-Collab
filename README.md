Payroll Project (Collaboration Repository)

Welcome to the team collaboration repository for the Payroll Project.

⚠️ Important Branch Rules

• Work only on the dev branch (or your own feature branch).
• Do NOT create or push to a main branch in this repository.

🚀 Getting Started (First-Time Setup)

1. Clone the repository and open the folder:bash
git clone https://github.com/Shivakrishna8686/Payroll-Project-Collab.git
cd Payroll-Project-Collab
Use code with caution.
2. Switch to the dev branch:bash
git checkout dev
Use code with caution.
3. Create and activate a virtual environment (Windows):powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
Use code with caution.
(If using Git Bash, run source venv/Scripts/activate instead.)
4. Install dependencies and run the Django server:bash
pip install django djangorestframework
cd Payroll
python manage.py migrate
python manage.py runserver
Use code with caution.

🔄 Daily Git Workflow (Uploading Your Changes)

Whenever you finish making changes and want to push them to GitHub, run these commands in order:
bash
# 1. Pull the latest team updates first
git pull origin dev

# 2. Stage and commit your changes
git add .
git commit -m "Describe your changes"

# 3. Push your updates to the dev branch
git push origin dev
Use code with caution.

📁 Project Structure

• Payroll/ — Main Django project and Calculations app
• Static/ — CSS, JavaScript, and static assets
• Templates/ — HTML templates

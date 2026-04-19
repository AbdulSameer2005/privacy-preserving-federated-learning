### Phase 1:

## Step 1— Create Virtual Environment
python -m venv ppmlfpl_env

### Step 2— Activate It
ppmlfpl_env\Scripts\activate

### Step 3 — Upgrade pip
python -m pip install --upgrade pip

### Step 5 — Install all packages


pip install -r requirements.txt

## Step 6 — Verify Django installed
python -m django --version
Should print: 4.2.11

### PHASE 2: 
### Step1: MySQL Database Setup
Open MySQL Workbench or MySQL command line and run:


sqlCREATE DATABASE ppmlfpl_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
CREATE USER 'ppmlfpl_user'@'localhost' IDENTIFIED BY 'Admin@1234';
GRANT ALL PRIVILEGES ON ppmlfpl_db.* TO 'ppmlfpl_user'@'localhost';
FLUSH PRIVILEGES;


## 🟦 PHASE 3: Final Steps — Run the Project

```

### Step 2 — Run migrations
```
python manage.py makemigrations
python manage.py migrate
```
#  PHASE 4 — DATASET GENERATION

python generate_dataset.py



### Step 4 — Make yourself admin
python manage.py shell
pythonfrom django.contrib.auth.models import User
from accounts.models import UserProfile

for user in User.objects.all():
    profile, created = UserProfile.objects.get_or_create(user=user)
    if user.is_superuser:
        profile.role = 'admin'
        profile.save()
        print(f"✅ {user.username} → admin")

exit()

### Create the superuser
python manage.py createsuperuser


### Final step: Run Server

python manage.py runserver





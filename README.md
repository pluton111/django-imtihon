# Shaxsiy Kundalik
Bu Django yordamida yaratilgan oddiy shaxsiy kundalik loyihasi.
## Talablar
- Python 3.x
- Git
## Loyihani yuklab olish
```bash
git clone <repository_url>
cd <repository_nomi>
```
## Virtual muhit yaratish
```bash
python3 -m venv venv
```
## Virtual muhitni yoqish
### macOS / Linux
```bash
source venv/bin/activate
```
### Windows (CMD)
```cmd
venv\Scripts\activate
```
### Windows (PowerShell)
```powershell
venv\Scripts\Activate.ps1
```
## Kerakli kutubxonalarni o'rnatish
```bash
pip install -r requirements.txt
```
## Migratsiyalarni bajarish
```bash
python manage.py migrate
```
## Superuser yaratish (ixtiyoriy)
```bash
python manage.py createsuperuser
```
## Serverni ishga tushirish
```bash
python manage.py runserver
```
Brauzerda oching:
```
http://127.0.0.1:8000/
```
Admin panel:
```
http://127.0.0.1:8000/admin/
```
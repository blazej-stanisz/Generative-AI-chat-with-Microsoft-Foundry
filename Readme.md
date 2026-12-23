## init
python -m venv .venv
.\.venv\Scripts\Activate.ps1
Get-Command python
pip freeze > requirements.txt
pip install python-dotenv

## project restore
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Get-Command python
az login --tenant <tenant_id>

## activate/deactivate
.\.venv\Scripts\Activate.ps1
deactivate
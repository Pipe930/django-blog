#!/usr/bin/env bash
set -e

# =============================
# Paths
# =============================
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
BASE_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"

cd "$BASE_DIR"

# =============================
# Virtual environment
# =============================
if [[ ! -d "env" ]]; then
    python3 -m venv env
fi

source env/bin/activate
pip install --upgrade pip
pip install -r requirements.txt

# =============================
# Ensure migrations folders
# =============================
create_migrations_dir() {
    local dir="$1/migrations"
    mkdir -p "$dir"
    touch "$dir/__init__.py"
}

create_migrations_dir "apps/posts"
create_migrations_dir "apps/roles"
create_migrations_dir "apps/users"
create_migrations_dir "apps/taxonomy"

# =============================
# Environment file
# =============================
ENV_FILE=".env"
touch "$ENV_FILE"

# =============================
# Database selection
# =============================
while true; do
    echo
    echo "--- Seleccione el tipo de base de datos ---"
    echo "1) SQLite"
    echo "2) MySQL"
    echo "3) PostgreSQL"
    read -rp "Opción: " opcion

    case "$opcion" in
        1) database="sqlite"; break ;;
        2) database="mysql"; break ;;
        3) database="postgresql"; break ;;
        *) echo "Opción inválida" ;;
    esac
done

echo "Base de datos seleccionada: $database"

python3 "$SCRIPT_DIR/select_databases.py" -db "$database"

# =============================
# Database credentials
# =============================
if [[ "$database" == "mysql" || "$database" == "postgresql" ]]; then
    read -rp "Nombre de la base de datos: " name_database
    read -rp "Contraseña de la base de datos: " password_database
    read -rp "Usuario de la base de datos (ENTER para default): " user_database

    if [[ -z "$user_database" ]]; then
        [[ "$database" == "mysql" ]] && user_database="root"
        [[ "$database" == "postgresql" ]] && user_database="postgres"
    fi
fi

# =============================
# Secret key
# =============================
echo
echo "Genera una SECRET_KEY en:"
echo "https://djecrety.ir"
read -rp 'SECRET_KEY (con comillas): ' secret_key

# =============================
# Write .env
# =============================
> "$ENV_FILE"

if [[ "$database" == "mysql" ]]; then
    cat <<EOF >> "$ENV_FILE"
NAME_DATABASE=$name_database
USER_DATABASE=$user_database
PASSWORD_DATABASE=$password_database
HOST_DATABASE=localhost
PORT_DATABASE=3306
EOF
fi

if [[ "$database" == "postgresql" ]]; then
    cat <<EOF >> "$ENV_FILE"
NAME_DATABASE=$name_database
USER_DATABASE=$user_database
PASSWORD_DATABASE=$password_database
HOST_DATABASE=localhost
PORT_DATABASE=5432
EOF
fi

echo "SECRET_KEY=$secret_key" >> "$ENV_FILE"

# =============================
# Django commands
# =============================
python manage.py makemigrations
python manage.py migrate
python manage.py load_defaults
python manage.py runserver
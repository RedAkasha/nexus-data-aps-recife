#!/bin/sh
set -e
mkdir -p /app/.streamlit
cat > /app/.streamlit/secrets.toml <<EOF
[credentials]
gestor = "${CRED_GESTOR}"
admin = "${CRED_ADMIN}"
EOF
exec streamlit run painel/app.py --server.address=0.0.0.0 --server.port=8501 --server.headless=true
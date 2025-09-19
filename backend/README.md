Create Virtual Env: `python3 -m venv .venv`
Activate venv: `source .venv/bin/activate`
Install dep: `pip install -r requirements.txt`

export LDFLAGS="-L/opt/homebrew/opt/openssl@3/lib"     
export CPPFLAGS="-I/opt/homebrew/opt/openssl@3/include" 
export PKG_CONFIG_PATH="/opt/homebrew/opt/openssl@3/lib/pkgconfig" 
pip install psycopg2-binary
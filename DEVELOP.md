# Heldenreisen-Netzwerk IT - Automatisisierte Rechnungsstellung 
HINWEISE FÜR ENTWICKLER.
Bei Fragen, gerne Beni fragen.

Don't forget `.venv\Scripts\activate || .venv\Scripts\Activate.ps1`.

## Installation und Update
### Windows & Linux
```bash
git clone git@github.com:beijn/heldenIT.git
cd heldenIT

python -m venv .venv
.venv\Scripts\activate || .venv\Scripts\Activate.ps1

#### Zum updaten nur noch das folgende ausführen: 
pip install --upgrade -r requirements.txt
```

### Compile 
```bash
python -m nuitka --onefile --msvc=latest main.py  # --windows-console-mode=attach
```

## Profiling
```bash
python -m cProfile -o PROFILE.prof main.py
snakeviz .\PROFILE.prof
```
(install with `python -m pip install snakeviz`)

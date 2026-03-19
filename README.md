# Studio Toolkit

Automações práticas para workflow de produção audiovisual e publicidade.
Cinco ferramentas, zero dependências externas, zero conexão de rede.

Disponível para **Windows** e **macOS**.

---

## Escolha sua plataforma

| | Windows | macOS |
|---|---|---|
| **Pasta** | [`/windows`](./windows) | [`/macos`](./macos) |
| **Abrir tutorial** | `ABRIR_TUTORIAL.bat` | `ABRIR_TUTORIAL.sh` |
| **Rodar** | `python script.py` | `python3 script.py` |
| **Compilar** | `pyinstaller --onefile --windowed` | `pyinstaller --onefile --windowed --target-arch arm64` |

---

## As ferramentas

| # | Nome | O que faz |
|---|---|---|
| 01 | **Project Builder** | Cria estrutura de pastas do projeto em um clique |
| 02 | **File Renamer** | Renomeia arquivos em lote com padrão configurável |
| 03 | **Delivery Packager** | Empacota finals: renomeia + ZIP + checksum SHA-256 |
| 04 | **Asset Inventory** | Gera relatório HTML de todos os assets do projeto |
| 05 | **Folder Watcher** | Monitora pasta e classifica arquivos por tipo automaticamente |

---

## Início rápido

```bash
git clone https://github.com/chillithebillis/studio-toolkit.git
cd studio-toolkit

# Windows
cd windows
python 01_project_builder/project_builder.py

# macOS
cd macos
python3 01_project_builder/project_builder.py
```

Sem `pip install`. Usa apenas a biblioteca padrão do Python.

---

## Requisitos

- **Python 3.10+** — [python.org/downloads](https://www.python.org/downloads/)
- Windows: marcar **"Add Python to PATH"** na instalação
- macOS: `brew install python@3.12` ou baixar do python.org

---

## Segurança

Zero conexão de rede · acesso limitado à pasta selecionada · código auditável · sem telemetria · apenas stdlib Python · checksums SHA-256

Cada ferramenta tem um botão **🔒 Segurança** que exibe o detalhamento completo do que faz, o que não faz e as proteções implementadas.

---

## Contribuindo

Issues e PRs são bem-vindos. Se adaptar para o seu estúdio, compartilha de volta.

---

*Studio Toolkit v1.0 · chillibillis*

# Studio Toolkit — macOS

Versão macOS das automações de workflow para produção audiovisual e publicidade.
Mesmas cinco ferramentas da versão Windows, adaptadas para rodar nativamente no Mac.

---

## O que tem aqui

| # | Ferramenta | O que faz |
|---|---|---|
| 01 | **Project Builder** | Cria a estrutura de pastas do projeto com um clique |
| 02 | **File Renamer** | Renomeia arquivos em lote com padrão de nomenclatura configurável |
| 03 | **Delivery Packager** | Empacota finals para entrega — renomeia + ZIP + checksum SHA-256 |
| 04 | **Asset Inventory** | Gera relatório HTML navegável de todos os assets do projeto |
| 05 | **Folder Watcher** | Monitora uma pasta e classifica arquivos por tipo automaticamente |

---

## Pré-requisito

**Python 3.10+** — instale pelo site oficial ou pelo Homebrew:

```bash
# Via Homebrew (recomendado)
brew install python@3.12

# Ou baixe em python.org/downloads
# Versão macOS universal (funciona em Intel e Apple Silicon)
```

Verifique a instalação:
```bash
python3 --version
```

---

## Rodar as ferramentas

```bash
# Clone o repositório
git clone https://github.com/chillithebillis/studio-toolkit.git
cd studio-toolkit/studio_toolkit_mac

# Rode qualquer ferramenta
python3 01_project_builder/project_builder.py
python3 02_file_renamer/file_renamer.py
python3 03_delivery_packager/delivery_packager.py
python3 04_asset_inventory/asset_inventory.py
python3 05_folder_watcher/folder_watcher.py
```

Sem `pip install`, sem dependências externas. Usa só a biblioteca padrão do Python.

**Nota tkinter no macOS:** o Python do Homebrew e o do python.org já vêm com tkinter. Se aparecer o erro `ModuleNotFoundError: No module named 'tkinter'`, instale via Homebrew:
```bash
brew install python-tk@3.12
```

---

## Compilar para app macOS (.app)

```bash
pip3 install pyinstaller

# Exemplo — Project Builder:
cd 01_project_builder
pyinstaller --onefile --windowed --target-arch arm64 --name "ProjectBuilder" project_builder.py
# O app fica em dist/ProjectBuilder

# Para distribuir em máquinas Intel também (universal binary):
pyinstaller --onefile --windowed --target-arch universal2 --name "ProjectBuilder" project_builder.py
```

**Aviso de segurança do macOS:** apps compilados com PyInstaller não são assinados. Na primeira abertura, o macOS pode bloquear. Para liberar:
`System Settings → Privacy & Security → Open Anyway`

Ou via terminal:
```bash
xattr -d com.apple.quarantine dist/ProjectBuilder
```

---

## Diferenças em relação à versão Windows

| | Windows | macOS |
|---|---|---|
| Abrir pasta/arquivo | `os.startfile()` | `subprocess.Popen(['open', ...])` |
| Abrir config no editor | `os.startfile()` | `open` (abre no editor padrão) |
| Fonte da UI | Segoe UI | Helvetica Neue |
| Launcher tutorial | `.bat` | `.sh` |
| Compilar | `pyinstaller --onefile --windowed` | `--target-arch arm64` ou `universal2` |
| INBOX padrão | `C:\Inbox` | `~/INBOX` |

---

## Configuração

Cada ferramenta usa um arquivo `.ini` na mesma pasta. Criado automaticamente na primeira execução, editável em qualquer editor de texto.

```
config.ini            → Project Builder — tipos de projeto e pastas
renamer_config.ini    → File Renamer — padrão de nomenclatura
packager_config.ini   → Delivery Packager — extensões e ZIP
watcher_config.ini    → Folder Watcher — regras de classificação
```

---

## Segurança

- Zero conexão de rede — nenhum script importa `socket`, `urllib` ou `requests`
- Acesso limitado à pasta que você seleciona
- Código auditável — arquivos `.py` abertos em qualquer editor
- Checksums SHA-256 (padrão indústria para verificação de integridade)
- Sem telemetria, sem analytics, sem logs externos
- Apenas stdlib Python — zero dependências de terceiros

---

## Contribuindo

Issues e PRs são bem-vindos. Se adaptar para o seu estúdio, compartilha de volta.

---

*Studio Toolkit v1.0 · macOS · chillibillis*

# Studio Toolkit

Pequenas automações para quem trabalha com produção audiovisual, publicidade e conteúdo. Nasceu da necessidade de resolver problemas repetitivos do dia a dia — nomear arquivos, criar pastas de projeto, empacotar entregas — sem depender de software externo ou assinatura.

Tudo roda local, zero rede, zero coleta de dados. Código aberto, auditável, modificável.

---

## O que tem aqui

| # | Ferramenta | O que faz |
|---|---|---|
| 01 | **Project Builder** | Cria a estrutura de pastas do projeto com um clique |
| 02 | **File Renamer** | Renomeia arquivos em lote com padrão de nomenclatura configurável |
| 03 | **Delivery Packager** | Empacota finals para entrega — renomeia + ZIP + checksum SHA-256 |
| 04 | **Asset Inventory** | Gera relatório HTML navegável de todos os assets do projeto |
| 05 | **Folder Watcher** | Monitora uma pasta e classifica arquivos por tipo automaticamente |

Cada ferramenta tem interface gráfica (tkinter), arquivo de configuração `.ini` editável no Bloco de Notas, e pode ser compilada em `.exe` para rodar sem Python instalado.

---

## Por que isso existe

Produtoras têm fluxos caóticos. Arquivos com nomes aleatórios, pastas criadas no improviso, entregas sem checksums, ingestão de cartão sem classificação. Essas cinco ferramentas não resolvem tudo, mas resolvem o que mais atrasa.

A ideia não é substituir sistemas robustos — é ser o canivete suíço que qualquer pessoa da equipe consegue usar sem treinamento.

---

## Começando

**Pré-requisito:** Python 3.10+ — [python.org/downloads](https://www.python.org/downloads/)
Na instalação do Python, marque **"Add Python to PATH"**.

```bash
# Clone o repositório
git clone https://github.com/seu-usuario/studio-toolkit.git
cd studio-toolkit

# Rode qualquer ferramenta diretamente
python 01_project_builder/project_builder.py
python 02_file_renamer/file_renamer.py
python 03_delivery_packager/delivery_packager.py
python 04_asset_inventory/asset_inventory.py
python 05_folder_watcher/folder_watcher.py
```

Sem `pip install`, sem `requirements.txt`. Usa só a biblioteca padrão do Python.

---

## Compilar para .exe

Se quiser distribuir para a equipe sem que precisem instalar o Python:

```bash
pip install pyinstaller

# Exemplo para o Project Builder:
cd 01_project_builder
pyinstaller --onefile --windowed --name "ProjectBuilder" project_builder.py
# O .exe fica em dist/ProjectBuilder.exe
```

Repita o processo para cada ferramenta. Copie o `.exe` junto com o `.ini` correspondente — o `.ini` guarda as configurações e pode ser editado no Bloco de Notas.

---

## Configuração

Cada ferramenta lê um arquivo `.ini` na mesma pasta. Se o arquivo não existir, é criado automaticamente com valores padrão.

```
config.ini            → tipos de projeto e estruturas de pasta
renamer_config.ini    → padrão de nomenclatura e tokens
packager_config.ini   → onde buscar finals, extensões, ZIP
watcher_config.ini    → regras de classificação por extensão
```

Edite no Bloco de Notas (ou qualquer editor de texto). As mudanças aplicam na próxima execução — sem reiniciar, sem recompilar.

---

## Segurança

Algumas perguntas que surgem naturalmente ao usar uma ferramenta assim em ambiente corporativo:

- **Faz chamadas de rede?** Não. Nenhum dos scripts importa `socket`, `urllib`, `requests` ou qualquer biblioteca de rede.
- **Coleta dados de uso?** Não. Sem telemetria, sem analytics, sem logs externos.
- **Acessa arquivos fora da pasta do projeto?** Não. Cada ferramenta opera só dentro da pasta que você seleciona.
- **O código é auditável?** Sim. São arquivos `.py` — abra em qualquer editor e leia linha a linha.

Os checksums de entrega usam **SHA-256** (padrão da indústria, usado em cinema DCP e distribuição digital), não MD5.

---

## Tipos de projeto suportados

`FILME` `SOCIAL` `MOTION` `STILL` `OOH` `BRANDING` `MUSIC_VIDEO` `LIVE` `INSTALACAO` `EVENTO` `PODCAST`

Cada tipo tem sua estrutura de pastas própria, configurável no `config.ini`.

---

## Contribuindo

Qualquer sugestão, bug ou melhoria é bem-vinda. Abre uma issue ou um PR — não tem cerimônia.

Se você adaptar para o workflow do seu estúdio, seria legal compartilhar de volta. O objetivo é que isso evolua junto com quem usa.

---

## Licença

MIT — use, modifique, distribua. Crédito é apreciado mas não obrigatório.

---

*Studio Toolkit v1.0 · chillibillis*
*Feito para uso interno — e agora aberto para quem quiser.*

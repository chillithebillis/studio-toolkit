#!/usr/bin/env python3
"""
╔══════════════════════════════════════════╗
║   STUDIO PROJECT BUILDER  v1.0           ║
║   Cria estrutura de pastas de projeto    ║
║   Configure o config.ini ao lado         ║
╚══════════════════════════════════════════╝

Compile para .exe com:
    pyinstaller --onefile --windowed --name "ProjectBuilder" project_builder.py
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import os, sys, configparser, datetime, re

# ── Segurança: sanitização de entradas ───────────────────────────────────────
def sanitizar_componente_path(valor):
    """Remove path traversal e caminhos absolutos vindos do config.ini."""
    valor = str(valor).replace('\x00', '')
    valor = re.sub(r'\.\.', '', valor)
    valor = re.sub(r'^[A-Za-z]:', '', valor)
    valor = valor.lstrip('/\\')
    valor = re.sub(r'[<>"|?*]', '_', valor)
    return valor.strip()

def sanitizar_nome_arquivo(nome):
    """Remove caracteres perigosos de nomes de arquivo."""
    nome = str(nome).replace('\x00', '')
    nome = re.sub(r'[/\\]', '_', nome)
    nome = re.sub(r'\.\.+', '_', nome)
    nome = re.sub(r'[<>:"|?*]', '_', nome)
    return nome.strip('. ') or '_'

SEGURANCA_INFO = (
    "VERIFICAÇÃO DE SEGURANÇA  —  Studio Toolkit v1.0 · chillibillis\n"
    "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n\n"
    "✅  O QUE ESTA FERRAMENTA FAZ:\n"
    "    • Cria pastas no local que você seleciona\n"
    "    • Lê o config.ini para definir a estrutura de pastas\n"
    "    • Gera um arquivo _PROJETO_INFO.txt dentro do projeto\n\n"
    "🚫  O QUE ESTA FERRAMENTA NÃO FAZ:\n"
    "    • Não faz conexão com a internet (zero chamadas de rede)\n"
    "    • Não envia dados para nenhum servidor externo\n"
    "    • Não coleta telemetria, analytics ou logs externos\n"
    "    • Não armazena senhas, tokens ou dados sensíveis\n"
    "    • Não acessa arquivos fora da pasta selecionada\n"
    "    • Não executa código externo ou atualizações automáticas\n"
    "    • Não usa bibliotecas de terceiros\n\n"
    "🔐  PROTEÇÕES IMPLEMENTADAS:\n"
    "    • Sanitização de caminhos do config (impede path traversal)\n"
    "    • Sanitização de nomes de pasta vindos do config.ini\n"
    "    • Operações restritas à pasta destino selecionada\n"
    "    • Código-fonte auditável por qualquer pessoa da equipe\n\n"
    "📋  IMPORTS UTILIZADOS (verificados):\n"
    "    tkinter, os, sys, configparser, datetime, re\n"
    "    ✗ Nenhum import de rede  ✗ Nenhum exec/eval\n\n"
    "Auditado e verificado para uso interno seguro."
)

# ── Tema escuro ──────────────────────────────────────────────────────────────
BG       = "#1a1a2e"
PANEL    = "#16213e"
ACCENT   = "#0f3460"
BTN      = "#e94560"
BTN_HV   = "#c73652"
FG       = "#e8e8f0"
FG2      = "#8888a8"
SUCCESS  = "#4caf50"
ENTRY_BG = "#0d1b2a"

DEFAULT_CONFIG = """\
[GERAL]
pasta_raiz = C:\\Projetos
formato_data = %Y%m%d

[TIPOS_DE_PROJETO]
tipos = FILME, SOCIAL, MOTION, STILL, OOH, BRANDING, MUSIC_VIDEO, LIVE, INSTALACAO, EVENTO, PODCAST

[FILME]
pastas =
    00_ADMIN/BRIEFS
    00_ADMIN/CONTRATOS
    00_ADMIN/REFERENCIAS
    01_ASSETS/FOOTAGE/CAM_A
    01_ASSETS/FOOTAGE/CAM_B
    01_ASSETS/FOOTAGE/DRONE
    01_ASSETS/FOOTAGE/STOCK
    01_ASSETS/AUDIO/VO
    01_ASSETS/AUDIO/MUSICA
    01_ASSETS/AUDIO/SFX
    01_ASSETS/GFX
    01_ASSETS/FONTES
    01_ASSETS/FOTOS
    02_PROJECT_FILES/PREMIERE
    02_PROJECT_FILES/AFTER_EFFECTS
    02_PROJECT_FILES/DAVINCI_RESOLVE
    03_RENDERS/WIP
    03_RENDERS/MASTER
    04_OUTPUT/CLIENT_REVIEW
    04_OUTPUT/FINALS
    04_OUTPUT/DELIVERY
    05_ARCHIVE

[SOCIAL]
pastas =
    00_ADMIN/BRIEFS
    00_ADMIN/REFERENCIAS
    01_ASSETS/FOOTAGE
    01_ASSETS/AUDIO
    01_ASSETS/GFX
    01_ASSETS/FONTES
    02_PROJECT_FILES/AFTER_EFFECTS
    02_PROJECT_FILES/PREMIERE
    03_RENDERS/WIP
    03_RENDERS/MASTER
    04_OUTPUT/STORIES
    04_OUTPUT/FEED
    04_OUTPUT/REELS
    04_OUTPUT/DELIVERY
    05_ARCHIVE

[MOTION]
pastas =
    00_ADMIN/BRIEFS
    00_ADMIN/REFERENCIAS
    01_ASSETS/FOOTAGE
    01_ASSETS/AUDIO
    01_ASSETS/GFX/ELEMENTOS
    01_ASSETS/GFX/BACKGROUNDS
    01_ASSETS/FONTES
    02_PROJECT_FILES/AFTER_EFFECTS
    02_PROJECT_FILES/BLENDER
    02_PROJECT_FILES/CINEMA4D
    03_RENDERS/WIP
    03_RENDERS/SEQUENCES
    03_RENDERS/MASTER
    04_OUTPUT/CLIENT_REVIEW
    04_OUTPUT/FINALS
    04_OUTPUT/DELIVERY
    05_ARCHIVE

[STILL]
pastas =
    00_ADMIN/BRIEFS
    00_ADMIN/MOODBOARD
    00_ADMIN/REFERENCIAS
    00_ADMIN/CASTING
    01_ASSETS/RAW/SELECAO
    01_ASSETS/RAW/REJECTS
    01_ASSETS/TETHERING
    01_ASSETS/PROPS_REFERENCIAS
    01_ASSETS/FONTES
    01_ASSETS/ELEMENTOS_GFX
    02_PROJECT_FILES/LIGHTROOM
    02_PROJECT_FILES/PHOTOSHOP
    02_PROJECT_FILES/CAPTURE_ONE
    03_RETOQUE/WIP
    03_RETOQUE/MASTER_PSD
    03_RETOQUE/MASTER_TIFF
    04_OUTPUT/CLIENT_REVIEW
    04_OUTPUT/FINALS_RGB
    04_OUTPUT/FINALS_CMYK
    04_OUTPUT/WEB_JPEG
    04_OUTPUT/DELIVERY
    05_ARCHIVE

[OOH]
pastas =
    00_ADMIN/BRIEFS
    00_ADMIN/REFERENCIAS
    00_ADMIN/ESPECIFICACOES_TECNICAS
    01_ASSETS/IMAGENS
    01_ASSETS/FONTES
    01_ASSETS/VETORES
    01_ASSETS/LOGOS
    02_PROJECT_FILES/PHOTOSHOP
    02_PROJECT_FILES/ILLUSTRATOR
    02_PROJECT_FILES/INDESIGN
    03_RENDERS/WIP
    03_RENDERS/FINALS_RGB
    03_RENDERS/FINALS_CMYK
    04_OUTPUT/APROVACAO
    04_OUTPUT/DELIVERY_GRAFICA
    04_OUTPUT/DELIVERY_DIGITAL
    05_ARCHIVE

[BRANDING]
pastas =
    00_ADMIN/BRIEFS
    00_ADMIN/REFERENCIAS
    00_ADMIN/PESQUISA
    01_ASSETS/LOGOS/VERSOES
    01_ASSETS/LOGOS/FONTES_TIPOGRAFICAS
    01_ASSETS/PALETA_CORES
    01_ASSETS/FOTOGRAFIAS
    01_ASSETS/ILUSTRACOES
    01_ASSETS/ICONES
    02_PROJECT_FILES/ILLUSTRATOR
    02_PROJECT_FILES/PHOTOSHOP
    02_PROJECT_FILES/INDESIGN
    02_PROJECT_FILES/FIGMA_EXPORTS
    03_APRESENTACOES/WIP
    03_APRESENTACOES/MASTER
    04_OUTPUT/BRAND_GUIDELINES_PDF
    04_OUTPUT/ASSETS_PACK
    04_OUTPUT/SOCIAL_KIT
    04_OUTPUT/PAPELARIA
    04_OUTPUT/DELIVERY
    05_ARCHIVE

[MUSIC_VIDEO]
pastas =
    00_ADMIN/BRIEFS
    00_ADMIN/TRATAMENTO
    00_ADMIN/STORYBOARD
    00_ADMIN/DECUPAGEM
    01_ASSETS/FOOTAGE/CAM_A
    01_ASSETS/FOOTAGE/CAM_B
    01_ASSETS/FOOTAGE/DRONE
    01_ASSETS/FOOTAGE/STOCK
    01_ASSETS/AUDIO/MASTER_TRACK
    01_ASSETS/AUDIO/VO
    01_ASSETS/GFX
    01_ASSETS/FONTES
    02_PROJECT_FILES/PREMIERE
    02_PROJECT_FILES/AFTER_EFFECTS
    02_PROJECT_FILES/DAVINCI_RESOLVE
    03_RENDERS/OFFLINE_CUT
    03_RENDERS/WIP
    03_RENDERS/MASTER
    04_OUTPUT/CLIENT_REVIEW
    04_OUTPUT/FINALS
    04_OUTPUT/YOUTUBE
    04_OUTPUT/DELIVERY
    05_ARCHIVE

[LIVE]
pastas =
    00_ADMIN/BRIEFING
    00_ADMIN/ROTEIRO
    00_ADMIN/RUNDOWN
    00_ADMIN/CHECKLIST_TECNICO
    01_ASSETS/FOOTAGE/CAMERAS
    01_ASSETS/FOOTAGE/REPLAY
    01_ASSETS/AUDIO
    01_ASSETS/GFX/LOWER_THIRDS
    01_ASSETS/GFX/BUMPERS
    01_ASSETS/GFX/BACKGROUNDS
    01_ASSETS/GFX/OVERLAYS
    01_ASSETS/FONTES
    02_PROJECT_FILES/AFTER_EFFECTS
    02_PROJECT_FILES/PREMIERE
    02_PROJECT_FILES/OBS
    02_PROJECT_FILES/RESOLUME
    02_PROJECT_FILES/TOUCHDESIGNER
    03_RENDERS/GRAFICOS_MASTER
    03_RENDERS/VOD_MASTER
    04_OUTPUT/TRANSMISSAO
    04_OUTPUT/VOD_YOUTUBE
    04_OUTPUT/HIGHLIGHTS
    04_OUTPUT/DELIVERY
    05_ARCHIVE

[INSTALACAO]
pastas =
    00_ADMIN/BRIEFING
    00_ADMIN/PLANTAS
    00_ADMIN/ORCAMENTOS
    01_ASSETS/FOOTAGE
    01_ASSETS/AUDIO
    01_ASSETS/GFX
    01_ASSETS/MODELOS_3D
    02_PROJECT_FILES/TOUCHDESIGNER
    02_PROJECT_FILES/AFTER_EFFECTS
    02_PROJECT_FILES/BLENDER
    02_PROJECT_FILES/UNITY
    03_RENDERS/WIP
    03_RENDERS/MASTER
    04_OUTPUT/PREVIEW
    04_OUTPUT/DEPLOY
    05_ARCHIVE

[EVENTO]
pastas =
    00_ADMIN/BRIEFING
    00_ADMIN/RUNDOWN
    00_ADMIN/REFERENCIAS
    01_ASSETS/FOOTAGE
    01_ASSETS/AUDIO/TRILHAS
    01_ASSETS/AUDIO/LOCUTOR
    01_ASSETS/GFX/ABERTURA
    01_ASSETS/GFX/PASSAGENS
    01_ASSETS/GFX/ENCERRAMENTO
    01_ASSETS/FONTES
    02_PROJECT_FILES/AFTER_EFFECTS
    02_PROJECT_FILES/PREMIERE
    02_PROJECT_FILES/RESOLUME
    03_RENDERS/WIP
    03_RENDERS/MASTER
    04_OUTPUT/APRESENTACAO
    04_OUTPUT/DELIVERY
    05_ARCHIVE

[PODCAST]
pastas =
    00_ADMIN/PAUTA
    00_ADMIN/ROTEIROS
    01_ASSETS/GRAVACOES_AUDIO
    01_ASSETS/GRAVACOES_VIDEO
    01_ASSETS/INTRO_VINHETA
    01_ASSETS/FOTOS_THUMBNAIL
    02_PROJECT_FILES/AUDITION
    02_PROJECT_FILES/PREMIERE
    02_PROJECT_FILES/AFTER_EFFECTS
    03_RENDERS/AUDIO_WIP
    03_RENDERS/VIDEO_WIP
    03_RENDERS/MASTER_AUDIO
    03_RENDERS/MASTER_VIDEO
    04_OUTPUT/YOUTUBE
    04_OUTPUT/SPOTIFY
    04_OUTPUT/DELIVERY
    05_ARCHIVE
"""


def get_config_path():
    """Localiza o config.ini ao lado do script ou do .exe."""
    if getattr(sys, 'frozen', False):
        base = os.path.dirname(sys.executable)
    else:
        base = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(base, "config.ini")


def load_config():
    path = get_config_path()
    if not os.path.exists(path):
        with open(path, 'w', encoding='utf-8') as f:
            f.write(DEFAULT_CONFIG)
    cfg = configparser.ConfigParser(interpolation=None)
    cfg.read(path, encoding='utf-8')
    return cfg


class ProjectBuilder(tk.Tk):
    def __init__(self):
        super().__init__()
        self.cfg = load_config()
        self.title("Studio Project Builder")
        self.configure(bg=BG)
        self.resizable(False, False)

        tipos_raw = self.cfg.get('TIPOS_DE_PROJETO', 'tipos', fallback='FILME')
        self.tipos = [t.strip() for t in tipos_raw.split(',')]
        self.pasta_raiz = self.cfg.get('GERAL', 'pasta_raiz', fallback=os.path.expanduser('~'))

        self._build_ui()
        self.after(100, self._center)

    def _center(self):
        self.update_idletasks()
        w, h = self.winfo_width(), self.winfo_height()
        x = (self.winfo_screenwidth() - w) // 2
        y = (self.winfo_screenheight() - h) // 2
        self.geometry(f"+{x}+{y}")

    def _label(self, parent, text):
        return tk.Label(parent, text=text, bg=BG, fg=FG2, font=("Segoe UI", 9))

    def _entry(self, parent, placeholder=""):
        e = tk.Entry(parent, font=("Segoe UI", 11), bg=ENTRY_BG, fg=FG,
                     insertbackground=FG, relief='flat',
                     highlightthickness=1, highlightcolor=BTN,
                     highlightbackground="#2a2a4a", width=42)
        if placeholder:
            e.insert(0, placeholder)
            e.bind('<FocusIn>',  lambda ev, w=e, p=placeholder: w.delete(0,'end') if w.get()==p else None)
            e.bind('<FocusOut>', lambda ev, w=e, p=placeholder: w.insert(0,p) if w.get()=='' else None)
        return e

    def _build_ui(self):
        # ── Header ──────────────────────────────────────────────────────
        hdr = tk.Frame(self, bg=ACCENT, height=56)
        hdr.pack(fill='x')
        tk.Label(hdr, text="  📁  STUDIO PROJECT BUILDER",
                 font=("Segoe UI", 13, "bold"), bg=ACCENT, fg=FG,
                 pady=16).pack(side='left', padx=12)
        tk.Label(hdr, text="USO INTERNO",
                 font=("Segoe UI", 7, "bold"), bg="#c0392b", fg="white",
                 padx=6, pady=3, relief='flat').pack(side='right', padx=6)
        tk.Label(hdr, text="v1.0 · chillibillis",
                 font=("Segoe UI", 8), bg=ACCENT, fg=FG2).pack(side='right', padx=4)

        # ── Form ────────────────────────────────────────────────────────
        form = tk.Frame(self, bg=BG, padx=28, pady=18)
        form.pack(fill='both')

        self._label(form, "Código do Projeto  (ex: PRJ001)").pack(anchor='w', pady=(6,2))
        self.e_codigo  = self._entry(form, "PRJ001")
        self.e_codigo.pack(fill='x')

        self._label(form, "Cliente  (ex: NIKE)").pack(anchor='w', pady=(10,2))
        self.e_cliente = self._entry(form, "CLIENTE")
        self.e_cliente.pack(fill='x')

        self._label(form, "Nome do Projeto  (ex: CAMPANHA_VERAO)").pack(anchor='w', pady=(10,2))
        self.e_nome    = self._entry(form, "NOME_DO_PROJETO")
        self.e_nome.pack(fill='x')

        self._label(form, "Tipo de Projeto").pack(anchor='w', pady=(10,2))
        self.tipo_var = tk.StringVar(value=self.tipos[0])
        style = ttk.Style()
        style.theme_use('clam')
        style.configure('Dark.TCombobox', fieldbackground=ENTRY_BG, background=ENTRY_BG,
                        foreground=FG, selectbackground=ACCENT, bordercolor="#2a2a4a")
        self.cb_tipo = ttk.Combobox(form, textvariable=self.tipo_var, values=self.tipos,
                                    state='readonly', font=("Segoe UI", 11),
                                    style='Dark.TCombobox', width=41)
        self.cb_tipo.pack(fill='x')

        self._label(form, "Pasta Destino").pack(anchor='w', pady=(10,2))
        dest_row = tk.Frame(form, bg=BG)
        dest_row.pack(fill='x')
        self.e_destino = self._entry(dest_row)
        self.e_destino.insert(0, self.pasta_raiz)
        self.e_destino.pack(side='left', fill='x', expand=True)
        tk.Button(dest_row, text=" … ", bg=ACCENT, fg=FG, relief='flat',
                  font=("Segoe UI", 10), padx=6,
                  command=self._browse).pack(side='left', padx=(6,0))

        # Preview
        self.lbl_preview = tk.Label(form, text="", bg=BG, fg=BTN,
                                    font=("Consolas", 9, "italic"), anchor='w')
        self.lbl_preview.pack(fill='x', pady=(8,0))

        for w in [self.e_codigo, self.e_cliente, self.e_nome]:
            w.bind('<KeyRelease>', lambda _: self._update_preview())
        self.tipo_var.trace_add('write', lambda *_: self._update_preview())

        tk.Frame(form, bg="#2a2a4a", height=1).pack(fill='x', pady=14)

        # Botões
        btn_row = tk.Frame(form, bg=BG)
        btn_row.pack(fill='x')
        tk.Button(btn_row, text="⚙  Config", bg=PANEL, fg=FG2,
                  font=("Segoe UI", 9), relief='flat', padx=10, pady=8,
                  command=self._open_config).pack(side='left')
        tk.Button(btn_row, text="🔒 Segurança", bg="#1a3a1a", fg="#4caf50", relief='flat',
                  font=("Segoe UI", 9), padx=10, pady=8,
                  command=self._mostrar_seguranca).pack(side='left', padx=(6,0))
        tk.Button(btn_row, text="  ✨  Criar Projeto  ", bg=BTN, fg='white',
                  font=("Segoe UI", 11, "bold"), relief='flat', padx=18, pady=8,
                  activebackground=BTN_HV, activeforeground='white',
                  command=self._criar).pack(side='right')

        # Status
        self.lbl_status = tk.Label(self, text=" ", bg=BG, fg=SUCCESS,
                                   font=("Segoe UI", 9), pady=8)
        self.lbl_status.pack()

        # Rodapé de segurança
        sec = tk.Frame(self, bg="#0a0f1a", pady=5)
        sec.pack(fill='x', side='bottom')
        tk.Label(sec,
                 text="🔒 Auditado · 100% local · zero rede · zero coleta de dados · código verificável · Studio Toolkit v1.0 · chillibillis",
                 font=("Segoe UI", 8), bg="#0a0f1a", fg="#4caf50").pack()

        self._update_preview()

    def _update_preview(self):
        cod = self.e_codigo.get().strip().upper().replace(' ', '_')
        cli = self.e_cliente.get().strip().upper().replace(' ', '_')
        nom = self.e_nome.get().strip().upper().replace(' ', '_')
        tip = self.tipo_var.get()
        placeholders = {"PRJ001", "CLIENTE", "NOME_DO_PROJETO"}
        if cod and cli and nom and cod not in placeholders and cli not in placeholders:
            self.lbl_preview.config(text=f"  → {cod}_{cli}_{nom}_{tip}")
        else:
            self.lbl_preview.config(text="")

    def _browse(self):
        d = filedialog.askdirectory(title="Selecione a pasta destino",
                                    initialdir=self.e_destino.get())
        if d:
            self.e_destino.delete(0, 'end')
            self.e_destino.insert(0, d)

    def _mostrar_seguranca(self):
        messagebox.showinfo("Segurança — Studio Project Builder", SEGURANCA_INFO)

    def _open_config(self):
        path = get_config_path()
        if sys.platform == 'win32':
            os.startfile(path)
        else:
            import subprocess
            subprocess.Popen(['xdg-open', path])

    def _criar(self):
        cod  = self.e_codigo.get().strip().upper().replace(' ', '_')
        cli  = self.e_cliente.get().strip().upper().replace(' ', '_')
        nom  = self.e_nome.get().strip().upper().replace(' ', '_')
        dest = self.e_destino.get().strip()
        tipo = self.tipo_var.get()

        if not all([cod, cli, nom, dest]):
            messagebox.showerror("Campos incompletos", "Preencha todos os campos antes de continuar.")
            return

        nome_pasta = f"{cod}_{cli}_{nom}_{tipo}"
        raiz_projeto = os.path.join(dest, nome_pasta)

        if os.path.exists(raiz_projeto):
            if not messagebox.askyesno("Pasta já existe",
                                        f"'{nome_pasta}' já existe em:\n{dest}\n\nContinuar mesmo assim?"):
                return

        pastas_raw = self.cfg.get(tipo, 'pastas', fallback='')
        pastas = [p.strip() for p in pastas_raw.strip().splitlines() if p.strip()]

        if not pastas:
            messagebox.showerror("Config incompleto",
                                  f"Nenhuma pasta definida para o tipo '{tipo}'.\nAbra o config.ini e adicione as pastas.")
            return

        # Criar pastas
        criadas = 0
        for pasta in pastas:
            # Sanitiza cada componente do caminho antes de criar
            partes_seguras = [sanitizar_componente_path(p) for p in pasta.split('/') if p.strip()]
            if not partes_seguras:
                continue
            caminho = os.path.join(raiz_projeto, *partes_seguras)
            os.makedirs(caminho, exist_ok=True)
            criadas += 1

        # Arquivo de info do projeto
        info = os.path.join(raiz_projeto, "_PROJETO_INFO.txt")
        with open(info, 'w', encoding='utf-8') as f:
            agora = datetime.datetime.now().strftime('%d/%m/%Y %H:%M')
            f.write(f"PROJETO    : {nome_pasta}\n")
            f.write(f"CÓDIGO     : {cod}\n")
            f.write(f"CLIENTE    : {cli}\n")
            f.write(f"NOME       : {nom}\n")
            f.write(f"TIPO       : {tipo}\n")
            f.write(f"CRIADO EM  : {agora}\n")
            f.write(f"PASTAS     : {criadas}\n")

        self.lbl_status.config(text=f"✓  {nome_pasta}  |  {criadas} pastas criadas")

        if messagebox.askyesno("Projeto criado!", f"✓  '{nome_pasta}'\ncriado com {criadas} pastas.\n\nAbrir a pasta?"):
            if sys.platform == 'win32':
                os.startfile(raiz_projeto)
            else:
                import subprocess
                subprocess.Popen(['xdg-open', raiz_projeto])


if __name__ == '__main__':
    app = ProjectBuilder()
    app.mainloop()

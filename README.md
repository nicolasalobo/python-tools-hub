# 🛠️ Python Tools Hub

<div align="center">

![Python](https://img.shields.io/badge/Python-3.9+-blue?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-1.30+-FF4B4B?logo=streamlit&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)

**Um hub centralizado de ferramentas Python com interface web.**  
Adicione novos scripts e eles aparecem automaticamente no menu. Zero configuração.

[🚀 Começar](#-instalação) • [🔧 Criar Ferramentas](#-como-criar-uma-ferramenta) • [📦 Ferramentas Incluídas](#-ferramentas-incluídas)

</div>

---

## ✨ O que é?

Um **launcher inteligente** que transforma scripts Python em ferramentas web. O sistema escaneia automaticamente a pasta `/scripts` e disponibiliza cada script como uma opção no menu lateral.

**Por que usar?**

- ✅ **Zero configuração** — Adicione um `.py` e ele aparece no menu
- ✅ **Interface web moderna** — Streamlit cuida de toda a UI
- ✅ **Modular** — Cada ferramenta é isolada em seu próprio arquivo
- ✅ **Extensível** — Crie suas próprias ferramentas em minutos

---

## 🚀 Instalação

```bash
# Clone o repositório
git clone https://github.com/nicolasalobo/python-tools-hub.git
cd python-tools-hub

# Instale as dependências
pip install -r requirements.txt

# Inicie o hub
streamlit run app/main.py
```

Acesse **http://localhost:8501** no navegador.

---

## 🔧 Como Criar uma Ferramenta

1. Crie um arquivo `.py` na pasta `/scripts`
2. Defina uma função `main()` que use comandos Streamlit
3. **Pronto!** O hub detecta automaticamente

### Exemplo Mínimo

```python
# scripts/minha_ferramenta.py
import streamlit as st

def main():
    st.title("🎯 Minha Ferramenta")

    nome = st.text_input("Seu nome:")
    if st.button("Saudar"):
        st.success(f"Olá, {nome}! 👋")
```

### Convenção de Nomes

| Arquivo             | Aparece no Menu |
| ------------------- | --------------- |
| `sprite_cutter.py`  | Sprite Cutter   |
| `json_formatter.py` | Json Formatter  |
| `pdf_merger.py`     | Pdf Merger      |

---

## 📦 Ferramentas Incluídas

### ✂️ Sprite Cutter & BG Remover

Corta grids de sprites e remove o fundo automaticamente usando IA.

**Funcionalidades:**

- 📤 Upload de múltiplas imagens
- 🔲 Configuração de grid (colunas × linhas)
- 🪄 Remoção de fundo com IA (rembg/u2net)
- 📥 Download em ZIP

**Uso:**

1. Configure quantas colunas e linhas seu grid tem
2. Arraste as imagens do grid
3. Clique em "Processar"
4. Baixe o ZIP com os sprites prontos

---

### 📊 Demo Tool

Ferramenta de demonstração para testar se o hub está funcionando.

- Gráficos interativos com Plotly
- Sliders e selectboxes
- Exemplo de como criar novas ferramentas

---

## 📁 Estrutura do Projeto

```
python-tools-hub/
├── app/
│   ├── main.py        # Motor principal (auto-discovery)
│   └── utils.py       # Funções auxiliares de UI
├── scripts/           # Suas ferramentas vão aqui!
│   ├── demo_tool.py
│   └── sprite_cutter.py
└── requirements.txt
```

---

## 🧠 Como Funciona

```mermaid
flowchart LR
    A[Iniciar Hub] --> B[Escanear /scripts]
    B --> C[Listar .py na Sidebar]
    C --> D{Usuário seleciona}
    D --> E[Importar módulo dinamicamente]
    E --> F[Executar main]
    F --> G[Interface Streamlit]
```

O sistema usa `importlib` para carregar os scripts como módulos Python, permitindo que usem comandos Streamlit diretamente.

---

## 📄 Licença

MIT © [Nicolas Lobo](https://github.com/nicolasalobo)

---

<div align="center">

**Feito com ❤️ para transformar scripts simples em ferramentas úteis**

</div>

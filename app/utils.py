"""Funções auxiliares de UI para o Hub de Ferramentas."""

import streamlit as st


def format_script_name(filename: str) -> str:
    """
    Formata o nome do arquivo para exibição amigável.
    
    Exemplo: 'sprite_cutter.py' -> 'Sprite Cutter'
    """
    name = filename.replace('.py', '')
    name = name.replace('_', ' ')
    return name.title()


def show_welcome_page(tool_count: int) -> None:
    """Exibe a página de boas-vindas com estatísticas."""
    st.markdown(
        """
        <style>
        .welcome-container {
            text-align: center;
            padding: 3rem 1rem;
        }
        .welcome-icon {
            font-size: 4rem;
            margin-bottom: 1rem;
        }
        .welcome-title {
            font-size: 2.5rem;
            font-weight: 700;
            margin-bottom: 0.5rem;
        }
        .welcome-subtitle {
            font-size: 1.2rem;
            color: #666;
            margin-bottom: 2rem;
        }
        .stats-card {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            border-radius: 1rem;
            padding: 2rem;
            color: white;
            max-width: 300px;
            margin: 0 auto;
        }
        .stats-number {
            font-size: 3rem;
            font-weight: 700;
        }
        .stats-label {
            font-size: 1rem;
            opacity: 0.9;
        }
        </style>
        """,
        unsafe_allow_html=True
    )
    
    st.markdown(
        f"""
        <div class="welcome-container">
            <div class="welcome-icon">🛠️</div>
            <div class="welcome-title">Hub de Ferramentas</div>
            <div class="welcome-subtitle">
                Selecione uma ferramenta na barra lateral para começar
            </div>
            <div class="stats-card">
                <div class="stats-number">{tool_count}</div>
                <div class="stats-label">
                    {'ferramenta disponível' if tool_count == 1 else 'ferramentas disponíveis'}
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )
    
    if tool_count == 0:
        st.info(
            "👋 Adicione scripts `.py` com uma função `main()` na pasta `/scripts` "
            "para começar a usar o Hub!"
        )

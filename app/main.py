"""
Hub de Ferramentas Pessoais - Motor Principal

Sistema de auto-discovery que carrega scripts Python como módulos
e os disponibiliza via interface Streamlit.
"""

import sys
import importlib.util
from pathlib import Path

import streamlit as st

# Adiciona o diretório raiz ao path para imports
ROOT_DIR = Path(__file__).parent.parent
SCRIPTS_DIR = ROOT_DIR / "scripts"
sys.path.insert(0, str(ROOT_DIR))

from app.utils import format_script_name, show_welcome_page


def discover_scripts() -> list[Path]:
    """Descobre todos os scripts .py na pasta /scripts."""
    if not SCRIPTS_DIR.exists():
        SCRIPTS_DIR.mkdir(parents=True, exist_ok=True)
        return []
    
    scripts = list(SCRIPTS_DIR.glob("*.py"))
    # Ignora arquivos que começam com _ (como __init__.py)
    scripts = [s for s in scripts if not s.name.startswith("_")]
    return sorted(scripts, key=lambda x: x.name)


def load_and_run_script(script_path: Path) -> None:
    """
    Carrega um script como módulo Python e executa sua função main().
    
    Usa importlib para importação dinâmica, permitindo que o script
    use comandos Streamlit diretamente.
    """
    try:
        # Carrega o módulo dinamicamente
        spec = importlib.util.spec_from_file_location(
            script_path.stem,
            script_path
        )
        
        if spec is None or spec.loader is None:
            st.error(f"❌ Não foi possível carregar o módulo: `{script_path.name}`")
            return
        
        module = importlib.util.module_from_spec(spec)
        sys.modules[script_path.stem] = module
        spec.loader.exec_module(module)
        
        # Verifica e executa a função main()
        if hasattr(module, "main") and callable(module.main):
            module.main()
        else:
            st.error(
                f"⚠️ O script `{script_path.name}` não possui uma função `main()` definida.\n\n"
                "Adicione uma função `def main():` ao seu script para que ele funcione no Hub."
            )
            
    except Exception as e:
        st.error(f"❌ Erro ao executar `{script_path.name}`:")
        st.exception(e)


def main() -> None:
    """Função principal do Hub de Ferramentas."""
    st.set_page_config(
        page_title="Hub de Ferramentas",
        page_icon="🛠️",
        layout="wide"
    )
    
    # Descobre scripts disponíveis
    scripts = discover_scripts()
    script_names = {format_script_name(s.name): s for s in scripts}
    
    # Sidebar com menu de navegação
    with st.sidebar:
        st.markdown("## 🛠️ Ferramentas")
        st.divider()
        
        if script_names:
            selected_name = st.radio(
                "Selecione uma ferramenta:",
                options=["🏠 Início"] + list(script_names.keys()),
                label_visibility="collapsed"
            )
        else:
            selected_name = "🏠 Início"
            st.caption("Nenhum script encontrado em `/scripts`")
        
        st.divider()
        st.caption(f"📁 {len(scripts)} ferramenta(s) disponível(is)")
    
    # Área principal
    if selected_name == "🏠 Início" or selected_name not in script_names:
        show_welcome_page(len(scripts))
    else:
        # Executa o script selecionado
        st.markdown(f"## {selected_name}")
        st.divider()
        load_and_run_script(script_names[selected_name])


if __name__ == "__main__":
    main()

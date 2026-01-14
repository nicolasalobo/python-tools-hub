"""
Demo Tool - Script de exemplo para o Hub de Ferramentas.

Este script demonstra como criar uma ferramenta compatível com o Hub.
Basta definir uma função `def main():` que use comandos Streamlit.
"""

import streamlit as st
import plotly.express as px
import pandas as pd


def main():
    """Função principal - obrigatória para o Hub reconhecer o script."""
    
    st.markdown(
        "Uma demonstração de como criar ferramentas para o Hub. "
        "Este script mostra gráficos interativos e widgets do Streamlit."
    )
    
    # Controles interativos
    col1, col2 = st.columns(2)
    
    with col1:
        num_points = st.slider(
            "Quantidade de pontos",
            min_value=5,
            max_value=50,
            value=20
        )
    
    with col2:
        chart_type = st.selectbox(
            "Tipo de gráfico",
            options=["Linha", "Barra", "Área"]
        )
    
    # Gera dados de exemplo
    import random
    random.seed(42)
    
    data = pd.DataFrame({
        "x": range(1, num_points + 1),
        "y": [random.randint(10, 100) for _ in range(num_points)]
    })
    
    # Cria o gráfico baseado na seleção
    if chart_type == "Linha":
        fig = px.line(data, x="x", y="y", markers=True)
    elif chart_type == "Barra":
        fig = px.bar(data, x="x", y="y")
    else:
        fig = px.area(data, x="x", y="y")
    
    fig.update_layout(
        title=f"Gráfico de {chart_type} com {num_points} pontos",
        xaxis_title="Índice",
        yaxis_title="Valor"
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Botão interativo
    st.divider()
    
    if st.button("🎲 Gerar novos dados aleatórios", type="primary"):
        st.balloons()
        st.success("Dados gerados! Mova o slider para ver a atualização.")
    
    # Informações sobre como criar novas ferramentas
    with st.expander("ℹ️ Como criar sua própria ferramenta"):
        st.markdown(
            """
            1. Crie um arquivo `.py` na pasta `/scripts`
            2. Defina uma função `def main():` no seu script
            3. Use comandos Streamlit normalmente dentro da função
            4. O Hub irá detectar automaticamente seu script!
            
            **Exemplo mínimo:**
            ```python
            import streamlit as st
            
            def main():
                st.write("Olá, Hub!")
            ```
            """
        )

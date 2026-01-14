import streamlit as st
from PIL import Image
from rembg import remove
import io
import zipfile
import os

def main():
    st.title("✂️ Sprite Cutter & BG Remover")
    st.markdown("Corta grids de sprites e remove o fundo automaticamente usando IA.")

    # --- Configurações do Grid ---
    st.subheader("⚙️ Configurações do Grid")
    col1, col2 = st.columns(2)
    with col1:
        cols = st.number_input("Colunas (Horizontal)", min_value=1, value=2, help="Quantas divisões na largura?")
    with col2:
        rows = st.number_input("Linhas (Vertical)", min_value=1, value=2, help="Quantas divisões na altura?")
    
    st.divider()
    
    # --- Upload ---
    uploaded_files = st.file_uploader(
        "Arraste suas imagens aqui (Grid de Sprites)", 
        type=['png', 'jpg', 'jpeg', 'webp'], 
        accept_multiple_files=True
    )


    if uploaded_files:
        if st.button(f"Processar {len(uploaded_files)} Arquivo(s)"):
            
            # Barra de progresso visual
            progress_bar = st.progress(0)
            status_text = st.empty()
            
            # Buffer para criar o ZIP em memória (sem salvar lixo no disco)
            zip_buffer = io.BytesIO()
            
            with zipfile.ZipFile(zip_buffer, "w") as zf:
                total_steps = len(uploaded_files)
                
                for idx, uploaded_file in enumerate(uploaded_files):
                    status_text.text(f"Processando: {uploaded_file.name}...")
                    
                    # Ler imagem da memória
                    bytes_data = uploaded_file.getvalue()
                    img = Image.open(io.BytesIO(bytes_data))
                    
                    w, h = img.size
                    w_chunk = w // cols
                    h_chunk = h // rows
                    
                    # Loop de corte
                    count = 0
                    for r in range(rows):
                        for c in range(cols):
                            count += 1
                            
                            # Coordenadas do corte
                            left = c * w_chunk
                            upper = r * h_chunk
                            right = left + w_chunk
                            lower = upper + h_chunk
                            
                            # 1. Cortar
                            cropped = img.crop((left, upper, right, lower))
                            
                            # 2. Remover Fundo (rembg)
                            # Convertendo para RGB se necessário para garantir compatibilidade
                            if cropped.mode != "RGBA":
                                cropped = cropped.convert("RGBA")
                            
                            output_img = remove(cropped)
                            
                            # 3. Salvar no ZIP
                            img_byte_arr = io.BytesIO()
                            output_img.save(img_byte_arr, format='PNG')
                            
                            # Nome do arquivo dentro do ZIP
                            # Ex: meu_personagem_sprite_1.png
                            base_name = os.path.splitext(uploaded_file.name)[0]
                            zf.writestr(f"{base_name}_sprite_{count}.png", img_byte_arr.getvalue())
                    
                    # Atualiza progresso
                    progress_bar.progress((idx + 1) / total_steps)

            status_text.text("Processamento concluído!")
            st.success("Sprites gerados com sucesso!")
            
            # Botão de Download
            st.download_button(
                label="📥 Baixar Pack de Sprites (ZIP)",
                data=zip_buffer.getvalue(),
                file_name="sprites_prontos.zip",
                mime="application/zip"
            )

if __name__ == "__main__":
    main()

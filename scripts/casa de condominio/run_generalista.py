import os
import json
import glob
import google.generativeai as genai
from PIL import Image

# Configuração da API
# Substitua pela sua chave do Google Gemini API
API_KEY = "SUA_CHAVE_API_AQUI"
genai.configure(api_key=API_KEY)

# Configuração do Modelo (VLM)
generation_config = {
  "temperature": 0.0,
  "response_mime_type": "application/json",
}
model = genai.GenerativeModel('gemini-2.5-flash', generation_config=generation_config)

def load_images_from_folder(folder_path):
    images = []
    # Busca png, jpg, jpeg
    for file in os.listdir(folder_path):
        if file.lower().endswith(('.png', '.jpg', '.jpeg')):
            img_path = os.path.join(folder_path, file)
            images.append(Image.open(img_path))
    return images

def run_test_generalista():
    prompt_path = "../../prompts/casa de condominio/prompt generalista/generalista.txt"
    with open(prompt_path, 'r', encoding='utf-8') as f:
        system_prompt = f.read()

    # Caminho do dataset (Exemplo)
    dataset_folder = "../../datasets/casa de condominio/exemplo_imovel_1"
    if not os.path.exists(dataset_folder):
        print(f"Dataset não encontrado: {dataset_folder} (Crie a pasta para testar)")
        return

    images = load_images_from_folder(dataset_folder)
    if not images:
        print("Nenhuma imagem adicionada para o teste.")
        return

    print("Executando [Generalista] no Gemini 2.5 Flash...")
    contents = [system_prompt] + images

    response = model.generate_content(contents)
    
    print("--- RESULTADO GERAL ---")
    print(response.text)
    
    # Salvar
    os.makedirs("resultados", exist_ok=True)
    with open("resultados/resultado_generalista.json", "w", encoding="utf-8") as f:
        f.write(response.text)

if __name__ == "__main__":
    run_test_generalista()

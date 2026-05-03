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

def run_test_agrupados():
    prompts_dir = "../../prompts/casa de condominio/prompts agrupados/"
    
    dataset_folder = "../../datasets/casa de condominio/exemplo_imovel_1"
    if not os.path.exists(dataset_folder):
        print(f"Dataset não encontrado: {dataset_folder} (Crie a pasta para testar)")
        return

    images = load_images_from_folder(dataset_folder)
    if not images:
        print("Nenhuma imagem adicionada para o teste.")
        return

    # Busca os prompts dentro das subpastas (ex: benfeitorias/apartamento.txt)
    prompt_files = glob.glob(os.path.join(prompts_dir, "*", "condominio.txt"))
    if not prompt_files:
        print("Nenhum prompt agrupado encontrado.")
        return

    os.makedirs("resultados", exist_ok=True)
    resultados = {}

    print("Executando [7 Prompts Agrupados] no Gemini 2.5 Flash...")
    for p_file in prompt_files:
        agrupamento = os.path.basename(os.path.dirname(p_file))
        print(f" -> Avaliando grupo: {agrupamento}")
        
        with open(p_file, 'r', encoding='utf-8') as f:
            system_prompt = f.read()
            
        contents = [system_prompt] + images
        response = model.generate_content(contents)
        
        try:
            resultados[agrupamento] = json.loads(response.text)
        except:
            resultados[agrupamento] = response.text
            
    with open("resultados/resultado_agrupados.json", "w", encoding="utf-8") as f:
        json.dump(resultados, f, indent=4, ensure_ascii=False)
        
    print("Testes agrupados finalizados! Resultados salvos.")

if __name__ == "__main__":
    run_test_agrupados()

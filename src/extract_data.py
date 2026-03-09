import requests #fazer ligação com a API
import json
from pathlib import Path #manipular caminhos
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

#função para extrair os dados
def extract_weather_data(url:str) -> list:
    response = requests.get(url) #pedindo os dados para a API
    data = response.json() #convertendo a resposta da API para JSON (um dicionario Python)

    if response.status_code != 200:
        logging.error('Erro na requisição')
        return []
   
    if not data:
        logging.warning('Nenhum dado retornado')
        return []

    #criando o caminho das pastas, para onde vamos salvar esses arquivos

    output_path = 'data/weather_data.json' 
    output_dir = Path(output_path).parent
    output_dir.mkdir(parents=True, exist_ok=True)

    #abrindo o arquivo que foi gerado e escrevendo dentro dele

    with open(output_path, 'w') as f:
        json.dump(data, f, indent=4)

    logging.info(f'Arquivo salvo em {output_path}')
    return data

import os
from urllib.parse import urlparse
import requests


import os
from urllib.parse import urlparse
import requests


class Download:

  # recebe nome da pasta que será salva as imagens
  def __init__(self, diretorio_destino: str = "imagens_disponiveis"):
    self.diretorio_destino = diretorio_destino

  # baixa as imagens da internet
  def baixar(self, url: str) -> str:
    url = url.strip()
    headers = {"User-Agent": "Mozilla/5.0"}

    try:
      resposta = requests.get(url, headers=headers, timeout=15)
      resposta.raise_for_status()

      nome_arquivo = os.path.basename(urlparse(url).path)

      os.makedirs(self.diretorio_destino, exist_ok=True)
      caminho_final = os.path.join(self.diretorio_destino, nome_arquivo)

      with open(caminho_final, "wb") as arquivo:
        arquivo.write(resposta.content)

    except requests.exceptions.RequestException as e:
      print(f"Erro na requisição: {e}")
      return ""
    except OSError as e:
      print(f"Erro ao salvar o arquivo: {e}")
      return ""

    return caminho_final  # <-- Necessário para devolver o caminho salvo
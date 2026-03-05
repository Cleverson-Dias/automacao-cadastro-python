import time
import pyautogui
import pandas as pd
import os
from dotenv import load_dotenv

# Carrega as variáveis do arquivo .env
load_dotenv()

# Recupera os dados sensíveis que estão armazenados na pasta .env
email_usuario = os.getenv("USER_EMAIL")
senha_usuario = os.getenv("USER_PASS")

       

link ="https://dlp.hashtagtreinamentos.com/python/intensivao/login"

#variavel acima armazena o link do site da empresa



pyautogui.PAUSE = 0.5

#codigo acima define um tempo o de pausa de 0,5 segundo entre cada comando do pyautogui



#passo 1 entrar no site ou programa da empresa1 25.95







pyautogui.press("win")

#codigo acima abre o menu iniciar do windows

pyautogui.write("chrome")

#codigo acima escreve "chrome" no menu iniciar do windows

pyautogui.press("enter")

#codigo acima pressiona a tecla "enter" do teclado

pyautogui.click(x=324, y=641)

#codigo acima clica na barra de endereços do navegador usando as coordenadas x e y

pyautogui.write(link)

#codigo acima escreve o link do site da empresa na barra de endereços do navegador  

pyautogui.press("enter")

#codigo acima pressiona a tecla "enter" do teclado

time.sleep(3)

#codigo acima faz o programa esperar 3 segundos para o site carregar completamente antes de executar o

pyautogui.click(x=476, y=377)

#codigo acima clica no campo de email usando as coordenadas x e y

time.sleep(2)





pyautogui.write(email_usuario)

#codigo acima escreve o email do usuário no campo de email

pyautogui.press("tab")

#codigo acima pressiona a tecla "tab" do teclado para ir para o próximo campo

pyautogui.write(senha_usuario)

#codigo acima escreve a senha do usuário no campo de senha

pyautogui.press("enter")

 # faz o programa esperar 3 segundos para o site carregar completamente antes de executar o próximo comando





import os

# Esse comando descobre o caminho da pasta onde o script autopython.py está salvo
diretorio_atual = os.path.dirname(os.path.abspath(__file__))
caminho_csv = os.path.join(diretorio_atual, "produtos.csv")

# Agora ele lê o arquivo usando o caminho completo automático
tabela = pd.read_csv(caminho_csv)       



# Passo 4: Cadastrar um produto

for linha in tabela.index: # para cada linha da tabela, faça o seguinte

    # clicar no campo de código

    pyautogui.click(x=653, y=294)

    # pegar da tabela o valor do campo que a gente quer preencher

    codigo = tabela.loc[linha, "codigo"]

    # preencher o campo

    pyautogui.write(str(codigo))

    # passar para o proximo campo

    pyautogui.press("tab")

   

    pyautogui.PAUSE = 0.5

    # preencher o campo

    pyautogui.write(str(tabela.loc[linha, "marca"]))

    # passar para o proximo campo

    pyautogui.press("tab")

   

    pyautogui.PAUSE = 0.5    

    # preencher o campo

    pyautogui.write(str(tabela.loc[linha, "tipo"]))

    # passar para o proximo campo

    pyautogui.press("tab")

    pyautogui.PAUSE = 0.5

    # preencher o campo

    pyautogui.write(str(tabela.loc[linha, "categoria"]))

    # passar para o proximo campo

    pyautogui.press("tab")

   

    pyautogui.PAUSE = 0.5  

    # preencher o campo

    pyautogui.write(str(tabela.loc[linha, "preco_unitario"]))

    # passar para o proximo campo

    pyautogui.press("tab")



    pyautogui.PAUSE = 0.5

    # preencher o campo

    pyautogui.write(str(tabela.loc[linha, "custo"]))

    # passar para o proximo campo

    pyautogui.press("tab")



 

    pyautogui.PAUSE = 0.5

    # preencher o campo de obs somente se tiver alguma informação lá

    obs = tabela.loc[linha, "obs"]#obs é a variável que armazena o valor da coluna "obs" da linha atual da tabela

    if not pd.isna(obs):#a função pd.isna() verifica se o valor de obs é nulo ou não. Se obs não for nulo, o código dentro do if será executado

        pyautogui.write(str(tabela.loc[linha, "obs"]))#o código acima escreve o valor da coluna "obs" da linha atual da tabela no campo de observações do site

    pyautogui.press("tab")  

    # clicar no botão de enviar para cadastrar o produto

    pyautogui.press("enter") # cadastra o produto (botao enviar)

    # dar scroll de tudo pra cima

    pyautogui.scroll(5000)

    # Passo 5: Repetir o processo de cadastro até o fim crieuma decricao para o reposotorio



import pandas as pd
df = pd.read_csv("produtos.csv")
print(df.head())

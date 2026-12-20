# ALTASNET CALDERA
## Guia de instalação e configuração

**Projeto:** ALTASNET CALDERA  
**Base:** Apache CALDERA  
**Interface:** Magma personalizado  
**Repositório:** https://github.com/EduaroRosa/custom-caldera

---

## 1. Sobre o projeto

O ALTASNET CALDERA é uma versão personalizada do Apache CALDERA, voltada para atividades de Adversary Emulation em ambientes controlados e autorizados.

### Personalizações implementadas

- Identidade visual ALTASNET CALDERA.
- Interface Magma personalizada.
- Plugin Custom Campaign para gerenciamento de campanhas.
- Integração com os plugins nativos do CALDERA.

## 2. Requisitos

Ambiente recomendado:

- Kali Linux ou Debian/Ubuntu compatível.
- Python 3.11 ou superior.
- Git.
- Node.js 20.19 ou superior.
- npm.
- Acesso à internet para baixar dependências.

## 3. Instalar dependências do sistema

Atualize os pacotes:

```bash
sudo apt update
```

Instale as ferramentas básicas:

```bash
sudo apt install -y git python3 python3-venv python3-pip nodejs npm
```

Confira as versões:

```bash
python3 --version
git --version
node --version
npm --version
```

Certifique-se de utilizar uma versão do Node.js compatível com o Magma.

## 4. Clonar o projeto

Crie a pasta de projetos:

```bash
mkdir -p ~/projects
cd ~/projects
```

Clone o ALTASNET CALDERA com todos os submódulos:

```bash
git clone --branch custom-caldera --recursive \
https://github.com/EduaroRosa/custom-caldera.git
```

Entre no diretório:

```bash
cd custom-caldera
```

**Importante:** utilize `--recursive` para baixar o Magma personalizado e os demais plugins.

## 5. Criar o ambiente Python

Crie o ambiente virtual:

```bash
python3 -m venv .venv
```

Ative:

```bash
source .venv/bin/activate
```

Atualize o pip:

```bash
python -m pip install --upgrade pip
```

Instale as dependências:

```bash
python -m pip install -r requirements.txt
```

## 6. Compilar a interface personalizada

Com o ambiente Python ativado, execute na raiz do projeto:

```bash
python server.py --build
```

Esse processo instala as dependências necessárias e compila a interface Vue.js do Magma.

A primeira compilação pode demorar alguns minutos.

## 7. Primeiro acesso

Inicie o servidor normalmente:

```bash
python server.py
```

Na primeira inicialização, o CALDERA cria uma configuração local e gera credenciais próprias para a instalação.

Consulte as credenciais iniciais:

```bash
cat conf/bootstrap-credentials.log
```

O arquivo contém informações privadas. Não o publique no GitHub nem compartilhe em canais públicos.

Acesse pelo navegador:

```text
http://127.0.0.1:8888
```

Utilize as credenciais geradas na primeira inicialização.

## 8. Verificar os plugins

Após acessar a interface, verifique se o plugin Custom Campaign aparece no menu.

O plugin permite:

- Criar campanhas.
- Listar campanhas.
- Consultar detalhes.
- Atualizar informações.
- Excluir campanhas.

Faça os primeiros testes utilizando campanhas fictícias e ambientes de laboratório.

## 9. Solução de problemas

### Erro ao instalar dependências Python

Confirme que o ambiente virtual está ativado:

```bash
source .venv/bin/activate
```

Depois tente novamente:

```bash
python -m pip install -r requirements.txt
```

### Interface Magma não aparece corretamente

Execute novamente a compilação:

```bash
python server.py --build
```

### Submódulos não foram baixados

Execute:

```bash
git submodule update --init --recursive
```

### Verificar os plugins

```bash
ls plugins/
```

Confirme também:

```bash
ls plugins/custom_campaign/
```

## 10. Segurança

- Utilize somente em ambientes próprios ou com autorização formal.
- Não compartilhe credenciais de acesso.
- Não publique arquivos `conf/local.yml` ou `conf/bootstrap-credentials.log`.
- Mantenha o servidor acessível apenas aos usuários autorizados.
- Para testes em equipe, configure conscientemente a rede e os controles de acesso.
- Não utilize o ambiente para executar testes contra sistemas fora do escopo autorizado.

## 11. Repositórios

**ALTASNET CALDERA:**

https://github.com/EduaroRosa/custom-caldera

**ALTASNET Magma:**

https://github.com/EduaroRosa/custom-magma

---

**ALTASNET CALDERA — Adversary Emulation Platform**

Documentação inicial do projeto.

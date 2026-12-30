# Checklist da noite: laboratorio ServiceNow + AWX

Objetivo da noite: sair com PDI no ar, VM Linux pronta e, se o tempo permitir, AWX instalado e primeiro incidente criado por API. MID Server e Discovery podem ficar para a segunda sessao sem travar o resto.

## 1. Repo

- [ ] Nome confirmado (sugestao: `lab-servicenow-awx`), privado.
- [ ] Scaffold inicial commitado.
- Pronto quando: repo existe e o README abre no GitHub.

## 2. PDI do ServiceNow

- [ ] Conta criada em developer.servicenow.com com e-mail pessoal.
- [ ] Instancia solicitada e URL recebida (formato devXXXXXX.service-now.com).
- [ ] Login admin feito e senha trocada e guardada no cofre.
- Pronto quando: tela inicial da instancia abre e o menu All responde.
- Observacao: PDI sem uso por cerca de 10 dias pode ser recolhida. Exportar update sets e manter o codigo no Git.

## 3. VM Linux no Windows

- [ ] Hipervisor confirmado: Hyper-V ou VirtualBox.
- [ ] VM Ubuntu Server LTS com 4 vCPU, 8 GB de RAM, 40 GB de disco.
- [ ] SSH funcionando a partir do Windows.
- [ ] Saida para a internet confirmada (`curl -I https://developer.servicenow.com`).
- Pronto quando: login SSH entra e a VM alcanca a internet.

## 4. AWX via k3s e Operator

- [ ] k3s instalado e `kubectl get nodes` mostra o no Ready.
- [ ] Release atual do awx-operator conferida no GitHub antes de aplicar (nao fixar versao antiga de tutorial).
- [ ] Namespace `awx` criado e Operator aplicado.
- [ ] `k8s/awx-instance.yaml` aplicado e pods web e task Running.
- [ ] Senha inicial do admin lida do secret e guardada no cofre.
- Pronto quando: tela de login do AWX abre no navegador.
- Observacao: Docker Compose nao e caminho suportado do AWX desde a versao 18. Nao seguir tutorial antigo de compose.

## 5. MID Server e ITOM (segunda sessao, se faltar tempo)

- [ ] Plugin de Discovery ativado na PDI, se o objetivo for testar Discovery.
- [ ] Usuario dedicado criado na PDI com a role `mid_server`.
- [ ] Pacote do MID Server para Linux baixado de dentro da PDI (MID Server, Downloads).
- [ ] MID instalado na VM, servico no ar e validado na instancia.
- Pronto quando: registro do MID Server aparece como Up e validado na PDI.

## 6. Primeiro teste de API

- [ ] `.env` local criado a partir de `.env.example` com URL da PDI e credenciais de laboratorio.
- [ ] `python3 scripts/teste-incidente.py` cria incidente e imprime numero e sys_id.
- [ ] Incidente visivel na PDI.
- Pronto quando: numero do incidente impresso bate com o registro na instancia.

## 7. Ponta a ponta com AWX

- [ ] Projeto no AWX apontando para o repo.
- [ ] Credencial do ServiceNow criada no AWX (tipo customizado ou variaveis protegidas).
- [ ] Job Template com `playbooks/remediacao-simulada.yml`, pedindo `incident_sys_id` como extra var.
- [ ] Job lancado, remediacao simulada executada, callback atualiza o incidente.
- Pronto quando: incidente fica resolvido com work notes do job e o log do AWX mostra sucesso.

## Fora do escopo da noite

- Zabbix real (entra depois, como gatilho do ciclo).
- Discovery completo da rede de casa.
- Qualquer dado ou credencial de ambiente de trabalho.

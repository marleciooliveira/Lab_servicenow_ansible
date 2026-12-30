# Laboratorio ServiceNow + AWX

Laboratorio pessoal para testar o ciclo de auto-healing que Marlecio desenhou no BASA, sem tocar em ambiente real: deteccao simulada, incidente no ServiceNow, remediacao no Ansible (AWX) e callback fechando o registro.

## Arquitetura proposta

1. ServiceNow PDI gratuita (instancia pessoal em developer.servicenow.com). Nao existe instalador local ou beta do ServiceNow para VM. A PDI e o caminho real e ja vem com ITSM e APIs REST.
2. MID Server instalado na VM Linux local, baixado de dentro da propria PDI (menu MID Server, Downloads). E a peca do ITOM/Discovery que conecta a rede local na instancia. Precisa de usuario dedicado com a role mid_server e validacao na instancia.
3. AWX na mesma VM Linux, via k3s + AWX Operator. Desde a versao 18 o metodo suportado do AWX e o Operator em Kubernetes. Docker Compose ficou apenas para desenvolvimento do proprio projeto, sem release oficial. Planejar a VM com pelo menos 4 vCPU e 8 GB de RAM para o AWX respirar.
4. Integracao por API: Table API do ServiceNow (`/api/now/table/incident`) para criar e atualizar incidentes, e API do AWX para lancar Job Templates. A collection `servicenow.itsm` do Ansible cobre o lado do playbook.

## Roteiro da noite (30/12)

- [ ] Confirmar nome do repo e criar privado no GitHub.
- [ ] Confirmar hipervisor (Hyper-V ou VirtualBox) e RAM livre do Windows.
- [ ] Criar conta em developer.servicenow.com e pedir a PDI (Request Instance).
- [ ] Guardar URL da instancia, usuario admin e senha no cofre de senhas. PDI parada por cerca de 10 dias pode ser recolhida, entao vale logar toda semana e exportar o trabalho para o Git.
- [ ] Criar VM Linux (Ubuntu Server LTS) com 4 vCPU, 8 GB de RAM e 40 GB de disco, rede em bridge ou NAT com saida para a internet.
- [ ] Instalar k3s na VM e o AWX Operator (conferir a release mais recente no GitHub do awx-operator antes de aplicar).
- [ ] Aplicar `k8s/awx-instance.yaml` e pegar a senha inicial do admin no secret gerado.
- [ ] Na PDI, ativar o plugin de Discovery se quiser testar ITOM, criar o usuario `mid_server` com a role `mid_server`, baixar o MID Server para Linux e instalar na VM.
- [ ] Validar o MID Server na PDI (status Up e validado).
- [ ] Rodar `scripts/teste-incidente.py` para criar um incidente de teste pela Table API.
- [ ] Criar no AWX o projeto apontando para este repo, a credencial do ServiceNow e o Job Template com `playbooks/remediacao-simulada.yml`.
- [ ] Teste ponta a ponta: incidente criado, job lancado com o sys_id, playbook remedia (simulado), callback atualiza o incidente para resolvido com work notes.

## Seguranca

- Nenhuma senha real neste repo. Usar `.env` local a partir de `.env.example`, que esta no `.gitignore`.
- Nada de dado de empresa na PDI. So dado inventado de laboratorio.
- Credencial do ServiceNow no AWX como credencial propria, nunca em extra_vars em texto puro no template.

## Arquivos

- `docs/checklist-noite.md`: checklist detalhado com criterios de pronto de cada etapa.
- `scripts/teste-incidente.py`: cria e consulta incidente pela Table API usando so a biblioteca padrao do Python.
- `playbooks/remediacao-simulada.yml`: remediacao simulada com callback de atualizacao do incidente.
- `k8s/awx-instance.yaml`: instancia do AWX para o Operator.
- `.env.example`: variaveis esperadas, sem valores reais.

# Caminho WSL2 (sem VirtualBox e sem admin, se ja estiver liberado)

Motivo: VirtualBox instala driver e pede admin. Se o WSL2 ja estiver ativo na maquina, o lab roda nele: AWX via k3s dentro do Ubuntu do WSL2 e MID Server no Windows ou no proprio WSL2.

## 1. Confirmar se o WSL2 ja esta ativo (PowerShell, sem admin)

```powershell
wsl --status
wsl -l -v
```

- Se listar uma distro com VERSION 2: caminho livre, seguir para o passo 2.
- Se disser que nao ha distro instalada: tentar `wsl --install -d Ubuntu-24.04`. Em maquina corporativa isso pode pedir admin ou estar bloqueado por politica. Se pedir, parar e abrir chamado pedindo WSL2 liberado.
- Se o comando nao existir: Windows antigo ou recurso desligado. Chamado.

## 2. Recursos da distro

Criar ou editar `%UserProfile%\.wslconfig`:

```ini
[wsl2]
memory=8GB
processors=4
```

Depois, no PowerShell: `wsl --shutdown` e abrir o Ubuntu de novo.

## 3. Dentro do Ubuntu (WSL2)

```bash
sudo apt update && sudo apt install -y curl git python3 python3-pip
curl -sfL https://get.k3s.io | sh -
sudo kubectl get nodes
```

Pronto quando: o no aparece Ready.

## 4. AWX via Operator

Seguir a secao 4 do checklist-noite.md, aplicando `k8s/awx-instance.yaml`.
Acesso pelo navegador do Windows em http://localhost:30080 (NodePort), pois o WSL2 encaminha localhost.

## 5. MID Server

Duas opcoes, nesta ordem:
1. No proprio WSL2 (Linux), baixando o pacote de dentro da PDI. Mais simples para o lab.
2. No Windows, como servico. Exige admin para instalar o servico.

Discovery de alvos: o MID no WSL2 enxerga a rede via NAT do WSL2. Para descobrir o proprio host Windows ou a distro, usar o IP do host (`cat /etc/resolv.conf`) ou habilitar rede espelhada no .wslconfig (`networkingMode=mirrored`, Windows 11 22H2+).

## Limites honestos

- WSL2 nao e VM completa: sem kernel proprio, systemd precisa estar habilitado para servicos.
- Se a politica corporativa bloquear WSL2, o caminho volta a ser chamado pedindo VirtualBox ou WSL2.
- PDI recolhida por inatividade continua valendo: exportar update sets e manter codigo no Git.

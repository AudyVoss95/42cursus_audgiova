# Conhecimento para a Avaliação — Born2beRoot

## Parte 1: Conceitos Teóricos (Project Overview)

### O que é uma máquina virtual (VM)?
Uma máquina virtual (VM) é um software que simula um sistema de computador completo e pode executar programas como se fosse um computador físico real. Ela permite a criação de múltiplos ambientes isolados ou recursos dedicados a partir de um único hardware físico, possibilitando rodar diferentes sistemas operacionais simultaneamente na mesma máquina.

### Qual é o propósito das máquinas virtuais?
* **Isolamento:** fornece ambientes seguros e isolados para testes e desenvolvimento.
* **Eficiência de recursos:** permite várias instâncias de SO em um único equipamento físico.
* **Independência de plataforma:** possibilita rodar sistemas operacionais diferentes no mesmo hardware.
* **Recuperação de desastres:** facilita backups e restaurações de estados completos do sistema (snapshots).
* **Desenvolvimento e testes:** oferece um ambiente seguro para experimentos sem afetar o sistema host.
* **Suporte a sistemas legados:** permite executar sistemas operacionais e aplicações antigas.

### Por que escolhi o Debian?
* **Amigável para iniciantes:** recomendado no *subject* por ser mais acessível para quem está começando em administração de sistemas.
* **Documentação extensa:** grande quantidade de tutoriais e referências oficiais e da comunidade.
* **Estabilidade:** reconhecido pela confiabilidade em servidores.
* **Comunidade ativa:** suporte amplo em fóruns e wikis.
* **Gerenciamento de pacotes:** o `APT` é intuitivo e amplamente documentado.

### Diferenças básicas entre Debian e Rocky Linux
* **Debian:** utiliza pacotes `.deb` e os gerenciadores `APT` / `aptitude`; tem como segurança padrão o **AppArmor** e o firewall **UFW**; foca em estabilidade e leveza, com documentação muito acessível.
* **Rocky Linux:** compatível com Red Hat Enterprise Linux (RHEL), utiliza pacotes `.rpm` e o gerenciador `DNF`; traz **SELinux** e **firewalld** por padrão; é muito voltado a ambientes corporativos.

### Diferenças entre `apt` e `aptitude`
* **APT (Advanced Package Tool):**
  * Gerenciador de pacotes de mais baixo nível.
  * Funciona apenas via linha de comando (CLI).
  * Mais rápido e leve.
  * Usado por padrão na maioria dos scripts e automações.
* **Aptitude:**
  * Gerenciador de mais alto nível construído sobre o APT.
  * Oferece interface tanto em linha de comando quanto em texto interativo (TUI).
  * Resolução de dependências mais avançada.
  * Recursos interativos e informações mais detalhadas sobre pacotes.
  * Melhor gerenciamento de pacotes órfãos.

### O que é AppArmor?
O AppArmor (*Application Armor*) é um módulo de segurança do Linux que fornece Controle de Acesso Obrigatório (*Mandatory Access Control — MAC*).
* **Confinamento de aplicações:** restringe o que cada programa pode acessar no sistema.
* **Baseado em perfis e caminhos:** controla permissões a partir de caminhos de arquivos.
* **Negação por padrão:** aplicações só acessam o que foi explicitamente permitido.
* **Complementar:** trabalha junto com as permissões tradicionais do Linux.

### O que é LVM?
O LVM (*Logical Volume Manager*) é um gerenciador de volumes lógicos do kernel Linux que oferece maior flexibilidade no armazenamento.
* **Estrutura:**
  * **Physical Volumes (PV):** discos físicos ou partições.
  * **Volume Groups (VG):** agrupamento de volumes físicos.
  * **Logical Volumes (LV):** partições virtuais criadas dentro de um VG.
* **Vantagens sobre o particionamento tradicional:**
  * Redimensionamento dinâmico de partições (muitas vezes sem desmontar).
  * Movimentação de dados entre dispositivos de armazenamento.
  * Criação de snapshots para backups consistentes.

### Vantagens e desvantagens da política de senhas
* **Vantagens:** reduz drasticamente o risco de ataques de força bruta e senhas fracas; a expiração periódica limita o tempo de exposição caso uma senha vaze; o aviso prévio dá tempo ao usuário para trocar a senha com calma.
* **Desvantagens:** pode levar usuários a anotar senhas ou criar padrões previsíveis por causa da complexidade e da troca frequente; exige manutenção mais frequente de credenciais em servidores com muitos usuários.

### O que é `sudo` e para que serve?
O `sudo` (*superuser do*) permite que usuários autorizados executem comandos com privilégios de `root` sem compartilhar a senha do administrador. Isso melhora a segurança (princípio do menor privilégio) e garante rastreabilidade, pois cada comando pode ser registrado em logs (`/var/log/sudo/`).

### O que é `UFW` e qual o seu valor?
O `UFW` (*Uncomplicated Firewall*) é uma interface simplificada para gerenciar regras de firewall no Linux (`iptables`/`nftables`). Ele permite bloquear conexões indesejadas por padrão e liberar apenas as portas estritamente necessárias (como a porta `4242` para SSH).

### O que é `SSH` e qual o seu valor?
O `SSH` (*Secure Shell*) é um protocolo criptografado para administração remota de servidores via linha de comando. Ele substitui protocolos inseguros (como Telnet) e permite proteger o acesso restringindo portas e bloqueando login direto como `root`.

### O que é `cron`?
O `cron` é um agendador de tarefas do Linux que executa comandos ou scripts automaticamente em horários ou intervalos definidos (configurados via `crontab`), como `@reboot` e `*/10 * * * *`.

---

## Parte 2: Checklist Prático da Defesa

### 0. Instruções Gerais — Assinatura `.vdi`
No computador **host**, com a VM desligada:
```sh
cd ~/VirtualBox\ VMs/Born2beroots
sha1sum Born2beroots.vdi | awk '{print $1}' > signature_check.txt
diff signature.txt signature_check.txt

```

*(O `diff` não deve retornar diferenças.)*

### 1. Verificar ausência de interface gráfica

```sh
ls /usr/bin/*session

```

### 2. Verificar o serviço UFW

```sh
sudo ufw status
sudo service ufw status

```

### 3. Verificar o serviço SSH

```sh
sudo service ssh status

```

### 4. Verificar grupos do seu usuário (`audgiova`)

```sh
groups audgiova
getent group sudo
getent group user42

```

### 5. Criar novo usuário e testar política de senhas

```sh
sudo adduser name_user

```

*Digite uma senha que siga as regras do projeto.*

### 6. Criar grupo `evaluating` e adicionar o usuário

```sh
sudo addgroup evaluating
sudo adduser name_user evaluating
getent group evaluating

```

### 7. Verificar a política de senhas

```sh
# Complexidade (PAM / pwquality)
grep pam_pwquality.so /etc/pam.d/common-password

# Padrão de expiração para novos usuários
grep -E "PASS_MAX_DAYS|PASS_MIN_DAYS|PASS_WARN_AGE" /etc/login.defs

# Expiração aplicada aos usuários existentes
sudo chage -l root
sudo chage -l audgiova

```

### 8. Verificar e testar troca de Hostname

```sh
# Conferir atual (audgiova42)
hostname

# Trocar para o login do avaliador e reiniciar
sudo hostnamectl set-hostname <login_avaliador>42
sudo reboot

# Conferir após reiniciar e depois restaurar o original
hostname
sudo hostnamectl set-hostname audgiova42

```

### 9. Verificar todas as partições (LVM)

```sh
lsblk

```

### 10. Verificar `sudo`, regras e logs ao vivo

```sh
# Confirmar instalação
which sudo

# Adicionar novo usuário ao grupo sudo e conferir
sudo adduser name_user sudo
getent group sudo

# Mostrar regras configuradas
sudo cat /etc/sudoers.d/sudo_config

# Conferir pasta de logs e atualização em tempo real
ls -la /var/log/sudo/
sudo cat /var/log/sudo/sudo.log
sudo ls /root
sudo cat /var/log/sudo/sudo.log

```

### 11. Verificar e testar regras do UFW

```sh
# Listar regras ativas (deve exibir apenas a porta 4242)
sudo ufw status numbered

# Adicionar regra para porta 8080 e conferir
sudo ufw allow 8080
sudo ufw status numbered

# Deletar a regra pelo número e conferir novamente
sudo ufw delete <num_da_regra>
sudo ufw status numbered

```

### 12. Testar SSH (apenas porta 4242, sem `root`)

```sh
# Confirmar presença e serviço ativo
which ssh
sudo service ssh status
sudo grep -E "Port|PermitRootLogin" /etc/ssh/sshd_config

# Tentar conectar como root (deve falhar / negar permissão)
ssh root@localhost -p 4242

# Conectar com o novo usuário (deve funcionar)
ssh name_user@localhost -p 4242

```

### 13. Demonstrar `monitoring.sh` e `cron`

```sh
# Mostrar o código do script
cat /usr/local/bin/monitoring.sh

# Executar manualmente para teste
sudo /usr/local/bin/monitoring.sh

# Verificar agendamento atual (@reboot e a cada 10 minutos)
sudo crontab -l

# Alterar para rodar a cada 1 minuto durante a avaliação
sudo crontab -e
# Trocar */10 * * * * por:
# */1 * * * * /usr/local/bin/monitoring.sh
```

**Como fazer o script parar de rodar sem alterar o arquivo do script:**

1. Rode `sudo crontab -e` e comente as linhas do `monitoring.sh` (adicionando `#` no início) — ou pare o serviço com `sudo systemctl stop cron && sudo systemctl disable cron`.
2. Reinicie a VM com `sudo reboot`.
3. Confirme que o script continua no mesmo lugar, com as mesmas permissões e sem modificações:
```sh
ls -l /usr/local/bin/monitoring.sh
```

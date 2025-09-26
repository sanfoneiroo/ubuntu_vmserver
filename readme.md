# Servidor HTTP Local com Envio de Mensagens e Área de Downloads
Sobre o projeto

Este projeto foi criado como um experimento de comunicação e compartilhamento de arquivos entre um host e uma máquina virtual (VM), utilizando apenas ferramentas livres: Ubuntu e Python.

A principal ideia é facilitar a troca de arquivos e mensagens de texto entre o sistema principal (host) e a máquina virtual, sem depender de serviços externos ou configurações complexas de rede.
Tudo roda dentro do próprio computador, servindo como um pequeno laboratório de estudos em infraestrutura, redes e servidores web.

## Funcionalidades

Servidor HTTP simples escrito em Python (sem frameworks)

Página inicial (index.html) acessível via navegador

Área de downloads com acesso direto a arquivos dentro de /docs

Área de mensagens, onde é possível:

Enviar mensagens de texto a partir de um formulário web

Gerar automaticamente um arquivo .txt para cada mensagem recebida

Salvar os arquivos com data e hora dentro da pasta /msg

Permissões ajustadas para acesso e leitura sem restrições locais

## Estrutura do projeto

servidor-http-local
├── server.py (código principal do servidor)
├── index.html (página inicial com links e formulário de envio)
├── docs/ (pasta compartilhada para downloads)
│ ├── arquivo1.pdf
│ └── ...
└── msg/ (pasta onde ficam salvas as mensagens enviadas)
├── mensagem_20250925-210501.txt
└── ...

## Como executar

Certifique-se de ter o Python 3 instalado na VM (Ubuntu):
python3 --version

Coloque todos os arquivos (server.py, index.html, docs, msg) na mesma pasta.

Execute o servidor:
sudo python3 server.py

Configure o port forwarding na sua máquina virtual (por exemplo, VirtualBox ou VMware).
Direcione a porta 8080 do host para a porta 80 da VM, ou para a porta definida no script Python.
Exemplo de configuração:

Host Port: 8080

Guest Port: 80

Acesse pelo navegador no computador host (ou outro dispositivo na mesma rede):
http://127.0.0.1:8080/

Se estiver em uma rede local, use o IP da VM:
http://ip_do_pc:8080/

## Permissões

Se ocorrer erro de acesso às pastas docs ou msg, ajuste as permissões com:
sudo chmod -R 755 docs msg

Isso garante que os arquivos possam ser listados e baixados diretamente pelo navegador.

## Objetivos educacionais

Este projeto faz parte de um processo de aprendizado e exploração prática de:

Administração e automação em Ubuntu/Linux

Conceitos de servidores HTTP

Comunicação local entre host e VM

Estrutura de diretórios e permissões

Programação de servidores simples com Python puro

## Próximos passos

Adicionar autenticação opcional

Registrar logs de acesso

Explorar HTTPS local (com certificado autoassinado)

## Autor

Erwin de Mattos Kuchenbecker
Músico, educador e estudante de tecnologia, explorando soluções livres para integração entre arte, infraestrutura e automação.

## Licença

Este projeto é distribuído livremente sob a Licença MIT.
Sinta-se à vontade para estudar, modificar e reutilizar o código.
# Tickets de TI

Pequena aplicação para Windows para registar pedidos e incidentes de apoio informático, como um sistema de tickets simples e pessoal. Os dados ficam guardados **no teu computador**, numa base de dados SQLite, sem contas nem servidores.

## O que faz

- Regista tickets com requerente, serviço, tipo (incidente ou pedido), categoria, prioridade, estado, prazo, equipamento, tempo gasto, descrição e solução.
- Lista de serviços organizada por divisões (editável, ver mais abaixo).
- Dashboard mensal: tickets abertos e em atraso, resolvidos, horas, tempo médio de resolução, tickets por serviço, problemas que se repetem e pendentes mais antigos.
- Exporta para CSV (abre no Excel) e faz cópia em JSON.
- Cópia de segurança automática diária.

## Como usar

### Opção 1: só quero usar a aplicação (recomendado)

Não precisas de instalar nada.

1. Abre a secção **[Releases](../../releases)** deste repositório.
2. Descarrega o ficheiro `TicketsTI.exe`.
3. Faz duplo clique para abrir.

> O Windows pode mostrar um aviso do SmartScreen, porque o programa não tem assinatura digital. Clica em **Mais informações → Executar mesmo assim**. Alguns antivírus também podem dar falsos alarmes em programas deste tipo; se tiveres dúvidas, usa a Opção 2 e revê o código.

### Opção 2: quero o código (ou gerar eu o .exe)

1. Descarrega o código: **Code → Download ZIP** e descomprime.
2. Instala o [Python](https://www.python.org/downloads/) e marca a opção **Add python.exe to PATH**.
3. Abre o PowerShell **na pasta onde está o `app.py`** (na barra de endereço do Explorador, escreve `powershell` e carrega em Enter) e corre, um de cada vez:

```
py -m pip install -r requirements.txt
py app.py
```

4. Para gerar o teu próprio `TicketsTI.exe`:

```
.\build.bat
```

O programa fica em `dist\TicketsTI.exe`.

## Requisitos

- Windows 10 ou 11 (a janela usa o motor do Edge, que já vem instalado).
- Python 3 apenas na Opção 2.

## Onde ficam os dados

- Base de dados: `Documentos\TicketsTI\tickets.db`
- Cópias diárias automáticas (as últimas 30): `Documentos\TicketsTI\copias\`
- Para usar outra pasta, define a variável de ambiente `TICKETS_DB` com o caminho do ficheiro `.db`.

**Faz cópias do `tickets.db` para outro sítio** (pen, pasta de rede) de vez em quando. As cópias automáticas ficam no mesmo computador e não te protegem se ele avariar.

## Personalizar

- **Lista de serviços:** edita a constante `SERV` no ficheiro `ui/index.html`. Dentro da aplicação também podes acrescentar serviços novos em *+ Adicionar serviço…*.
- **Categorias, estados e prioridades:** estão no mesmo ficheiro, nas constantes `CATS`, `EST` e `PRI`.

## Atualizar

Descarrega a nova versão e substitui o `TicketsTI.exe`. A base de dados está separada do programa, por isso os teus tickets não são afetados.

## Licença

Distribuído sob a licença MIT (ver ficheiro `LICENSE`). O programa é fornecido "tal como está", sem garantias.

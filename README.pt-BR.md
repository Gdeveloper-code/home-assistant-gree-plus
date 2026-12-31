# Gree Plus para Home Assistant

[English](README.md) | [Deutsch](README.de.md) | [Español](README.es.md) | [Français](README.fr.md) | [Português (Brasil)](README.pt-BR.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | [简体中文](README.zh-Hans.md) | [繁體中文](README.zh-Hant.md)

Conecte aparelhos de ar-condicionado GREE+ compatíveis ao Home Assistant.

## Recursos

- Controle de energia, modo HVAC, temperatura desejada e velocidade do ventilador.
- Compatibilidade com Celsius, Fahrenheit e intervalos de temperatura dependentes do modelo.
- Atualização de estado após a configuração e os comandos de controle.
- Atualização manual sem consulta contínua em segundo plano.

## Requisitos

- Home Assistant 2026.9.1 ou mais recente.
- Uma conta GREE+ com pelo menos um aparelho de ar-condicionado compatível.
- Acesso do Home Assistant à Internet e ao serviço de nuvem.

## Instalação

### Home Assistant 2026.11 ou posterior

1. Abra **Configurações > Marketplace** e pesquise por **Gree Plus**.
2. Abra **Gree Plus**, selecione **Instalar** e confirme a instalação.
3. Siga as instruções de configuração. Se você fechar a tela de configuração, poderá adicionar **Gree Plus** em **Configurações > Dispositivos e serviços > Adicionar integração**.

### Home Assistant 2026.9.1 a 2026.10.x

1. Abra o **HACS** e pesquise por **Gree Plus** no catálogo padrão.
2. Baixe **Gree Plus** e reinicie o Home Assistant.
3. Abra **Configurações > Dispositivos e serviços > Adicionar integração**, selecione **Gree Plus** e siga as instruções de configuração.

## Configuração

Selecione a região da conta e entre com a conta GREE+ associada aos dispositivos. O Home Assistant armazena os dados da sessão de autenticação para que a integração possa se reconectar.

Se for solicitada uma verificação adicional, abra o link de acesso exibido pelo Home Assistant, conclua a verificação no navegador e cole o endereço completo `http://localhost/...` da barra de endereços. Não envie repetidamente o formulário de credenciais.

## Comportamento de atualização

A integração não faz consultas contínuas. Ela solicita o estado durante a configuração, após comandos de controle e quando uma atualização manual da entidade é solicitada. Alterações feitas fora do Home Assistant podem não aparecer até a próxima atualização.

## Limitações

- Os controles compatíveis se limitam a energia, modo, temperatura desejada e velocidade do ventilador.
- Os modos disponíveis e os intervalos de temperatura dependem dos recursos do dispositivo.
- O funcionamento depende da disponibilidade e da compatibilidade do serviço de nuvem.

## Suporte e privacidade

Relate problemas no rastreador de issues do repositório. Antes de anexar diagnósticos ou registros, remova identificadores da conta, dados de autenticação, identificadores e nomes de dispositivos e informações de localização.

## Isenção de responsabilidade

Este projeto é desenvolvido e mantido exclusivamente como uma integração do Home Assistant. Os mantenedores não oferecem suporte nem endossam seu uso em produtos ou serviços comerciais não relacionados.

Este projeto não é afiliado, endossado nem mantido pela Gree Electric Appliances, Inc. GREE e as marcas relacionadas pertencem aos seus respectivos proprietários. O serviço de nuvem pode mudar ou ficar indisponível sem aviso. Use esta integração por sua conta e risco, revise as automações antes de ativá-las e mantenha acesso a um método oficial de controle. Os mantenedores não se responsabilizam por interrupções do serviço, operação involuntária dos dispositivos, perda de dados ou danos resultantes.

## Licença

MIT

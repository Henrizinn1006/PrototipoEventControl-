Protótipo EventControl — Testes de Funcionalidades

Protótipo desenvolvido para validação prática das principais funcionalidades do sistema EventControl, com foco em testes de regras de negócio, fluxo de dados e comportamento da aplicação antes da consolidação da versão final.

Este projeto foi utilizado como ambiente de experimentação para garantir estabilidade, organização e eficiência na implementação do sistema principal.

Objetivo

Validar e testar funcionalidades essenciais do EventControl em um ambiente controlado, permitindo ajustes rápidos na lógica de negócio e na estrutura do sistema.

Funcionalidades testadas
Criação e gerenciamento de eventos
Cadastro de categorias
Cadastro de itens com controle de estoque
Associação de itens a eventos
Controle de quantidade utilizada por evento
Atualização de estoque com base em uso real
Estrutura de rotas da API
Validação de dados
Integração inicial com interface
Tecnologias utilizadas

Backend:

Python
FastAPI

Interface (protótipo):

Tkinter

Banco de dados:

MySQL

Outros:

APIs REST
Testes manuais de fluxo
Estrutura do sistema

O protótipo segue uma estrutura simplificada para facilitar testes e ajustes rápidos:

backend/
main.py
database.py
models/
routes/

interface/
telas/
componentes/

database/
models.sql

Modelo de funcionamento

O sistema simula o fluxo principal do EventControl:

Usuário cria categorias
Usuário cadastra itens dentro das categorias
Itens possuem quantidade total em estoque
Eventos são criados
Itens são associados aos eventos com quantidade utilizada
O sistema calcula automaticamente a disponibilidade de cada item
Regras de negócio validadas
Estoque não pode ser ultrapassado
Itens utilizados em eventos ativos impactam diretamente na disponibilidade
Atualizações de quantidade devem refletir em tempo real
Separação de dados por usuário (multiusuário)
Consistência entre eventos e catálogo
Finalidade do protótipo

Este projeto não tem como objetivo ser uma versão final, mas sim:

Validar lógica do sistema
Testar estrutura de dados
Simular cenários reais de uso
Identificar melhorias antes da implementação definitiva
Aprendizados
Estruturação de APIs com FastAPI
Modelagem de banco de dados para controle de estoque
Implementação de regras de negócio
Integração entre backend e interface
Testes de fluxo completo de aplicação
Status do projeto

Protótipo finalizado para validação.

As funcionalidades testadas foram posteriormente utilizadas na evolução do sistema principal EventControl.

Autor

Henrique Tavares
Desenvolvedor em formação focado em backend e desenvolvimento de sistemas completos.

Observação

Este projeto foi desenvolvido exclusivamente para testes e validação interna, servindo como base para a construção do sistema EventControl.

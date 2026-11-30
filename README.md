# Guias do Argos

Biblioteca de guias de conquistas usada pelo **Argos**, a sobreposição que mostra as conquistas da Steam
do jogo aberto e avisa dos **perdíveis** antes do ponto sem retorno.

## Baixar o Argos

**[Baixar o Argos.zip (Windows)](https://github.com/ErKDev01/argos-guias/releases/latest/download/Argos.zip)**

1. Descompacte o zip em qualquer pasta.
2. Abra o **Argos.exe**.
3. Se o Windows mostrar "O Windows protegeu o computador", clique em **Mais informações → Executar assim mesmo**.

Precisa da Steam instalada. Os arquivos `.json` deste repositório são os guias: não é preciso baixá-los,
o Argos faz isso sozinho.

## Guias

O Argos baixa daqui, sozinho, o guia de cada jogo instalado no PC. Não é preciso fazer nada.

## Jogos com guia

Veja a lista em [`indice.json`](indice.json).

## Pedir um guia

No Argos, abra um jogo sem guia e clique em **Pedir guia deste jogo**. Isso abre um pedido aqui
(*Issues*) já preenchido com o nome e o número do jogo na Steam.

## Regras dos guias

- **Nada inventado.** Todo dado vem de guias reais (PowerPyx, TrueAchievements, PSNProfiles, Steam etc.),
  listados em `"fontes"`.
- O que não foi confirmado fica marcado com `"conferir": true` (ou com o texto `CONFERIR`), e o Argos
  mostra um aviso nesse item.
- Um arquivo por jogo, em `guias/<steam_appid>.json`, no formato `versao_schema: 2` do Argos.
- Depois de adicionar ou mudar um guia, rode `python gerar_indice.py` para atualizar o `indice.json`.

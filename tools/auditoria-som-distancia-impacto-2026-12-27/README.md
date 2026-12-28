# Auditoria som por distância/lado + efeitos de impacto — 2026-12-27

Local, sem subir, sem CI, não pronto. **Está em 65%, faltam 35%**,
gate fechado, Jhonatan fora. Versões: Mobile 0.367.0/code430
(inalterado, referência), 3DS **0.349.0**, R36S **2.239.0**
(154 pinos).

## Defeito provado e corrigido (3DS + R36S; Mobile já fazia certo)

Canônico Mobile: som de lutador com pan pela posição na tela
(`(x/VW)*1,5−0,75`, teto ±0,8, lei de potência igual), volume
meu 0,92 / oponente 0,52; menu/narrador no centro.

- **3DS:** 26 sons de lutador soavam no centro mesmo com o lutador
  no canto (soco/chute/especial/único/taunt/pulo/dash/queda/
  pouso/direcional/pato, luta + convidado/replay) — só impacto/
  defesa/passo/entrada já tinham pan. Convertidos pra
  `somTocarPos(..., (l->x−200)/200)`; menu/anúncio/seleção e o
  quack da cena final seguem no centro.
- **R36S:** a saída era **mono** (`channels=1`, sem pan nenhum):
  impacto no canto soava no centro. Agora estéreo: voz com pan
  (lei de potência igual ao Mobile), pan do ponto de contato em
  `aplicaDanoEx` (impacto/defesa/armadura/escape, igual à
  faísca) e pan do lutador em `comecaGolpe`/super; música,
  ambiente, narrador, menu, vitória e attract no centro.

## Auditado limpo nas três

- Faísca/anel/lascas nascem no centro exato da sobreposição
  hitbox × hurtbox (projétil e clash idem); sem contato, sem
  faísca. Altura segue a caixa (alto/baixo/aéreo).
- Flash de 1 frame no defensor (não no atacante), cor por tipo/
  estilo; tremor proporcional ao dano.
- Volume por distância entre lutadores não existe em nenhuma
  (só meu/oponente no Mobile) — sem canônico pra importar,
  registrado, não inventado.

## Evidência (host, não é aparelho)

- `testar_auditoria_som_distancia_impacto.py`: antes FALHAS 5
  (20+ sites 3DS sem pan no recorte + R36S mono), depois 14/14 OK.
- 3DS `tools/check_syntax.sh`: OK.
- R36S `make teste` headless: TESTE HEADLESS: OK.
- Capturas reais host R36S 2.239.0 (faísca no contato, HUD ok):
  `r36s-ports/aquela-galera/capturas-reais/auditoria-som-distancia-impacto-2026-12-27/`
  frame32 (garra conectando, PRIMEIRO GOLPE) e frame59.
- Backups pré-correção nesta pasta. Mobile sem mudança.

Próximo sistema sugerido: câmera/zoom × posição dos lutadores
ou plateia/cenário vivo. Aparelho real e subida só quando o
Guigo mandar.

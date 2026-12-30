#!/usr/bin/env python3
"""Remapeia clips: 24 gl30_* Gil substituem referencia repetida sem hit (derivados zerados), ticks/caixas intactos. Blend 0. Versao 0.601.0/code664 -> 0.602.0/code665. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "entrada_prep": (['CLIP_ENTRADA_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL','CLIP_ANDAR_GIL','CLIP_CORRER_GIL','CLIP_PULAR_GIL','CLIP_DASH_FRENTE_GIL','CLIP_DASH_TRAS_GIL','CLIP_CAIR_GIL','CLIP_SOCO_GIL','CLIP_CHUTE_GIL','CLIP_ESPECIAL_GIL','CLIP_SUPER_GIL','CLIP_TONTO_JHONATAN','CLIP_TAUNT_JHONATAN','CLIP_VITORIA_JHONATAN','CLIP_DERROTA_JHONATAN'], 0.1, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "entrada_volta": (['CLIP_ENTRADA_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL','CLIP_ANDAR_GIL','CLIP_CORRER_GIL','CLIP_PULAR_GIL','CLIP_DASH_FRENTE_GIL','CLIP_DASH_TRAS_GIL','CLIP_CAIR_GIL','CLIP_SOCO_GIL','CLIP_CHUTE_GIL','CLIP_ESPECIAL_GIL','CLIP_SUPER_GIL','CLIP_TONTO_JHONATAN','CLIP_TAUNT_JHONATAN','CLIP_VITORIA_JHONATAN','CLIP_DERROTA_JHONATAN'], 0.9, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "idle_prep": (['CLIP_IDLE_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL','CLIP_ANDAR_GIL','CLIP_CORRER_GIL','CLIP_PULAR_GIL','CLIP_DASH_FRENTE_GIL','CLIP_DASH_TRAS_GIL','CLIP_CAIR_GIL','CLIP_SOCO_GIL','CLIP_CHUTE_GIL','CLIP_ESPECIAL_GIL','CLIP_SUPER_GIL','CLIP_TONTO_JHONATAN','CLIP_TAUNT_JHONATAN','CLIP_VITORIA_JHONATAN','CLIP_DERROTA_JHONATAN'], 0.1, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "idle_volta": (['CLIP_IDLE_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL','CLIP_ANDAR_GIL','CLIP_CORRER_GIL','CLIP_PULAR_GIL','CLIP_DASH_FRENTE_GIL','CLIP_DASH_TRAS_GIL','CLIP_CAIR_GIL','CLIP_SOCO_GIL','CLIP_CHUTE_GIL','CLIP_ESPECIAL_GIL','CLIP_SUPER_GIL','CLIP_TONTO_JHONATAN','CLIP_TAUNT_JHONATAN','CLIP_VITORIA_JHONATAN','CLIP_DERROTA_JHONATAN'], 0.9, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "andar_prep": (['CLIP_ANDAR_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL','CLIP_ANDAR_GIL','CLIP_CORRER_GIL','CLIP_PULAR_GIL','CLIP_DASH_FRENTE_GIL','CLIP_DASH_TRAS_GIL','CLIP_CAIR_GIL','CLIP_SOCO_GIL','CLIP_CHUTE_GIL','CLIP_ESPECIAL_GIL','CLIP_SUPER_GIL','CLIP_TONTO_JHONATAN','CLIP_TAUNT_JHONATAN','CLIP_VITORIA_JHONATAN','CLIP_DERROTA_JHONATAN'], 0.1, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "andar_volta": (['CLIP_ANDAR_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL','CLIP_ANDAR_GIL','CLIP_CORRER_GIL','CLIP_PULAR_GIL','CLIP_DASH_FRENTE_GIL','CLIP_DASH_TRAS_GIL','CLIP_CAIR_GIL','CLIP_SOCO_GIL','CLIP_CHUTE_GIL','CLIP_ESPECIAL_GIL','CLIP_SUPER_GIL','CLIP_TONTO_JHONATAN','CLIP_TAUNT_JHONATAN','CLIP_VITORIA_JHONATAN','CLIP_DERROTA_JHONATAN'], 0.9, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "correr_prep": (['CLIP_CORRER_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL','CLIP_ANDAR_GIL','CLIP_CORRER_GIL','CLIP_PULAR_GIL','CLIP_DASH_FRENTE_GIL','CLIP_DASH_TRAS_GIL','CLIP_CAIR_GIL','CLIP_SOCO_GIL','CLIP_CHUTE_GIL','CLIP_ESPECIAL_GIL','CLIP_SUPER_GIL','CLIP_TONTO_JHONATAN','CLIP_TAUNT_JHONATAN','CLIP_VITORIA_JHONATAN','CLIP_DERROTA_JHONATAN'], 0.1, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "correr_volta": (['CLIP_CORRER_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL','CLIP_ANDAR_GIL','CLIP_CORRER_GIL','CLIP_PULAR_GIL','CLIP_DASH_FRENTE_GIL','CLIP_DASH_TRAS_GIL','CLIP_CAIR_GIL','CLIP_SOCO_GIL','CLIP_CHUTE_GIL','CLIP_ESPECIAL_GIL','CLIP_SUPER_GIL','CLIP_TONTO_JHONATAN','CLIP_TAUNT_JHONATAN','CLIP_VITORIA_JHONATAN','CLIP_DERROTA_JHONATAN'], 0.9, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "pular_prep": (['CLIP_PULAR_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL','CLIP_ANDAR_GIL','CLIP_CORRER_GIL','CLIP_PULAR_GIL','CLIP_DASH_FRENTE_GIL','CLIP_DASH_TRAS_GIL','CLIP_CAIR_GIL','CLIP_SOCO_GIL','CLIP_CHUTE_GIL','CLIP_ESPECIAL_GIL','CLIP_SUPER_GIL','CLIP_TONTO_JHONATAN','CLIP_TAUNT_JHONATAN','CLIP_VITORIA_JHONATAN','CLIP_DERROTA_JHONATAN'], 0.1, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "pular_volta": (['CLIP_PULAR_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL','CLIP_ANDAR_GIL','CLIP_CORRER_GIL','CLIP_PULAR_GIL','CLIP_DASH_FRENTE_GIL','CLIP_DASH_TRAS_GIL','CLIP_CAIR_GIL','CLIP_SOCO_GIL','CLIP_CHUTE_GIL','CLIP_ESPECIAL_GIL','CLIP_SUPER_GIL','CLIP_TONTO_JHONATAN','CLIP_TAUNT_JHONATAN','CLIP_VITORIA_JHONATAN','CLIP_DERROTA_JHONATAN'], 0.9, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "dash_frente_prep": (['CLIP_DASH_FRENTE_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL','CLIP_ANDAR_GIL','CLIP_CORRER_GIL','CLIP_PULAR_GIL','CLIP_DASH_FRENTE_GIL','CLIP_DASH_TRAS_GIL','CLIP_CAIR_GIL','CLIP_SOCO_GIL','CLIP_CHUTE_GIL','CLIP_ESPECIAL_GIL','CLIP_SUPER_GIL','CLIP_TONTO_JHONATAN','CLIP_TAUNT_JHONATAN','CLIP_VITORIA_JHONATAN','CLIP_DERROTA_JHONATAN'], 0.1, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "dash_frente_volta": (['CLIP_DASH_FRENTE_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL','CLIP_ANDAR_GIL','CLIP_CORRER_GIL','CLIP_PULAR_GIL','CLIP_DASH_FRENTE_GIL','CLIP_DASH_TRAS_GIL','CLIP_CAIR_GIL','CLIP_SOCO_GIL','CLIP_CHUTE_GIL','CLIP_ESPECIAL_GIL','CLIP_SUPER_GIL','CLIP_TONTO_JHONATAN','CLIP_TAUNT_JHONATAN','CLIP_VITORIA_JHONATAN','CLIP_DERROTA_JHONATAN'], 0.9, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "dash_tras_prep": (['CLIP_DASH_TRAS_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL','CLIP_ANDAR_GIL','CLIP_CORRER_GIL','CLIP_PULAR_GIL','CLIP_DASH_FRENTE_GIL','CLIP_DASH_TRAS_GIL','CLIP_CAIR_GIL','CLIP_SOCO_GIL','CLIP_CHUTE_GIL','CLIP_ESPECIAL_GIL','CLIP_SUPER_GIL','CLIP_TONTO_JHONATAN','CLIP_TAUNT_JHONATAN','CLIP_VITORIA_JHONATAN','CLIP_DERROTA_JHONATAN'], 0.1, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "dash_tras_volta": (['CLIP_DASH_TRAS_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL','CLIP_ANDAR_GIL','CLIP_CORRER_GIL','CLIP_PULAR_GIL','CLIP_DASH_FRENTE_GIL','CLIP_DASH_TRAS_GIL','CLIP_CAIR_GIL','CLIP_SOCO_GIL','CLIP_CHUTE_GIL','CLIP_ESPECIAL_GIL','CLIP_SUPER_GIL','CLIP_TONTO_JHONATAN','CLIP_TAUNT_JHONATAN','CLIP_VITORIA_JHONATAN','CLIP_DERROTA_JHONATAN'], 0.9, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "esquiva_prep": (['CLIP_ESQUIVA_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL','CLIP_ANDAR_GIL','CLIP_CORRER_GIL','CLIP_PULAR_GIL','CLIP_DASH_FRENTE_GIL','CLIP_DASH_TRAS_GIL','CLIP_CAIR_GIL','CLIP_SOCO_GIL','CLIP_CHUTE_GIL','CLIP_ESPECIAL_GIL','CLIP_SUPER_GIL','CLIP_TONTO_JHONATAN','CLIP_TAUNT_JHONATAN','CLIP_VITORIA_JHONATAN','CLIP_DERROTA_JHONATAN'], 0.1, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "esquiva_volta": (['CLIP_ESQUIVA_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL','CLIP_ANDAR_GIL','CLIP_CORRER_GIL','CLIP_PULAR_GIL','CLIP_DASH_FRENTE_GIL','CLIP_DASH_TRAS_GIL','CLIP_CAIR_GIL','CLIP_SOCO_GIL','CLIP_CHUTE_GIL','CLIP_ESPECIAL_GIL','CLIP_SUPER_GIL','CLIP_TONTO_JHONATAN','CLIP_TAUNT_JHONATAN','CLIP_VITORIA_JHONATAN','CLIP_DERROTA_JHONATAN'], 0.9, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "rolamento_prep": (['CLIP_ROLAMENTO_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL','CLIP_ANDAR_GIL','CLIP_CORRER_GIL','CLIP_PULAR_GIL','CLIP_DASH_FRENTE_GIL','CLIP_DASH_TRAS_GIL','CLIP_CAIR_GIL','CLIP_SOCO_GIL','CLIP_CHUTE_GIL','CLIP_ESPECIAL_GIL','CLIP_SUPER_GIL','CLIP_TONTO_JHONATAN','CLIP_TAUNT_JHONATAN','CLIP_VITORIA_JHONATAN','CLIP_DERROTA_JHONATAN'], 0.1, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "rolamento_volta": (['CLIP_ROLAMENTO_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL','CLIP_ANDAR_GIL','CLIP_CORRER_GIL','CLIP_PULAR_GIL','CLIP_DASH_FRENTE_GIL','CLIP_DASH_TRAS_GIL','CLIP_CAIR_GIL','CLIP_SOCO_GIL','CLIP_CHUTE_GIL','CLIP_ESPECIAL_GIL','CLIP_SUPER_GIL','CLIP_TONTO_JHONATAN','CLIP_TAUNT_JHONATAN','CLIP_VITORIA_JHONATAN','CLIP_DERROTA_JHONATAN'], 0.9, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "agachar_prep": (['CLIP_AGACHAR_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL','CLIP_ANDAR_GIL','CLIP_CORRER_GIL','CLIP_PULAR_GIL','CLIP_DASH_FRENTE_GIL','CLIP_DASH_TRAS_GIL','CLIP_CAIR_GIL','CLIP_SOCO_GIL','CLIP_CHUTE_GIL','CLIP_ESPECIAL_GIL','CLIP_SUPER_GIL','CLIP_TONTO_JHONATAN','CLIP_TAUNT_JHONATAN','CLIP_VITORIA_JHONATAN','CLIP_DERROTA_JHONATAN'], 0.1, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "agachar_volta": (['CLIP_AGACHAR_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL','CLIP_ANDAR_GIL','CLIP_CORRER_GIL','CLIP_PULAR_GIL','CLIP_DASH_FRENTE_GIL','CLIP_DASH_TRAS_GIL','CLIP_CAIR_GIL','CLIP_SOCO_GIL','CLIP_CHUTE_GIL','CLIP_ESPECIAL_GIL','CLIP_SUPER_GIL','CLIP_TONTO_JHONATAN','CLIP_TAUNT_JHONATAN','CLIP_VITORIA_JHONATAN','CLIP_DERROTA_JHONATAN'], 0.9, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "apanhar_prep": (['CLIP_APANHAR_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL','CLIP_ANDAR_GIL','CLIP_CORRER_GIL','CLIP_PULAR_GIL','CLIP_DASH_FRENTE_GIL','CLIP_DASH_TRAS_GIL','CLIP_CAIR_GIL','CLIP_SOCO_GIL','CLIP_CHUTE_GIL','CLIP_ESPECIAL_GIL','CLIP_SUPER_GIL','CLIP_TONTO_JHONATAN','CLIP_TAUNT_JHONATAN','CLIP_VITORIA_JHONATAN','CLIP_DERROTA_JHONATAN'], 0.1, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "apanhar_volta": (['CLIP_APANHAR_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL','CLIP_ANDAR_GIL','CLIP_CORRER_GIL','CLIP_PULAR_GIL','CLIP_DASH_FRENTE_GIL','CLIP_DASH_TRAS_GIL','CLIP_CAIR_GIL','CLIP_SOCO_GIL','CLIP_CHUTE_GIL','CLIP_ESPECIAL_GIL','CLIP_SUPER_GIL','CLIP_TONTO_JHONATAN','CLIP_TAUNT_JHONATAN','CLIP_VITORIA_JHONATAN','CLIP_DERROTA_JHONATAN'], 0.9, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "cair_prep": (['CLIP_CAIR_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL','CLIP_ANDAR_GIL','CLIP_CORRER_GIL','CLIP_PULAR_GIL','CLIP_DASH_FRENTE_GIL','CLIP_DASH_TRAS_GIL','CLIP_CAIR_GIL','CLIP_SOCO_GIL','CLIP_CHUTE_GIL','CLIP_ESPECIAL_GIL','CLIP_SUPER_GIL','CLIP_TONTO_JHONATAN','CLIP_TAUNT_JHONATAN','CLIP_VITORIA_JHONATAN','CLIP_DERROTA_JHONATAN'], 0.1, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "cair_volta": (['CLIP_CAIR_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL','CLIP_ANDAR_GIL','CLIP_CORRER_GIL','CLIP_PULAR_GIL','CLIP_DASH_FRENTE_GIL','CLIP_DASH_TRAS_GIL','CLIP_CAIR_GIL','CLIP_SOCO_GIL','CLIP_CHUTE_GIL','CLIP_ESPECIAL_GIL','CLIP_SUPER_GIL','CLIP_TONTO_JHONATAN','CLIP_TAUNT_JHONATAN','CLIP_VITORIA_JHONATAN','CLIP_DERROTA_JHONATAN'], 0.9, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO30_GIL_2026_12_29" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"gl30_{pose}"
        candidatos, frac_alvo, ressalva = MAPA[pose]; achou = None
        for cname in candidatos:
            if cname not in clips: continue
            ini, fim = clips[cname]
            frames = list(frame_re.finditer(kt[ini:fim])); cand = []
            for i, fm in enumerate(frames):
                token, params = fm.group(1), fm.group(3)
                if not token.startswith("g2_b_") or "hit" in params: continue
                pos = ini + fm.start(1)
                if pos in usados: continue
                esc = re.search(r'escY = ([\d.]+)f', params)
                dist = abs(float(esc.group(1))-1) if esc else .05
                cand.append((dist+abs(i/max(1,len(frames)-1)-frac_alvo)*.5, pos, token, cname, i))
            if cand:
                cand.sort(); achou = cand[0]; break
        if not achou:
            # blend esgotado: referencia repetida sem hit no clip proprio/vizinho
            from collections import Counter
            for cname in candidatos:
                if cname not in clips: continue
                ini, fim = clips[cname]
                frames = list(frame_re.finditer(kt[ini:fim]))
                cont = Counter(fm.group(1) for fm in frames)
                cand = []
                for i, fm in enumerate(frames):
                    token, params = fm.group(1), fm.group(3)
                    if "hit" in params or token.startswith(("gl30_","g2_b_")): continue
                    if cont[token] < 2: continue
                    pos = ini + fm.start(1)
                    if pos in usados: continue
                    esc = re.search(r'escY = ([\d.]+)f', params)
                    dist = abs(float(esc.group(1))-1) if esc else .05
                    cand.append((dist+abs(i/max(1,len(frames)-1)-frac_alvo)*.5, pos, token, cname, i))
                if cand:
                    cand.sort(); achou = cand[0]
                    ressalva = ressalva + "; referencia repetida sem hit (blend esgotado)"
                    break
        if not achou: raise SystemExit(f"SEM SLOT {pose}")
        _, pos, token, cname, idx = achou; usados.add(pos)
        trocas.append((pos, token, alvo, cname, idx, ressalva))
    for pos, token, alvo, *_ in sorted(trocas, reverse=True):
        assert kt[pos:pos+len(token)] == token
        kt = kt[:pos]+alvo+kt[pos+len(token):]
    poses = [i["pose"] for i in MAN["poses"]]
    linhas = "\n".join(f'        "gl30_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.602.0 triplo30 Gil: canvas 520 pes na base\n"
           "    private fun fatorPoseGl3020261229(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseRf3020261229(pose) ?:\n        1f"
    assert kt.count(ancora) == 1, kt.count(ancora)
    kt = kt.replace(ancora, "        fatorPoseRf3020261229(pose) ?:\n        fatorPoseGl3020261229(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"gl30_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO29_GIL = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.602.0 triplo30 Gil (so gil; Sombra copia le a pasta gil)\n"
                    f"    private val POSES_PRELOAD_TRIPLO30_GIL = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO29_GIL\n"
    assert kt.count(ramo) == 1, kt.count(ramo)
    kt = kt.replace(ramo, "                        POSES_PRELOAD_TRIPLO29_GIL +\n                        POSES_PRELOAD_TRIPLO30_GIL\n", 1)
    velho = 'private val VERSAO_JOGO = "0.601.0" /* TRIPLO30_RAFAEL_2026_12_29'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.602.0" /* TRIPLO30_GIL_2026_12_29: '
            '24 poses novas gl30_* do Gil Kurtinho prep/volta de entrada/idle/andar/correr/pular/dash_frente/dash_tras/esquiva/rolamento/agachar/apanhar/cair (folhas chroma magenta da direcao aprovada 2026-12-24 + contato triplo29, magrao bracos finos topo descolorido bigode fino faixa no queixo piercing faixa vermelha na cintura cambaleando, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo) canvas 520, '
            'cada uma substituindo referencia repetida sem hit do clip proprio/vizinho declarado, ticks/caixas '
            'intactos (derivados zerados, Gil 672->696 poses novas); '
            'fatorPoseGl3020261229 1.1818f, preload so gil, Sombra sem duplicar; '
            'ressalvas bracos definidos alguns, voltas le guarda, rolamento sem bola, cair diagonal/ajoelhado, ativas sem hit; Jhonatan fora; local sem subir ainda, nao pronto */ '
            '// 0.601.0 /* TRIPLO30_RAFAEL_2026_12_29')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 664" in g and 'versionName = "0.601.0"' in g
    GRADLE.write_text(g.replace('versionCode = 664','versionCode = 665').replace('versionName = "0.601.0"','versionName = "0.602.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.602.0/665 trocas",len(trocas), "blend", kt.count('QuadroAnim("g2_b_'))
if __name__ == "__main__": main()

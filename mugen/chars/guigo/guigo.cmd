; Guigo Fighters - comandos do Guigo
; Magia das trevas: equilibrado-rapido.
[Remap]
x = x
y = y
z = z
a = a
b = b
c = c
s = s

[Defaults]
command.time = 15
command.buffer.time = 1

; ---------- Comandos ----------
[Command]
name = "orbe_trevas"
command = ~D, DF, F, x
time = 20

[Command]
name = "orbe_trevas_forte"
command = ~D, DF, F, y
time = 20

[Command]
name = "avanco_sombrio"
command = ~D, DB, B, x
time = 20

[Command]
name = "teleporte_sombra"
command = ~F, D, DF, x
time = 20

[Command]
name = "onda_trevas"
command = ~D, D, x
time = 20

[Command]
name = "taunt_guitarra"
command = s

[Command]
name = "taunt_estala_dedos"
command = D+s

; ---------- Estados a partir dos comandos ----------
[Statedef -1]

[State -1, Orbe das Trevas]
type = ChangeState
value = 1000
triggerall = command = "orbe_trevas"
trigger1 = statetype != A
trigger1 = ctrl

[State -1, Avanco Sombrio]
type = ChangeState
value = 1010
triggerall = command = "avanco_sombrio"
trigger1 = statetype != A
trigger1 = ctrl

[State -1, Teleporte de Sombra]
type = ChangeState
value = 1020
triggerall = command = "teleporte_sombra"
trigger1 = ctrl

[State -1, Onda de Trevas]
type = ChangeState
value = 1030
triggerall = command = "onda_trevas"
trigger1 = statetype != A
trigger1 = ctrl

[State -1, Taunt Guitarra Invisivel]
type = ChangeState
value = 195
triggerall = command = "taunt_guitarra"
trigger1 = statetype = S
trigger1 = ctrl

[State -1, Taunt Estala Dedos]
type = ChangeState
value = 196
triggerall = command = "taunt_estala_dedos"
trigger1 = statetype = S
trigger1 = ctrl

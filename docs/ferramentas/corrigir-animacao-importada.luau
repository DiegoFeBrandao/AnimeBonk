--!strict
-- Corrige as KeyframeSequence que o 3D Importer do Roblox traz de um .glb do Claude Design (export v2, frente +Z).
-- Rodar pelo MCP (execute_luau, modo Edit) no place Partida. Não é código do jogo: fica aqui só como ferramenta.
--
-- O problema: o importador gira malha e ossos 180° em Y, mas grava as poses como  P = T⁻¹ · K , onde
-- T = posição de repouso do osso JÁ girada e K = chave do glTF SEM girar. Resultado: deslocamento nas poses
-- (ex.: tampa do Chest com -2,68 studs em Z) e rotações espelhadas (tampa abrindo pra dentro).
-- A correção exata, osso por osso:  K = T · P ;  Kc = R · K · R⁻¹ ;  P' = T⁻¹ · Kc   (R = giro de 180° em Y).
-- Vale porque o export garante ossos com rotação 0 no repouso. O osso Root usa T = identidade (o importador
-- desloca o Root pra centralizar a malha, mas não conta isso nas poses).
--
-- Uso: ajustar MODELO (Model importado, com os ossos) e PASTA (o ObjectValue em RBX_ANIMSAVES com as
-- KeyframeSequence). Guarda uma cópia sem correção em ServerStorage/AnimOriginal/<nome> e marca o atributo
-- `Corrigida` pra não corrigir duas vezes.

local SS = game:GetService("ServerStorage")
local MODELO = workspace:FindFirstChild("NOME_DO_MODELO") :: Model
local PASTA = (SS:FindFirstChild("RBX_ANIMSAVES") :: Instance):FindFirstChild("NOME_DO_OBJECTVALUE") :: Instance

local R = CFrame.Angles(0, math.pi, 0)
local RInv = R:Inverse()

local restoDe: { [string]: CFrame } = {}
for _, d in MODELO:GetDescendants() do
	if d:IsA("Bone") then
		restoDe[d.Name] = if d.Parent and d.Parent:IsA("Bone") then CFrame.new(d.Position) else CFrame.identity
	end
end

local backup = SS:FindFirstChild("AnimOriginal") or Instance.new("Folder")
backup.Name = "AnimOriginal"
backup.Parent = SS

local log = {}
for _, ks in PASTA:GetChildren() do
	if not ks:IsA("KeyframeSequence") or ks:GetAttribute("Corrigida") then
		continue
	end
	local copia = ks:Clone()
	copia.Parent = backup
	local n, semOsso = 0, 0
	for _, pz in ks:GetDescendants() do
		if pz:IsA("Pose") then
			local T = restoDe[pz.Name]
			if T then
				local K = T * pz.CFrame
				pz.CFrame = T:Inverse() * (R * K * RInv)
				n += 1
			elseif pz.Name ~= "HumanoidRootPart" then
				semOsso += 1
			end
		end
	end
	ks:SetAttribute("Corrigida", true)
	table.insert(log, ("%s: %d poses corrigidas, %d sem osso"):format(ks.Name, n, semOsso))
end
return table.concat(log, "\n")

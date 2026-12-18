-- Amostra do Terrain de uma zona pro gerar_mapas.py. Rodar no Edit (execute_luau), uma zona por vez, e guardar o
-- resultado em dados/<zona>.txt (o MCP corta em 100 mil caracteres; n = 218 cabe). Não usa HTTP.
return function(id)
	local T = workspace.Terrain
	local z
	for _, d in require(game.ReplicatedStorage.Shared.Definicoes.Zonas) do if d.id == id then z = d end end
	local MATS = { "Water", "Grass", "LeafyGrass", "Ground", "Mud", "Sand", "Sandstone", "Rock", "Basalt", "Slate", "Cobblestone", "Pavement", "Snow", "Ice", "Glacier", "Salt", "Asphalt", "Concrete", "Brick", "Limestone", "CrackedLava", "WoodPlanks" }
	local ids = {}
	for i, m in MATS do ids[m] = i end
	local ALF = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"
	local A = {}
	for i = 1, 64 do A[i - 1] = ALF:sub(i, i) end
	local pT = RaycastParams.new()
	pT.FilterType = Enum.RaycastFilterType.Include
	pT.FilterDescendantsInstances = { T }
	pT.IgnoreWater = false
	local pO = RaycastParams.new()
	pO.FilterType = Enum.RaycastFilterType.Include
	pO.FilterDescendantsInstances = { workspace.Mapa.Zonas:FindFirstChild(id) }
	pO.RespectCanCollide = true
	local n, L = 218, z.meiaLargura + 160 -- Config.MapaMargem
	local passo, linhas, ini = 2 * L / n, {}, 0
	for j = 0, n - 1 do
		local t, rec = table.create(n), ini
		for i = 0, n - 1 do
			local x, zz = z.centroX - L + (i + 0.5) * passo, -L + (j + 0.5) * passo
			local org = Vector3.new(x, 400, zz)
			local r = workspace:Raycast(org, Vector3.new(0, -600, 0), pT)
			local m, y = 0, -20
			if r then m = ids[r.Material.Name] or 31; y = r.Position.Y end
			if math.abs(x - z.centroX) < z.meiaLargura and math.abs(zz) < z.meiaLargura then
				local r2 = workspace:Raycast(org, Vector3.new(0, -600, 0), pO)
				if r2 and r2.Position.Y > y + 3 and r2.Position.Y < y + 150 and r2.Instance.Transparency < 0.9 then m += 32 end
			end
			local d = math.clamp(math.round(y * 2) - rec, -31, 32)
			rec += d
			if i == 0 then ini = rec end
			t[i + 1] = A[m] .. A[d + 31]
		end
		linhas[j + 1] = table.concat(t)
		if j % 16 == 15 then task.wait() end
	end
	local cor = {}
	for _, m in MATS do
		local e = (Enum.Material :: any)[m]
		local ok, c = pcall(function() return if e == Enum.Material.Water then T.WaterColor else T:GetMaterialColor(e) end)
		table.insert(cor, if ok then string.format("%d,%d,%d", c.R * 255, c.G * 255, c.B * 255) else "128,128,128")
	end
	return id .. " " .. n .. " " .. L .. " " .. table.concat(cor, ";") .. "\n" .. table.concat(linhas, "\n")
end

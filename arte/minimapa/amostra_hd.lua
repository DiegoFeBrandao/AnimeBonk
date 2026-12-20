-- Amostra HD das zonas pro gerar_mapas_hd.py (2026-12-20): terreno a cada 2 studs (altura a cada 4) + peças visíveis.
-- 1) Rodar no Edit da Partida (execute_luau, timeout 900): guarda tudo comprimido em ServerStorage/TempMapaHD.
--    (HttpService não serve: o Roblox bloqueia envio pra endereço local.)
-- 2) Um execute_luau por StringValue: return "#Vila1#"..game.ServerStorage.TempMapaHD.Vila1.Value.."#FIM#"
--    (respostas grandes viram arquivo .txt sozinhas). 3) node juntar_hd.js <pasta dos .txt>
-- 4) python -I gerar_mapas_hd.py  5) upload_image de imagens_hd e ids em Definicoes/MapasHD. 6) Apagar TempMapaHD.
local E=game:GetService("EncodingService") local Http=game:GetService("HttpService") local T=workspace.Terrain
local velho=game.ServerStorage:FindFirstChild("TempMapaHD") if velho then velho:Destroy() end
local pasta=Instance.new("Folder") pasta.Name="TempMapaHD" local o={}
local pT=RaycastParams.new() pT.FilterType=Enum.RaycastFilterType.Include pT.FilterDescendantsInstances={T} pT.IgnoreWater=false
local PULA={MarLonge=1,MarDeNuvens=1,Nuvem=1,PlanetaGigante=1,PlanetaFaixa=1,Lua=1,Eclipse=1,EclipseHalo=1,SolAstro=1,AroGigante=1}
for _,z in require(game.ReplicatedStorage.Shared.Definicoes.Zonas) do local L=z.meiaLargura+160 local n=math.ceil(L) n-=n%2 local p=2*L/n
 local mats,nomes={}, {} local mat=buffer.create(n*n) local h=n//2 local alt=buffer.create(h*h*2)
 for j=0,n-1 do for i=0,n-1 do local r=workspace:Raycast(Vector3.new(z.centroX-L+(i+.5)*p,400,-L+(j+.5)*p),Vector3.new(0,-600,0),pT) local m,y=0,-50 if r then local nm=r.Material.Name if not mats[nm] then table.insert(nomes,nm) mats[nm]=#nomes end m,y=mats[nm],r.Position.Y end buffer.writeu8(mat,j*n+i,m) if i%2==0 and j%2==0 then buffer.writei16(alt,((j//2)*h+i//2)*2,math.round(math.clamp(y,-300,400)*4)) end end if j%24==23 then task.wait() end end
 -- diferença na horizontal, em planos separados (comprime melhor)
 local d=buffer.create(h*h*2) for j=0,h-1 do local a=0 for i=0,h-1 do local v=buffer.readi16(alt,(j*h+i)*2) local q=bit32.band(v-a,0xFFFF) a=v buffer.writeu8(d,j*h+i,bit32.band(q,255)) buffer.writeu8(d,h*h+j*h+i,bit32.rshift(q,8)) end end
 local cores={} for _,m in nomes do local ok,c=pcall(function() return if m=="Water" then T.WaterColor else T:GetMaterialColor((Enum.Material::any)[m]) end) table.insert(cores,{m,if ok then c:ToHex() else "808080"}) end
 local idn,ln,pec={}, {}, {} for _,q in workspace.Mapa.Zonas:FindFirstChild(z.id):GetDescendants() do if q:IsA("BasePart") and q.Transparency<.9 and not PULA[q.Name] then local s=q.Size local c=q.CFrame if math.max(s.X,s.Y,s.Z)>=3 then if not idn[q.Name] then table.insert(ln,q.Name) idn[q.Name]=#ln end local l={idn[q.Name],if q:IsA("MeshPart") then "M" elseif q:IsA("Part") then q.Shape.Name:sub(1,1) else "W",q.Color:ToHex(),math.round(c.X-z.centroX),math.round(c.Y),math.round(c.Z)} for _,v in {c.XVector,c.YVector,c.ZVector} do for _,k in {v.X,v.Y,v.Z} do table.insert(l,math.round(k*99)) end end for _,k in {s.X,s.Y,s.Z} do table.insert(l,math.round(k*2)) end table.insert(pec,table.concat(l," ")) end end end
 local txt=Http:JSONEncode({id=z.id,n=n,h=h,L=L,meia=z.meiaLargura,cores=cores,nomes=ln}).."\n"..table.concat(pec,"\n") local bt=buffer.fromstring(txt) local tudo=buffer.create(8+n*n+h*h*2+#txt) buffer.writeu32(tudo,0,n) buffer.writeu32(tudo,4,h) buffer.copy(tudo,8,mat) buffer.copy(tudo,8+n*n,d) buffer.copy(tudo,8+n*n+h*h*2,bt)
 local b=buffer.tostring(E:Base64Encode(E:CompressBuffer(tudo,Enum.CompressionAlgorithm.Zstd,19))) local k=0 for a=1,#b,95000 do k+=1 local s=Instance.new("StringValue") s.Name=z.id..k s.Value=b:sub(a,a+94999) s.Parent=pasta end table.insert(o,z.id.." "..#b.." partes "..k.." pecas "..#pec) task.wait() end pasta.Parent=game.ServerStorage return table.concat(o,"\n")

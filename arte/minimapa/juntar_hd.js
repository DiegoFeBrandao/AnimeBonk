// Junta os pedaços base64 tirados do Studio (#Nome1#...#FIM#) e descomprime em dados_hd/<Zona>.bin.gz
// Uso: node juntar_hd.js <pasta com as respostas .txt>
const fs = require('fs'), path = require('path'), zlib = require('zlib')
const p = {}
for (const f of fs.readdirSync(process.argv[2])) {
	if (!f.endsWith('.txt')) continue
	const t = fs.readFileSync(path.join(process.argv[2], f), 'utf8')
	for (const m of t.matchAll(/#([A-Z][a-z]+)(\d)#([A-Za-z0-9+/=]+)#FIM#/g)) (p[m[1]] ??= {})[m[2]] = m[3]
}
for (const z in p) {
	const b = Object.keys(p[z]).sort().map(k => p[z][k]).join('')
	try {
		const zst = Buffer.from(b, 'base64'), d = zlib.zstdDecompressSync(zst)
		fs.writeFileSync(`dados_hd/${z}.bin.gz`, zlib.gzipSync(d, { level: 9 }))
		const n = d.readUInt32LE(0), h = d.readUInt32LE(4)
		const l = d.subarray(8 + n * n + h * h * 2).toString().split('\n')
		console.log(z, b.length, n, h, l.length - 1, l[0])
	} catch (e) { console.log(z, b.length, 'ERRO', e.message) }
}

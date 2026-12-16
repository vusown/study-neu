// Kiểm tra một file nguồn: lỗi KaTeX, chuỗi toán kiểu máy tính ngoài công thức, đủ câu ngân hàng của bài.
// node check.mjs pdf1/bai-04.md [--bai 4] [--pdf]   (--pdf: xuất file PDF riêng vào /tmp để xem)
import fs from 'fs'; import path from 'path'; import {execFileSync} from 'child_process';
import MarkdownIt from 'markdown-it'; import texmath from 'markdown-it-texmath'; import katex from 'katex';
import container from 'markdown-it-container';
const here = path.dirname(new URL(import.meta.url).pathname);
const file = process.argv[2]; const args = process.argv.slice(3);
const src = fs.readFileSync(file,'utf8'); let bad = 0;
const say = (m)=>{ console.log(m); bad++; };
// 1) KaTeX từng công thức
const re = /\$\$([\s\S]+?)\$\$|\$([^$\n]+?)\$/g; let m;
while ((m = re.exec(src))){ const tex = m[1]??m[2];
  try { katex.renderToString(tex,{throwOnError:true,strict:false,displayMode:!!m[1]}); }
  catch(e){ const line = src.slice(0,m.index).split('\n').length; say(`KaTeX dòng ${line}: ${e.message.split('\n')[0]}`); } }
// 2) chuỗi toán kiểu máy tính hoặc ký hiệu toán nằm ngoài $...$
const noMath = src.replace(/\$\$[\s\S]+?\$\$/g,'').replace(/\$[^$\n]+?\$/g,'').replace(/!\[[^\]]*\]\([^)]*\)/g,'').replace(/`[^`]*`/g,'');
const pats = [[/\w\^\(?[-\d]/,'mũ kiểu x^2'],[/sqrt\(/,'sqrt('],[/\b[a-zA-Z]'+\s*\(/,"f'( ngoài công thức"],[/[²³⁴⁵⁶⁷⁸⁹⁰¹√∫≤≥≠∞λ∂ₓᵧ₀₁₂]/,'ký hiệu toán Unicode ngoài công thức'],[/(?<![\d\/])\d+\/\d+(?![\d\/·])/,'phân số a/b ngoài công thức'],[/<\s*\d|\d\s*[<>]/,'bất đẳng thức ngoài công thức']];
noMath.split('\n').forEach((l,i)=>{ for (const [p,n] of pats) if (p.test(l)) { say(`Dòng ${i+1} (${n}): ${l.trim().slice(0,110)}`); break; } });
// 3) container cân bằng
const opens = (src.match(/^:{3,}\s*\w+/gm)||[]).length, closes = (src.match(/^:{3,}\s*$/gm)||[]).length;
if (opens!==closes) say(`Container mở ${opens} ≠ đóng ${closes}`);
// 4) ảnh tồn tại
for (const im of src.matchAll(/!\[[^\]]*\]\(([^)]+)\)/g)) if (!fs.existsSync(path.join(path.dirname(file),im[1]))) say('Thiếu ảnh '+im[1]);
// 5) đủ câu của bài
const bi = args.indexOf('--bai');
if (bi>=0){ const bais = args[bi+1].split(',');
  const topic = fs.readFileSync(path.join(here,'..','ngan-hang-theo-chu-de.md'),'utf8').split('\n'); let cur=null; const want=[];
  for (const l of topic){ const h=l.match(/^### (\d+)\.\d+\. /); if (h) cur=h[1]; else if (/^## /.test(l)) cur=null;
    const c=l.match(/^\*\*Câu \d+\.\*\* _\(câu (\d+)\)_/); if (c && bais.includes(cur)) want.push(+c[1]); }
  const got = [...src.matchAll(/^:{3,}\s*cau\s+Câu (\d+)\b/gm)].map(x=>+x[1]);
  const miss = want.filter(n=>!got.includes(n)), extra = got.filter(n=>!want.includes(n));
  const dup = got.filter((n,i)=>got.indexOf(n)!==i);
  console.log(`Câu cần có: ${want.length} · đã có: ${got.length}`);
  if (miss.length) say('THIẾU câu: '+miss.join(', ')); if (extra.length) say('Câu không thuộc bài: '+extra.join(', ')); if (dup.length) say('Câu lặp: '+dup.join(', ')); }
if (args.includes('--pdf')){ const tmp = fs.mkdtempSync('/tmp/tuhoc-'); const dir = path.dirname(path.resolve(file));
  const cfg = {title:'kiểm tra', footer:path.basename(file), output: path.join(tmp,'xem.pdf'), files:[path.basename(file)]};
  const cname = 'cau-hinh.kiemtra-'+path.basename(file,'.md')+'.json';
  fs.writeFileSync(path.join(dir,cname), JSON.stringify(cfg));
  execFileSync('node',[path.join(here,'build.mjs'), path.basename(dir), cname],{stdio:'inherit'});
  fs.unlinkSync(path.join(dir,cname)); console.log('PDF kiểm tra:', cfg.output); }
console.log(bad ? `❌ ${bad} vấn đề` : '✅ Không phát hiện lỗi');
process.exit(bad?1:0);

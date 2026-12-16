// Xuất PDF tự học từ markdown (KaTeX + Chrome headless).
// Cài: cd tu-hoc && npm install   ·   Chạy: node build.mjs [pdf1|pdf2]
import fs from 'fs'; import path from 'path'; import {execFileSync} from 'child_process';
import MarkdownIt from 'markdown-it'; import texmath from 'markdown-it-texmath'; import katex from 'katex';
import container from 'markdown-it-container';
const here = path.dirname(new URL(import.meta.url).pathname);
const BOX = {kien_thuc:'A. Kiến thức cần học', cong_thuc:'B. Công thức cần nhớ', nhan_dien:'C. Nhận diện dạng bài',
  vi_du:'D. Ví dụ (tài liệu biên soạn)', chu_y:'⚠️ Chú ý', meo:'💡 Mẹo', cau:'', pa:'', giai:'', bang:'', trinh_bay:'✍️ Cách trình bày trên giấy thi', luyen:'📝 Bài luyện tập (tài liệu biên soạn)'};
const md = new MarkdownIt({html:false, typographer:false})
  .use(texmath,{engine:katex, delimiters:'dollars', katexOptions:{throwOnError:true, strict:false}});
for (const [name,title] of Object.entries(BOX)) md.use(container,name,{render:(t,i)=>{
  if (t[i].nesting===1){ const extra=t[i].info.trim().slice(name.length).trim();
    const h = extra || title; return `<div class="box ${name}">`+(h?`<div class="box-title">${md.renderInline(h)}</div>`:''); }
  return '</div>\n';}});
const which = process.argv[2] || 'pdf1';
const cfg = JSON.parse(fs.readFileSync(path.join(here, which, process.argv[3] || 'cau-hinh.json')));
let body=''; const errs=[];
// Hộp lồng nhau: ":::" đóng hộp mở gần nhất; đổi độ dài dấu để hộp ngoài luôn dài hơn hộp trong.
function fixNest(src, file){ const L=src.split('\n'); const st=[]; const nodes=[]; let inFence=false, inMath=false;
  L.forEach((ln,i)=>{ if(/^```/.test(ln)) inFence=!inFence; if(inFence) return;
    if(/^\$\$\s*$/.test(ln.trim())) { inMath=!inMath; return; } if(inMath) return;
    let m=ln.match(/^(:{3,})\s*([a-z_]+)(.*)$/);
    if(m && Object.keys(BOX).includes(m[2])){ const n={open:i,h:0,parent:st[st.length-1]}; nodes.push(n); st.push(n); return; }
    if(/^:{3,}\s*$/.test(ln)){ const n=st.pop(); if(!n) throw new Error(file+': thừa ::: ở dòng '+(i+1)); n.close=i;
      let c=n; while(c.parent && c.parent.h < c.h+1){ c.parent.h=c.h+1; c=c.parent; } } });
  if(st.length) throw new Error(file+': hộp chưa đóng ở dòng '+(st[st.length-1].open+1));
  for(const n of nodes){ const k=':'.repeat(3+n.h); L[n.open]=L[n.open].replace(/^:{3,}/,k); L[n.close]=k; }
  return L.join('\n'); }
for (const f of cfg.files){ const src=fixNest(fs.readFileSync(path.join(here,which,f),'utf8'), f);
  try { body += `<section class="file">${md.render(src)}</section>\n`; } catch(e){ errs.push(f+': '+e.message); } }
if (errs.length){ console.error('LỖI KaTeX/markdown:\n'+errs.join('\n')); process.exit(1); }
// Hình: in theo kích thước gốc (inch = pixel / dpi) nhân cùng một hệ số, để cỡ chữ trong mọi hình như nhau.
function pngMM(file){ try { const b=fs.readFileSync(file); const w=b.readUInt32BE(16); let i=8, ppm=0;
  while(i<b.length){ const len=b.readUInt32BE(i), t=b.toString('ascii',i+4,i+8);
    if(t==='pHYs'){ ppm=b.readUInt32BE(i+8); break; } if(t==='IDAT') break; i+=12+len; }
  const dpi = ppm ? ppm*0.0254 : 100; return Math.min(w/dpi*25.4*0.844, 178); } catch(e){ return null; } }
body = body.replace(/<img src="([^"]+)"/g,(m,src)=>{ const mm=pngMM(path.join(here,which,decodeURI(src)));
  return mm? `<img style="width:${mm.toFixed(1)}mm" src="${src}"` : m; });
const css = fs.readFileSync(path.join(here,'style.css'),'utf8').replace('%TITLE%', cfg.footer);
const katexCss = path.join(here,'node_modules/katex/dist/katex.min.css');
const html = `<!doctype html><html lang="vi"><head><meta charset="utf-8"><title>${cfg.title}</title>
<link rel="stylesheet" href="file://${katexCss}"><style>${css}</style></head><body>${body}</body></html>`;
const out = path.join(here, which, (process.argv[3]? process.argv[3].replace('.json','') : which)+'.html'); fs.writeFileSync(out, html);
const pdf = path.isAbsolute(cfg.output) ? cfg.output : path.join(here, '..', 'tai-lieu', cfg.output);
execFileSync('google-chrome',['--headless','--disable-gpu','--no-sandbox','--no-pdf-header-footer',
  '--virtual-time-budget=20000',`--print-to-pdf=${pdf}`,'file://'+out],{stdio:'inherit'});
console.log('Đã xuất', pdf);

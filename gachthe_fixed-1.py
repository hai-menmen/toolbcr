<!doctype html>
<html lang="vi">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="theme-color" content="#090b16">
<title>TOOL BCR • Dashboard</title>
<style>
:root{--bg:#090b16;--panel:#111629;--panel2:#171e34;--line:#27314d;--text:#eef2ff;--muted:#8d9aba;--purple:#9b72ff;--cyan:#55d9f5;--green:#36d99a;--red:#ff647c;--gold:#f4c96b}
*{box-sizing:border-box}body{margin:0;background:radial-gradient(ellipse at 15% 0%,#211545 0,transparent 36%),radial-gradient(ellipse at 100% 20%,#0e3340 0,transparent 30%),var(--bg);color:var(--text);font:15px/1.5 Inter,system-ui,Arial,sans-serif}
.wrap{max-width:1250px;margin:auto;padding:22px}.top{display:flex;align-items:center;justify-content:space-between;gap:12px;margin-bottom:20px}.brand{display:flex;align-items:center;gap:12px}.logo{width:44px;height:44px;border-radius:14px;display:grid;place-items:center;background:linear-gradient(135deg,#9b72ff,#37d9ee);font-size:23px;box-shadow:0 0 28px #855bff55}.brand h1{font-size:21px;letter-spacing:1.5px;margin:0}.brand small{color:var(--muted)}.status{border:1px solid var(--line);background:#11182a;padding:7px 12px;border-radius:30px;color:var(--green);font-size:12px}.dot{display:inline-block;width:7px;height:7px;background:currentColor;border-radius:50%;margin-right:6px}
.stats{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin-bottom:16px}.card,.panel{background:linear-gradient(145deg,#141b30ee,#0f1425ee);border:1px solid var(--line);border-radius:17px;box-shadow:0 12px 35px #0003}.stat{padding:16px}.stat label{display:block;color:var(--muted);font-size:12px}.stat strong{font-size:25px;display:block;margin-top:5px}.layout{display:grid;grid-template-columns: minmax(0,1.1fr) minmax(320px,.9fr);gap:15px}.panel{padding:17px}.panelhead{display:flex;justify-content:space-between;align-items:center;gap:10px;margin-bottom:13px}.panel h2{font-size:15px;margin:0;letter-spacing:.5px}.sub{font-size:12px;color:var(--muted)}.search{width:160px;max-width:45%;background:#0c1222;border:1px solid var(--line);border-radius:10px;padding:9px 11px;color:var(--text);outline:none}
.ban-grid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:9px;max-height:580px;overflow:auto;padding-right:3px}.ban{border:1px solid var(--line);border-radius:13px;padding:11px;background:#11182a;text-align:left;color:var(--text);cursor:pointer;transition:.18s;min-width:0}.ban:hover{border-color:#9b72ff;transform:translateY(-1px)}.ban.active{border-color:var(--purple);background:linear-gradient(145deg,#302253,#17213a);box-shadow:0 0 0 1px #9b72ff44}.ban b{font-size:15px}.road{display:block;color:var(--muted);font-size:10px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;margin:4px 0}.mini{display:flex;gap:3px;flex-wrap:wrap}.pill{font-size:10px;border-radius:5px;padding:2px 5px;background:#222b43;color:#aebbd8}.pill.b{color:#ff91a3}.pill.p{color:#75d9ff}.pill.t{color:#f4d27a}
.detail-title{display:flex;align-items:center;justify-content:space-between;gap:10px}.detail-title h2{font-size:20px}.predict{margin:13px 0;padding:16px;border:1px solid #7656c8;border-radius:14px;background:linear-gradient(120deg,#281b48,#142238)}.predict .hint{color:#c4b1ff;font-size:12px}.pick{font-size:27px;font-weight:800;margin:4px 0}.confidence{color:var(--muted);font-size:12px}.actions{display:flex;gap:8px;flex-wrap:wrap;margin-top:12px}button{cursor:pointer;border:0;border-radius:10px;padding:10px 13px;font-weight:650;color:white;background:linear-gradient(135deg,#875cf0,#5368e9)}button.secondary{background:#222d46;border:1px solid var(--line)}button:disabled{opacity:.4;cursor:not-allowed}
.roadline{display:flex;flex-wrap:wrap;gap:5px;padding:12px;background:#0b1120;border:1px solid var(--line);border-radius:12px;max-height:140px;overflow:auto}.bead{width:25px;height:25px;border-radius:50%;display:grid;place-items:center;font-size:10px;font-weight:800;border:1px solid #ffffff22}.bead.B{background:#7c263c;color:#ffdce3}.bead.P{background:#174d75;color:#d8f4ff}.bead.T{background:#79602a;color:#fff0b9}
.tablewrap{overflow:auto}table{width:100%;border-collapse:collapse;font-size:12px}th,td{text-align:left;padding:9px 7px;border-bottom:1px solid var(--line);white-space:nowrap}th{color:var(--muted);font-weight:600}.ok{color:var(--green)}.bad{color:var(--red)}.pending{color:var(--gold)}.empty{color:var(--muted);text-align:center;padding:20px}.foot{color:var(--muted);font-size:11px;margin:14px 2px}.error{color:var(--red);font-size:12px;margin-top:8px}.toolbar{display:flex;gap:8px;align-items:center;flex-wrap:wrap}
@media(max-width:850px){.layout{grid-template-columns:1fr}.ban-grid{grid-template-columns:repeat(3,minmax(0,1fr));max-height:360px}}
@media(max-width:520px){.wrap{padding:13px}.stats{grid-template-columns:repeat(2,1fr)}.ban-grid{grid-template-columns:repeat(2,minmax(0,1fr))}.brand h1{font-size:18px}.panel{padding:13px}.stat strong{font-size:22px}}
</style>
</head>
<body><main class="wrap">
<header class="top"><div class="brand"><div class="logo">♠</div><div><h1>TOOL BCR</h1><small>Multi-table tracker & prediction</small></div></div><div class="status" id="status"><i class="dot"></i>Đang kết nối</div></header>
<section class="stats">
 <div class="card stat"><label>TỔNG SỐ BÀN</label><strong id="total">--</strong></div>
 <div class="card stat"><label>DỰ ĐOÁN ĐÃ CHỐT</label><strong id="count">0</strong></div>
 <div class="card stat"><label>DỰ ĐOÁN ĐÚNG</label><strong class="ok" id="wins">0</strong></div>
 <div class="card stat"><label>TỶ LỆ ĐÚNG</label><strong id="rate">--</strong></div>
</section>
<div class="layout">
<section class="panel"><div class="panelhead"><div><h2>◈ DANH SÁCH BÀN</h2><div class="sub" id="updated">Đang tải dữ liệu...</div></div><input class="search" id="search" placeholder="Tìm bàn..."></div><div class="ban-grid" id="tables"><div class="empty">Đang tải danh sách bàn...</div></div></section>
<section class="panel">
 <div class="detail-title"><div><div class="sub">BÀN ĐANG CHỌN</div><h2 id="tableName">Chưa chọn bàn</h2></div><span class="pill" id="roadName">—</span></div>
 <div class="predict"><div class="hint">GỢI Ý THỐNG KÊ • KHÔNG PHẢI KẾT QUẢ CHẮC CHẮN</div><div class="pick" id="prediction">—</div><div class="confidence" id="confidence">Chọn một bàn để phân tích chuỗi</div><div class="actions"><button id="makePrediction" disabled>Tạo dự đoán phiên kế</button><button class="secondary" id="refresh">↻ Cập nhật</button></div></div>
 <div class="panelhead"><h2>◉ LỊCH SỬ KẾT QUẢ</h2><span class="sub" id="resultCount">0 phiên</span></div><div class="roadline" id="history"><div class="empty">Chưa có dữ liệu</div></div>
 <div class="panelhead" style="margin-top:18px"><h2>▤ LỊCH SỬ DỰ ĐOÁN</h2><span class="sub">Riêng từng bàn</span></div>
 <div class="tablewrap"><table><thead><tr><th>Thời điểm</th><th>Dự đoán</th><th>Kết quả</th><th>Đánh giá</th></tr></thead><tbody id="logs"><tr><td colspan="4" class="empty">Chưa có dự đoán</td></tr></tbody></table></div>
</section></div>
<div class="foot">Dữ liệu được đồng bộ từ cả API BCR và API RAW. Dự đoán dựa trên tần suất gần đây của B/P, không thể dự báo chắc chắn kết quả ngẫu nhiên. Lịch sử lưu trên trình duyệt hiện tại (localStorage).</div>
<div class="error" id="error"></div>
</main>
<script>
const API_BCR='https://matched-jewel-challenge-perfume.trycloudflare.com/api/bcr';
const API_RAW='https://matched-jewel-challenge-perfume.trycloudflare.com/api/raw';
const STORE='toolbcr_predictions_v1';
let tables=[],selected='',logs=loadLogs(),lastResults={};
function loadLogs(){try{return JSON.parse(localStorage.getItem(STORE)||'{}')}catch{return {}}}
function saveLogs(){localStorage.setItem(STORE,JSON.stringify(logs))}
function esc(s){return String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]))}
function outcome(x){return x==='B'?'BANKER':x==='P'?'PLAYER':'TIE'}
function countStats(){let all=Object.values(logs).flat(),done=all.filter(x=>x.status!=='PENDING'),win=done.filter(x=>x.status==='ĐÚNG').length;document.getElementById('count').textContent=done.length;document.getElementById('wins').textContent=win;document.getElementById('rate').textContent=done.length?(win/done.length*100).toFixed(1)+'%':'--'}
function calcPrediction(seq){
 const arr=[...String(seq||'')].filter(x=>'BPT'.includes(x)),bp=arr.filter(x=>x!=='T');
 if(bp.length<5)return {side:null,confidence:'Cần tối thiểu 5 kết quả B/P để thống kê'};
 const recent=bp.slice(-12),b=recent.filter(x=>x==='B').length,p=recent.length-b;
 // Tần suất gần đây có trọng số nhẹ; nếu hòa thì xét 5 kết quả gần nhất.
 let side=b===p?(recent.slice(-5).filter(x=>x==='B').length>=3?'B':'P'):(b>p?'B':'P');
 let pct=Math.round(Math.max(b,p)/recent.length*100);
 return {side,confidence:`Tần suất ${recent.length} kết quả B/P gần nhất: B ${b} • P ${p} (${pct}%). Không phải xác suất thắng.`};
}
function evaluateNew(ban,oldSeq,newSeq){
 const arr=logs[ban]||[],pending=arr.find(x=>x.status==='PENDING');
 if(!pending||newSeq.length<=pending.baseLen)return;
 const next=newSeq[pending.baseLen];
 if(!'BPT'.includes(next))return;
 pending.actual=next;pending.status=pending.pick===next?'ĐÚNG':'SAI';pending.checkedAt=new Date().toLocaleString('vi-VN');saveLogs();
}
function renderTables(){
 const q=document.getElementById('search').value.toLowerCase(),el=document.getElementById('tables');
 const visible=tables.filter(t=>String(t.ban).toLowerCase().includes(q));
 el.innerHTML=visible.map(t=>{let r=t.results||'',tail=[...r].slice(-8);return `<button class="ban ${selected===String(t.ban)?'active':''}" data-ban="${esc(t.ban)}"><b>BÀN ${esc(t.ban)}</b><span class="road">${esc(t.good_road||'Chưa nhận diện cầu')}</span><span class="mini">${tail.map(x=>`<i class="pill ${x.toLowerCase()}">${x}</i>`).join('')}<i class="pill">${r.length} phiên</i></span></button>`}).join('')||'<div class="empty">Không tìm thấy bàn</div>';
 el.querySelectorAll('[data-ban]').forEach(b=>b.addEventListener('click',()=>selectTable(b.dataset.ban)));
}
function renderDetail(){
 const t=tables.find(x=>String(x.ban)===selected);if(!t)return;
 document.getElementById('tableName').textContent='BÀN '+t.ban;document.getElementById('roadName').textContent=t.good_road||'Chưa có cầu';
 const r=t.results||'';document.getElementById('resultCount').textContent=r.length+' phiên';
 document.getElementById('history').innerHTML=[...r].map(x=>`<span class="bead ${x}" title="${outcome(x)}">${x}</span>`).join('')||'<span class="empty">Chưa có lịch sử</span>';
 const pred=calcPrediction(r);document.getElementById('prediction').textContent=pred.side?outcome(pred.side):'Chưa đủ dữ liệu';
 document.getElementById('confidence').textContent=pred.confidence;
 const pending=(logs[selected]||[]).some(x=>x.status==='PENDING');
 document.getElementById('makePrediction').disabled=!pred.side||pending;
 document.getElementById('makePrediction').textContent=pending?'Đang chờ kết quả phiên kế':'Tạo dự đoán phiên kế';
 const arr=[...(logs[selected]||[])].reverse();
 document.getElementById('logs').innerHTML=arr.length?arr.map(x=>`<tr><td>${esc(x.time)}</td><td>${outcome(x.pick)}</td><td>${x.actual?outcome(x.actual):'—'}</td><td class="${x.status==='ĐÚNG'?'ok':x.status==='SAI'?'bad':'pending'}">${x.status}</td></tr>`).join(''):'<tr><td colspan="4" class="empty">Chưa có dự đoán</td></tr>';
}
function selectTable(id){selected=String(id);renderTables();renderDetail()}
async function fetchJson(url){const res=await fetch(url,{cache:'no-store'});if(!res.ok)throw new Error('HTTP '+res.status);return res.json()}
function unwrapList(payload){
 // /api/bcr: {code,data:[{ban,results,good_road,...}]}
 // /api/raw: {code,data:{code,data:[{table_id,table_name,result,goodRoad,...}]}}
 if(Array.isArray(payload?.data))return payload.data;
 if(Array.isArray(payload?.data?.data))return payload.data.data;
 if(Array.isArray(payload?.results))return payload.results;
 return [];
}
function normalizeBcr(row){
 return {ban:String(row.ban??row.table_name??row.table_id??''),
  good_road:row.good_road??row.goodRoad??'',
  results:String(row.results??row.result??'').replace(/[^BPT]/g,''),
  update_at:row.update_at??row.last_fetch??''};
}
async function refresh(){
 const status=document.getElementById('status'),err=document.getElementById('error');
 try{
  // Hai nguồn được đọc song song. Nếu một nguồn lỗi, nguồn còn lại vẫn có thể dùng.
  const settled=await Promise.allSettled([fetchJson(API_BCR),fetchJson(API_RAW)]);
  const bcr=settled[0].status==='fulfilled'?unwrapList(settled[0].value):[];
  const raw=settled[1].status==='fulfilled'?unwrapList(settled[1].value):[];
  if(!bcr.length&&!raw.length)throw new Error('Cả /api/bcr và /api/raw đều không trả về dữ liệu hợp lệ');
  const merged=new Map();
  for(const row of bcr){const n=normalizeBcr(row);if(n.ban)merged.set(n.ban,n);}
  for(const row of raw){
   const n=normalizeBcr(row);if(!n.ban)continue;
   const old=merged.get(n.ban);
   // Giữ chuỗi lịch sử dài hơn giữa hai nguồn; lấy nhãn cầu từ nguồn có thông tin.
   if(!old)merged.set(n.ban,n);
   else merged.set(n.ban,{...old,
    results:n.results.length>old.results.length?n.results:old.results,
    good_road:n.good_road||old.good_road,
    update_at:n.update_at||old.update_at});
  }
  const next=[...merged.values()];
  for(const t of next){
   const id=String(t.ban),prev=lastResults[id];
   // Chỉ đối chiếu khi đã có snapshot trước đó trong phiên trình duyệt.
   if(prev!==undefined)evaluateNew(id,prev,t.results);
   lastResults[id]=t.results;
  }
  tables=next;
  document.getElementById('total').textContent=tables.length;
  const times=[...settled].filter(x=>x.status==='fulfilled').map(x=>x.value?.last_fetch||x.value?.data?.[0]?.update_at).filter(Boolean);
  document.getElementById('updated').textContent='Đã đồng bộ '+(settled.filter(x=>x.status==='fulfilled').length)+'/2 API • '+(times[0]||new Date().toLocaleTimeString('vi-VN'));
  status.innerHTML='<i class="dot"></i>ĐANG HOẠT ĐỘNG';status.style.color='var(--green)';
  err.textContent=settled.some(x=>x.status==='rejected')?'Một API tạm lỗi; website vẫn dùng nguồn còn lại.':'';
  if(!selected&&tables.length)selected=String(tables[0].ban);
  if(!tables.some(t=>String(t.ban)===selected)&&tables.length)selected=String(tables[0].ban);
  renderTables();renderDetail();countStats();
 }catch(e){status.innerHTML='<i class="dot"></i>MẤT KẾT NỐI';status.style.color='var(--red)';err.textContent='Không tải được dữ liệu: '+e.message+'. Kiểm tra API còn hoạt động và CORS đã bật.'}
}
document.getElementById('makePrediction').addEventListener('click',()=>{
 const t=tables.find(x=>String(x.ban)===selected);if(!t)return;
 const pred=calcPrediction(t.results);if(!pred.side)return;
 logs[selected]=logs[selected]||[];
 if(logs[selected].some(x=>x.status==='PENDING'))return;
 logs[selected].push({pick:pred.side,baseLen:t.results.length,time:new Date().toLocaleString('vi-VN'),status:'PENDING'});
 saveLogs();renderDetail();countStats();
});
document.getElementById('refresh').addEventListener('click',refresh);
document.getElementById('search').addEventListener('input',renderTables);
refresh();setInterval(refresh,10000);
</script></body></html>

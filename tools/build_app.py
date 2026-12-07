"""Build the standalone (no-AI) app from the Claude artifact version.

Usage: python3 tools/build_app.py
Reads  claude-artifact/index.html
Writes index.html (the installable app served by GitHub Pages)
"""
import pathlib
import re

root = pathlib.Path(__file__).resolve().parent.parent
s = (root / "claude-artifact" / "index.html").read_text()


def R(a, b, count=1):
    global s
    n = s.count(a)
    assert n == count, f"expected {count} match(es), found {n}: {a[:90]}"
    s = s.replace(a, b)


# --- install as an app: manifest, icons, service worker ---------------------
R('<title>Swim Log Book</title>',
  '<title>Swim Log Book</title>\n'
  '<link rel="manifest" href="manifest.webmanifest">\n'
  '<meta name="theme-color" content="#0a6fb5">\n'
  '<link rel="icon" href="icon-192.png">\n'
  '<link rel="apple-touch-icon" href="apple-touch-icon.png">\n'
  '<meta name="apple-mobile-web-app-capable" content="yes">\n'
  '<meta name="apple-mobile-web-app-title" content="Swim Log">')

# --- no Claude: everything stays on this device -----------------------------
R("const use=n=>(window.claude&&window.claude.use)?window.claude.use(n).catch(()=>null):Promise.resolve(null);",
  "const use=n=>Promise.resolve(n==='downloads'?{save:async({filename,data})=>{const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([data],{type:'application/octet-stream'}));a.download=filename;document.body.appendChild(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(a.href),4000)}}:null);"
  "try{navigator.storage&&navigator.storage.persist&&navigator.storage.persist()}catch(e){}"
  "if('serviceWorker' in navigator&&location.protocol.startsWith('http'))navigator.serviceWorker.register('sw.js').catch(()=>{});")
R("else if(!db)setSync(L?'Preview: device copy':'Preview: not saved');",
  "else if(!db)setSync('Saved on this device');")
R("if(!db){setSync(pending.size?'Saved on this device only':'Preview');return}",
  "if(!db){pending.clear();local();setSync('Saved on this device');return}")
R("<p style=\"margin-top:0\">Your log book is saved to a private database on your Claude account. Only you can open or change it, and it stays when the app is updated. A copy is also kept on this device, so logging works without signal and syncs when you are back online.</p>",
  "<p style=\"margin-top:0\">Your log book is saved on this device only, in this browser. It works without signal. Nothing is sent anywhere. Download a backup regularly: if you clear your browser data or change phones, restore from the backup file.</p>")

# --- remove the Claude-only features -----------------------------------------
R("theory:'Theory',", "")
R("<button class=\"btn\" data-act=\"import\">Import past report</button>", "")
R("(sample?'<button type=\"button\" class=\"btn p\" data-act=\"aiReport\">Write report with Claude</button>':'<span class=\"mute\">Claude is not available here: write the report below.</span>')",
  "'<span class=\"mute\">Write the report below. It is added to your report format with the lesson record filled in.</span>'")

# Skills: the coach sets steps by hand
m = re.search(r" let st='';if\(SUP\.cur===s\.id\).*?\n h\+='<div style=\"margin-top:12px\">'\+st\+'</div>';", s, re.S)
assert m, "skills status block not found"
s = s.replace(m.group(0),
              " h+='<p class=\"mute\" style=\"margin-top:12px\">Tap a step on each skill to record progress. Tap it again to step back.</p>';")
R("Set by the supervisor from your reports, following the 4-step progression:",
  "Your record of each skill, following the 4-step progression:")

# Term summary: written by the coach
m = re.search(r"async function termSummary\(btn,gid\)\{.*?toast\('Term summary saved under Students'\)\}", s, re.S)
assert m, "termSummary not found"
s = s.replace(m.group(0),
              "async function termSummary(btn,gid){const g=grp(gid);const n=regular(gid).length;const cur=(g.terms||{})[n]||('Term Progress Summary: '+gName(g)+' (Classes '+(n-7)+'–'+n+')\\n\\n');"
              "openM(head('Term summary: '+esc(gName(g)))+'<form id=\"fTerm\"><p class=\"mute\" style=\"margin-top:0\">Where the child started this term, skills achieved, what comes next.</p><textarea id=\"termT\" style=\"min-height:240px\">'+esc(cur)+'</textarea><button class=\"btn p\" style=\"margin-top:12px\" type=\"submit\">Save summary</button></form>');"
              "$('#fTerm').onsubmit=e=>{e.preventDefault();g.terms=g.terms||{};g.terms[n]=$('#termT').value.trim();closeM();save('groups');tab='students';ui.sel=g.studentIds[0];render();toast('Term summary saved under Students')}}")

# The supervisor never runs here
R("const stale=s=>{if(sStatus(s)!=='active')return false;", "const stale=s=>{return false;")
R("async function runSupervisor(){", "async function runSupervisor(){return;")

out = root / "index.html"
out.write_text(s)
print("wrote", out, len(s), "bytes")
